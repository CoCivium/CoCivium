#!/usr/bin/env python3
"""W08 C4-J12: independent exact-object readproof of the pinned flagship site sources.

The CoSites fan-in pins (repo, branch, path, blob). A branch is a moving ref, so this
resolves the branch head at read time, reads the path there with readback_git.readback()
(fresh single-commit fetch), and classifies:
  PINNED_AT_HEAD   blob at the current head equals the pinned blob
  DRIFTED          head holds different bytes; the commit that introduced the pinned blob is reported
  ABSENT           path not at head and pinned blob not found on the branch
  TRANSPORT_ERROR  remote unreachable
Usage: python3 -I -B flagship_readproof.py OUT.json
Read-only: clones/fetches public repos only; writes nothing anywhere but OUT.json.
"""
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from readback_git import readback  # noqa: E402

GH = "https://github.com/CoCivium/%s.git"
CC = "candidate/copre-cof2b-release-rail-20261118"
# (role, site, repo, branch, path, pinned_blob, pinned_by)
TARGETS = [
    ("PINNED_FANIN", "CoCivium", "CoCivium", CC, "cosites261118-preview/cocivium-home-r1/index.html",
     "ce97f53e7c28791319f7bca369c26fcac3ba7f36", "COSITES261120_THREE_FLAGSHIP_CONTRAST_FANIN_R0"),
    ("PINNED_FANIN", "InSeed", "InSeed", "candidate/inseed-contrast-stable-r0-20261120", "index.html",
     "94df1e4233ff9093d5044d723ae833b4885d8c7a", "COSITES261120_THREE_FLAGSHIP_CONTRAST_FANIN_R0"),
    ("PINNED_FANIN", "CoPolitic", "CoPolitic-site", "candidate/copolitic-contrast-stable-r0-20261120",
     "index.html", "a6ef70f8bd8413175e0bf5af334ba2c725c6acbb", "COSITES261120_THREE_FLAGSHIP_CONTRAST_FANIN_R0"),
    ("ALTERNATE", "InSeed", "InSeed", "candidate/inseed-human-first-site-r0-20261117", "index.html",
     "0effb59c4a4e830f2ce5297998df496786d49f32", "COSITES261119_THREE_FLAGSHIP_SOURCE_ARBITRATION_R0"),
    ("ALTERNATE", "InSeed", "InSeed", "review/inseed-human-first-r0-20261117", "index.html",
     "ed5dd73cde75515c76e66e29bea1c764d6759362", "COSITES261119_THREE_FLAGSHIP_SOURCE_ARBITRATION_R0"),
    ("ALTERNATE", "CoPolitic", "CoPolitic-site", "candidate/copolitic-first-use-source-site-r0-20261110",
     "index.html", "1ae823ad0072cb310c2f30f7cb464c05b375a43f", "COSITES261119_THREE_FLAGSHIP_SOURCE_ARBITRATION_R0"),
    ("ALTERNATE", "CoPolitic", "CoPolitic-site", "review/copol-human-first-r0-20261117", "index.html",
     "f9033cdef1389a775a481bba1ef94c5b8b4eb8d0", "COSITES261119_THREE_FLAGSHIP_SOURCE_ARBITRATION_R0"),
    ("ALTERNATE_UNPINNED", "CoCivium", "CoCivium", "claude/w01-intake-r0-20261119",
     "cosites261118-preview/cocivium-home-w01/index.html", None, "W01 branch (same provider lineage as W08)"),
    ("CITED_RECEIPT", "CoCivium", "CoCivium", CC, "docs/CoOps/COSITES261120_A11Y_ACCESSIBILITY_CI_RECEIPT_R0.json",
     "07984e2883c8ab1530f6d79f55322a23010aecca", "COSITES261120_THREE_FLAGSHIP_CONTRAST_FANIN_R0"),
    ("CITED_RECEIPT", "InSeed", "InSeed", "candidate/inseed-contrast-stable-r0-20261120",
     "docs/qa/INSEED_CONTRAST_STABLE_CANDIDATE_RECEIPT_R0_20261120.json",
     "51f249774d9cf806c5d4b12e9e5e84881378ad09", "COSITES261120_THREE_FLAGSHIP_CONTRAST_FANIN_R0"),
    ("CITED_RECEIPT", "CoPolitic", "CoPolitic-site", "candidate/copolitic-contrast-stable-r0-20261120",
     "docs/qa/COPOLITIC_CONTRAST_STABLE_CANDIDATE_RECEIPT_R0_20261120.json",
     "a326d1c288e98ae7116fcdb36b65ba98141ee616", "COSITES261120_THREE_FLAGSHIP_CONTRAST_FANIN_R0"),
]


def git(*a, cwd=None):
    p = subprocess.run(["git"] + list(a), cwd=cwd, capture_output=True, timeout=300,
                       env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))
    return p.returncode, p.stdout.decode("utf-8", "replace").strip()


def head_of(repo, branch):
    rc, out = git("ls-remote", "--heads", GH % repo, branch)
    if rc or not out:
        return None
    return out.split()[0]


def introducing_commit(repo, branch, path, blob):
    """Find the newest commit on branch whose PATH equals BLOB (bounded, separate temp clone)."""
    with tempfile.TemporaryDirectory(prefix="w08-hist-") as d:
        if git("clone", "-q", "--filter=blob:none", "--no-checkout", "--single-branch", "-b", branch,
               GH % repo, d)[0]:
            return None
        rc, out = git("log", "--format=%H", "-n", "400", "origin/" + branch, "--", path, cwd=d)
        for c in out.split():
            if git("rev-parse", "%s:%s" % (c, path), cwd=d)[1] == blob:
                return c
    return None


def main(argv):
    out_path = argv[1]
    rows = []
    for role, site, repo, branch, path, pinned, pinned_by in TARGETS:
        row = {"role": role, "site": site, "repo": "CoCivium/" + repo, "branch": branch, "path": path,
               "pinned_blob": pinned, "pinned_by": pinned_by}
        head = head_of(repo, branch)
        row["branch_head_at_read"] = head
        if not head:
            row["verdict"] = "TRANSPORT_ERROR_OR_BRANCH_ABSENT"
            rows.append(row)
            continue
        rec, rc = readback(GH % repo, head, path)
        row.update(read_utc=rec["read_utc"], head_blob=rec["blob"], head_sha256=rec["sha256"],
                   head_bytes=rec["bytes"], blob_self_consistent=rec["blob"] == rec["blob_recomputed"])
        if rc == 2:
            row["verdict"] = "TRANSPORT_ERROR"
        elif pinned is None:
            row["verdict"] = "READ_UNPINNED" if rc == 0 else "ABSENT"
        elif rc == 0 and rec["blob"] == pinned:
            row["verdict"] = "PINNED_AT_HEAD"
            row["pinned_commit"] = head
        else:
            c = introducing_commit(repo, branch, path, pinned)
            row["verdict"] = "DRIFTED" if c else "ABSENT"
            row["pinned_commit"] = c
        rows.append(row)
        print("%-18s %-9s %-55s %s" % (row["verdict"], site, branch[:55], (row.get("head_blob") or "")[:12]))
    doc = {
        "schema": "CoW08.FlagshipReadproof.R0",
        "work_id": "W08:C4:J12:FlagshipReadproof:20261120",
        "worker_id": "W08", "session_instance_id": "w08si-e20663833bac46c2",
        "reader": "claude-w08 (Anthropic cloud workspace; different provider and network root from GitHub Actions)",
        "method": "git ls-remote head + fresh single-commit fetch per object (readback_git.py)",
        "produced_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "objects": rows,
        "summary": {v: sum(r["verdict"] == v for r in rows) for v in sorted({r["verdict"] for r in rows})},
        "nonclaims": ["READBACK_NE_RELEASE", "HASH_NE_AUTHORSHIP", "HASH_NE_QUALITY", "BRANCH_HEAD_IS_A_MOMENT",
                      "ONE_ADDITIONAL_ROOT_NE_THREE_INDEPENDENT", "NO_HOSTED_DOMAIN_CHECK"],
    }
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(doc, indent=2, sort_keys=True) + "\n")
    return 0 if all(r["verdict"] in ("PINNED_AT_HEAD", "READ_UNPINNED") for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
