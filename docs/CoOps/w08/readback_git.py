#!/usr/bin/env python3
"""Independent exact-object readback from a git remote (stdlib + git CLI).

Usage:
  python3 -I -B readback_git.py --repo URL --commit SHA40 --path PATH
         [--expect-blob SHA40] [--expect-sha256 HEX64] [--reader-identity ID]
         [--session-id ID] [--out FILE]

Fetches exactly one commit into a fresh, empty temporary repository (no shared
object store, no alternates, no existing working tree), reads PATH at that commit,
recomputes the git blob sha1 and sha256 from the bytes, and compares them with
the expectations. Emits a JSON readback record. Exit 0 = all expectations met,
1 = mismatch or object absent, 2 = transport/usage error.

What this proves: the named bytes exist at that commit on that remote at read time
(SOURCE_VISIBLE + HASH_VERIFIED). It does NOT prove receiver custody, authorship,
authority, or that the reader is a different identity: run it from a separate
session and identity to satisfy readproof rule L5 and lift cap A1.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

HEX40 = re.compile(r"^[0-9a-f]{40}$")


def _git(cwd, *args, binary=False):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_DIR")
           and k not in ("GIT_WORK_TREE", "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES",
                         "GIT_INDEX_FILE")}
    env["GIT_TERMINAL_PROMPT"] = "0"
    p = subprocess.run(["git", "-C", cwd] + list(args), capture_output=True, env=env, timeout=180)
    return p.returncode, p.stdout if binary else p.stdout.decode("utf-8", "replace").strip(), \
        p.stderr.decode("utf-8", "replace").strip()


def readback(repo, commit, path):
    rec = {"schema": "CoGitReadback.R0", "repo": repo, "commit": commit, "path": path,
           "method": "git_fresh_single_commit_fetch", "read_utc": None,
           "found": False, "blob": None, "blob_recomputed": None, "sha256": None, "bytes": None,
           "error": None}
    with tempfile.TemporaryDirectory(prefix="w08-readback-") as d:
        for args in (("init", "-q"), ("remote", "add", "origin", repo),
                     ("fetch", "-q", "--depth=1", "--no-tags", "origin", commit)):
            rc, _, err = _git(d, *args)
            if rc:
                rec["error"] = "git %s failed: %s" % (args[0], err[-300:])
                # remote reachable but commit unknown -> absent, not a transport fault
                return rec, (1 if "not our ref" in err or "couldn't find remote ref" in err else 2)
        rc, out, _ = _git(d, "rev-parse", "FETCH_HEAD")
        if rc or out != commit:
            rec["error"] = "fetched commit %r != requested %r" % (out, commit)
            return rec, 1
        rc, blob, _ = _git(d, "rev-parse", "%s:%s" % (commit, path))
        if rc:
            rec["error"] = "path not present at commit"
            rec["read_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            return rec, 1
        rc, data, err = _git(d, "cat-file", "blob", blob, binary=True)
        if rc:
            rec["error"] = "cat-file failed: %s" % err[-300:]
            return rec, 2
    rec.update(found=True, blob=blob, bytes=len(data),
               blob_recomputed=hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest(),
               sha256=hashlib.sha256(data).hexdigest(),
               read_utc=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    return rec, 0


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--commit", required=True)
    ap.add_argument("--path", required=True)
    ap.add_argument("--expect-blob")
    ap.add_argument("--expect-sha256")
    ap.add_argument("--reader-identity", default="UNKNOWN")
    ap.add_argument("--session-id", default="UNKNOWN")
    ap.add_argument("--out")
    a = ap.parse_args(argv[1:])
    if not HEX40.match(a.commit):
        print("commit must be a full 40-hex sha (no branch names: branches move)", file=sys.stderr)
        return 2
    rec, rc = readback(a.repo, a.commit, a.path)
    rec["reader_identity"] = a.reader_identity
    rec["session_id"] = a.session_id
    checks = {}
    if rc == 0:
        checks["blob_self_consistent"] = rec["blob"] == rec["blob_recomputed"]
        if a.expect_blob:
            checks["blob_matches_expected"] = rec["blob"] == a.expect_blob
        if a.expect_sha256:
            checks["sha256_matches_expected"] = rec["sha256"] == a.expect_sha256
        if not all(checks.values()):
            rc = 1
    rec["checks"] = checks
    rec["verdict"] = {0: "HASH_VERIFIED", 1: "MISMATCH_OR_ABSENT", 2: "TRANSPORT_ERROR"}[rc]
    rec["nonclaims"] = ["READBACK_NE_CUSTODY", "HASH_NE_AUTHORSHIP", "HASH_NE_AUTHORITY", "VISIBLE_NE_PUBLIC"]
    txt = json.dumps(rec, indent=2, sort_keys=True) + "\n"
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(txt)
    sys.stdout.write(txt)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv))
