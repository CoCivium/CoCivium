#!/usr/bin/env python3
"""Create-only, idempotent canary writer for a git-backed vault (stdlib + git CLI).

Usage: python3 -I -B canary_writer.py --repo URL --path canary/w08-<utc>-<sid>.txt
           --file BYTES_FILE [--branch main] [--identity ID] [--session-id ID]

Policy (bounded: at most MAX_ATTEMPTS pushes, retried only for a push race):
  1. Fresh clone into an empty temp dir.
  2. If PATH already exists on the branch: identical bytes -> NOOP_ALREADY_PRESENT
     (returns the existing landing commit); different bytes -> COLLISION_HOLD. Never overwrite.
  3. Add only PATH, commit, push. Hook/permission rejection -> RECEIVER_REJECTED.
     Push race (non-fast-forward or ref-lock contention) -> jittered backoff, fetch,
     repeat step 2, rebase, push again; after MAX_ATTEMPTS -> PUSH_RACE_HOLD.
     Auth, permission and hook rejections are never retried.
  4. Success -> PUSHED_PENDING_READBACK. The writer never claims LANDED: a separate
     session must run readback_git.py and the readproof validator.
Exit 0 = PUSHED_PENDING_READBACK or NOOP_ALREADY_PRESENT; 1 = any HOLD/rejection; 2 = usage.
"""
import argparse
import hashlib
import json
import os
import random
import time
import subprocess
import sys
import tempfile
from datetime import datetime, timezone


MAX_ATTEMPTS = 4
RACE_MARKERS = ("fetch first", "non-fast-forward", "failed to update ref", "cannot lock ref",
                "incorrect old value")


def _utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _git(cwd, *args, binary=False, identity="w08-canary-writer"):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    cfg = ["-c", "user.name=%s" % identity, "-c", "user.email=%s@invalid" % identity,
           "-c", "commit.gpgsign=false", "-c", "init.defaultBranch=main", "-c", "advice.detachedHead=false"]
    p = subprocess.run(["git"] + cfg + ["-C", cwd] + list(args), capture_output=True, env=env, timeout=180)
    out = p.stdout if binary else p.stdout.decode("utf-8", "replace").strip()
    return p.returncode, out, p.stderr.decode("utf-8", "replace").strip()


def _remote_state(d, branch, path):
    """Return (exists, bytes_or_None, landing_commit_or_None) for PATH on origin/branch."""
    rc, _, _ = _git(d, "rev-parse", "--verify", "-q", "origin/%s" % branch)
    if rc:
        return False, None, None
    rc, blob, _ = _git(d, "rev-parse", "-q", "--verify", "origin/%s:%s" % (branch, path))
    if rc:
        return False, None, None
    _, data, _ = _git(d, "cat-file", "blob", blob, binary=True)
    _, commit, _ = _git(d, "log", "-1", "--format=%H", "origin/%s" % branch, "--", path)
    return True, data, commit


def land_canary(repo, path, data, branch="main", identity="w08-canary-writer", session_id="UNKNOWN"):
    res = {"schema": "CoCanaryWrite.R0", "repo": repo, "branch": branch, "path": path,
           "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data),
           "blob": hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest(),
           "identity": identity, "session_id": session_id, "sent_utc": _utc(),
           "status": None, "commit": None, "detail": None, "attempts": 0}
    if not path.startswith("canary/") or ".." in path.split("/"):
        res.update(status="COLLISION_HOLD", detail="path outside canary/ namespace refused by writer")
        return res
    with tempfile.TemporaryDirectory(prefix="w08-canary-") as d:
        rc, _, err = _git(d, "clone", "-q", "--no-tags", repo, ".", identity=identity)
        if rc:
            res.update(status="TRANSPORT_HOLD", detail=err[-300:])
            return res
        for attempt in range(1, MAX_ATTEMPTS + 1):
            res["attempts"] = attempt
            exists, prior, commit = _remote_state(d, branch, path)
            if exists:
                if prior == data:
                    res.update(status="NOOP_ALREADY_PRESENT", commit=commit,
                               detail="identical bytes already at path; nothing written")
                    return res
                res.update(status="COLLISION_HOLD", commit=commit,
                           detail="different bytes already at path; refusing to overwrite")
                return res
            if attempt == 1:
                _git(d, "checkout", "-q", "-B", branch, *(["origin/%s" % branch]
                     if _git(d, "rev-parse", "-q", "--verify", "origin/%s" % branch)[0] == 0 else []))
                full = os.path.join(d, path)
                os.makedirs(os.path.dirname(full), exist_ok=True)
                with open(full, "wb") as fh:
                    fh.write(data)
                _git(d, "add", "--", path)
                rc, _, err = _git(d, "commit", "-q", "-m", "W08 canary %s" % path, identity=identity)
                if rc:
                    res.update(status="COLLISION_HOLD", detail="commit failed: " + err[-200:])
                    return res
            else:
                rc, _, err = _git(d, "rebase", "-q", "origin/%s" % branch)
                if rc:
                    _git(d, "rebase", "--abort")
                    res.update(status="PUSH_RACE_HOLD", detail="rebase failed: " + err[-200:])
                    return res
            rc, _, err = _git(d, "push", "-q", "origin", "HEAD:refs/heads/%s" % branch, identity=identity)
            if rc == 0:
                _, commit, _ = _git(d, "rev-parse", "HEAD")
                _, blob, _ = _git(d, "rev-parse", "HEAD:%s" % path)
                res.update(status="PUSHED_PENDING_READBACK", commit=commit,
                           detail="pushed; LANDED requires separate-session readback")
                if blob != res["blob"]:
                    res.update(status="COLLISION_HOLD", detail="pushed blob differs from local bytes")
                return res
            if "hook declined" in err or "denied" in err.lower() or "403" in err:
                res.update(status="RECEIVER_REJECTED", detail=err[-300:])
                return res
            if attempt == MAX_ATTEMPTS or not any(m in err for m in RACE_MARKERS):
                res.update(status="PUSH_RACE_HOLD", detail=err[-300:])
                return res
            time.sleep(random.uniform(0.05, 0.25) * attempt)
            _git(d, "fetch", "-q", "origin")
    return res


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--path", required=True)
    ap.add_argument("--file", required=True)
    ap.add_argument("--branch", default="main")
    ap.add_argument("--identity", default="w08-canary-writer")
    ap.add_argument("--session-id", default="UNKNOWN")
    a = ap.parse_args(argv[1:])
    with open(a.file, "rb") as fh:
        data = fh.read()
    res = land_canary(a.repo, a.path, data, a.branch, a.identity, a.session_id)
    sys.stdout.write(json.dumps(res, indent=2, sort_keys=True) + "\n")
    return 0 if res["status"] in ("PUSHED_PENDING_READBACK", "NOOP_ALREADY_PRESENT") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
