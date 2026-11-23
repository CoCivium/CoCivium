#!/usr/bin/env python3
"""Emit sealed CoLanding R0 envelopes for W10's own completed jobs.

Run from the repo root on branch claude/w10-fanin-20261118. Each job's outputs are
pinned to the commit that introduced them, so the envelope can sit in a later commit.
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import envelope as E  # noqa: E402
import fanin  # noqa: E402

REPO = "https://github.com/CoCivium/CoCivium"
BASE = "a07f1544f83ccf13fad224328558fe77a176223b"
QUEUE_REF = ("2f8b5d2cb0d3dccc13651344315de52b0fe7e06c",
             "docs/CoOps/COSESSIONMESH_COLANDING_CONTRACT_R0.md")
SESSION = "w10-ccr-01MeMzzx"
JOBS = [
    # job_id, cycle, commit subject prefix, utc, tests, disposition, successors, inputs
    ("W10-J1-fanin-r0", "c261118-1", "W10 FANIN R0", "2026-11-18T17:40:28Z",
     ["test_fanin.py 10/10 OK", "live GitHub resolution 3/3"], "PREPARED_LOCAL_ONLY",
     ["W10-J2-hardening"], [(BASE, "docs/CoOps/COCLAUDE_TEN_CONTEXT_DISPATCH_R0.md")]),
    ("W10-J2-hardening", "c261118-2", "W10 J2", None,
     ["test_fanin.py+test_adversarial.py 18/18 OK"], "PREPARED_LOCAL_ONLY",
     ["W10-J3-envelope"], [(BASE, "docs/CoOps/COCLAUDE_TEN_CONTEXT_DISPATCH_R0.md")]),
    ("W10-J3-envelope", "c261118-2", "W10 J3", None,
     ["41/41 OK across test_envelope, test_fanin, test_adversarial"], "PREPARED_LOCAL_ONLY",
     ["W10-J4-self-landing"], [QUEUE_REF]),
    ("W10-J4-self-landing", "c261118-2", "W10 J4", None,
     ["41/41 OK; self-envelopes valid/PREPARED; GitHub readback COMMIT_NOT_FOUND"],
     "PREPARED_LOCAL_ONLY", ["W10-J5-directory-index"], [QUEUE_REF]),
    ("W10-J5-directory-index", "c261118-2", "W10 J5", None,
     ["48/48 OK; live read-only scan of 3 repos"], "PREPARED_LOCAL_ONLY",
     ["W10-J10-ledger-union"], [QUEUE_REF]),
    ("W10-J10-ledger-union", "c261118-3", "W10 J10", None,
     ["58/58 OK; golden ledger byte-identical after merge() change"], "PREPARED_LOCAL_ONLY",
     ["W10-J11-snapshot-diff"], [QUEUE_REF]),
    ("W10-J11-snapshot-diff", "c261118-3", "W10 J11", None,
     ["66/66 OK; live diff 20261118T2015Z->20261119T2136Z: 1 informational event"],
     "PREPARED_LOCAL_ONLY", ["W10-J12-conformance"], [QUEUE_REF]),
    ("W10-J12-conformance", "c261118-3", "W10 J12", None,
     ["73/73 OK"], "PREPARED_LOCAL_ONLY", ["W10-J6-independent-readback"],
     [QUEUE_REF, ("2dab4f443221934f050ee070f1accf5acf0a09d9",
                  "ai/coordination/coall-fanout-r0b/test_session_fanin_r0.py")]),
    ("W10-J14-visitor-review-20261120", "c261120-4", "W10 J14", None,
     ["visitor control 16/16", "axe-core 0/0 x3 sites before and after patch", "patches apply on remote tips"],
     "PREPARED_LOCAL_ONLY", ["W10-J6-independent-readback"],
     [("37ef13179c1d841a83aa8ceb44dd98ed7c8f94b0",
       "docs/CoOps/COSITES261120_THREE_FLAGSHIP_CONTRAST_FANIN_R0.json"),
      ("37ef13179c1d841a83aa8ceb44dd98ed7c8f94b0",
       "cosites261118-preview/cocivium-home-r1/index.html")]),
    ("W10-J16-claude-onboard-challenge-and-discoverability", "c261121-5", "W10 J16", None,
     ["R0 handoff tests 12/12", "W10 falsifiers 5 confirmed", "passport R1 15/15"],
     "PREPARED_LOCAL_ONLY", ["W10-J6-independent-readback"],
     [("a34c5665a24ff31df84c1ce6ab7839c742de581e",
       "docs/Onramp/COCLAUDE_ROLE_SCOPED_HANDOFF_R0_20261120.md"),
      ("a34c5665a24ff31df84c1ce6ab7839c742de581e",
       "tests/test_coomni_capability_passport_r0.py")]),
    ("W10-J18-public-bound-review-20261123", "c261123-6", "W10 J18", None,
     ["visitor control 19/19", "axe 0 violations before/after", "4 patches apply on remote tips"],
     "PREPARED_LOCAL_ONLY", ["W10-J15-patch-pickup"],
     [("a34c5665a24ff31df84c1ce6ab7839c742de581e",
       "docs/CoOps/COSITES261119_LIVE_ROOT_PRIVACY_RECEIPT_R0.json")]),
]


def git(*a):
    return subprocess.run(["git", *a], check=True, capture_output=True).stdout


def commit_for(prefix):
    for line in git("log", "--format=%H %cI %s", BASE + "..HEAD").decode().splitlines():
        sha, iso, subj = line.split(" ", 2)
        if subj.startswith(prefix):
            return sha, iso
    raise SystemExit("no commit for " + prefix)


def main(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    for job, cycle, prefix, utc, tests, disp, succ, inputs in JOBS:
        sha, iso = commit_for(prefix)
        parent = git("rev-parse", sha + "^").decode().strip()
        files = git("diff", "--name-only", "--diff-filter=AMR", parent, sha).decode().split()
        outs = [{"uri": "%s@%s:%s" % (REPO, sha, f),
                 "sha256_or_commit": fanin.sha256_hex(git("show", "%s:%s" % (sha, f)))}
                for f in sorted(files)]
        ins = [{"uri": "%s@%s:%s" % (REPO, c, p),
                "sha256_or_commit": fanin.sha256_hex(git("show", "%s:%s" % (c, p)))}
               for c, p in inputs]
        env = E.seal({
            "schema_version": E.SCHEMA_VERSION, "worker_id": "W10",
            "session_instance_id": SESSION, "cycle_id": cycle, "job_id": job,
            "attempt_id": "a1", "object_id": "commit:" + sha, "kind": "work",
            "input_refs": ins, "output_refs": outs, "dependency_ids": [],
            "produced_utc": utc or fanin.parse_utc(iso).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "claimed_actor": "W10", "evidence": [{"type": "git_commit", "uri": "%s@%s" % (REPO, sha),
                                                  "hash": sha}],
            "tests": tests, "disposition": disp, "authority_ref_or_null": None,
            "reviewer_ids": [], "collision_scope": "fanin",
            "successor_job_ids": succ,
            "hold_reason_or_null": "HOLD_NO_WRITE_TRANSPORT: no authenticated GitHub write",
            "privacy_class": "public",
            "idempotency_key": fanin.sha256_hex("W10|%s|%s" % (job, BASE)),
        })
        path = os.path.join(out_dir, job + ".envelope.json")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(env, sort_keys=True, indent=2) + "\n")
        print(path, env["envelope_sha256"])


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "docs/CoOps/w10/envelopes")
