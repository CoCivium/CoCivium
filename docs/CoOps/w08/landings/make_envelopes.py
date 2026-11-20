#!/usr/bin/env python3
"""Emit (or --verify) CoLanding envelopes for W08 jobs, per COSESSIONMESH_COLANDING_CONTRACT_R0.

envelope_sha256 = sha256 of canonical UTF-8 JSON (sort_keys, separators (',',':'), ensure_ascii=False)
excluding envelope_sha256 and signature. A digest is content identity, not authorship,
authority or custody. Every envelope here is PREPARED at most: the worker's own assertion.

Usage: python3 -I -B make_envelopes.py [--verify]   (run from anywhere)
"""
import hashlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
W08 = os.path.dirname(HERE)
SI = "w08si-e20663833bac46c2"
BASE = "a07f1544f83ccf13fad224328558fe77a176223b"
SHARED = "2f8b5d2cb0d3dccc13651344315de52b0fe7e06c"
BRANCH = "claude/w08-custody-20261118"
REPO = "https://github.com/CoCivium/CoCivium"
SRC = REPO + "/blob/" + BASE + "/docs/CoOps/COCLAUDE_TEN_CONTEXT_DISPATCH_R0.md"
SHARED_IN = [{"uri": "%s/blob/%s/docs/CoOps/%s" % (REPO, SHARED, f), "sha256_or_commit": SHARED}
             for f in ("COSESSIONMESH_COLANDING_CONTRACT_R0.md", "COCLAUDE_WORK_QUEUE_R0.json",
                       "COWALKAWAY261118_RECOVERY_BOOTCARD_R0.md")]

MASTERPLAN = {"uri": REPO + "/blob/main/plans/MasterPlan.md",
              "sha256_or_commit": "blob:88d402f6ebf9e060b244ec1f000ef32cf74fc8fb"}
CUSTODY_R1 = {"uri": REPO + "/tree/ops/downloads-custody-r1-20260923",
              "sha256_or_commit": "be15dc650d602943594d9c4babaaf357c9795271"}

SITES_FANIN = {"uri": REPO + "/blob/candidate/copre-cof2b-release-rail-20261118/docs/CoOps/COSITES261120_THREE_FLAGSHIP_CONTRAST_FANIN_R0.json",
               "sha256_or_commit": "37ef13179c1d841a83aa8ceb44dd98ed7c8f94b0"}

JOBS = [
    ("C1", "J1", "protocol", "Readproof protocol R0, four reject receipts, stdlib validator", "034da416",
     ["COVAULT_READPROOF_PROTOCOL_R0.md"], [{"uri": SRC, "sha256_or_commit": BASE}], [],
     ["R0 superseded by R1 (J2); R0 retained in commit 034da416"], ["W08-C2-J2"]),
    ("C2", "J2", "validator", "Readproof R1: structured landing_ref, dup-key reject, A1 identity caps",
     "aa920ed1", ["covault_readproof_validator.py", "test_covault_readproof.py", "examples/make_examples.py"],
     SHARED_IN, ["W08-C1-J1"], ["python3 -I -B test_covault_readproof.py: 26 OK"], ["W08-C2-J4", "W08-C2-J5"]),
    ("C2", "J3", "tool+evidence", "Independent git exact-object readback; real readback of 4 objects",
     "47950d46", ["readback_git.py", "readbacks/bootcard_cocivium_home_r1.json"], SHARED_IN, [],
     ["bootcard blob ce97f53e at 946d7667 HASH_VERIFIED", "wrong blob/absent path/absent commit -> exit 1",
      "unknown repo -> exit 2", "branch name refused"], ["W08-C3-J6"]),
    ("C2", "J4", "tool+tests", "Create-only idempotent canary writer; simulated vault tests", "502a2686",
     ["canary_writer.py", "test_canary_sim.py"], [], ["W08-C2-J2", "W08-C2-J3"],
     ["python3 -I -B test_canary_sim.py: 8 OK x5", "contention 10 rounds: 59/60 distinct landed, <=1 winner/path"],
     ["W08-C3-J7"]),
    ("C2", "J5", "landing-package", "CoLanding envelopes, restart manifest, SHA256SUMS, bundle", "4f6b0084",
     ["RESTART.md", "landings/make_envelopes.py", "COVAULT_READPROOF_PROTOCOL_R0.md"], [],
     ["W08-C2-J2", "W08-C2-J3", "W08-C2-J4"], ["fresh-clone-from-bundle rerun of all tests"], ["W08-C3-J6"]),
    ("C3", "J6", "validator", "Readproof R2: fs/NAS landing kind, P1 pointer-only privacy rule", "b3cb44af",
     ["covault_readproof_validator.py", "test_covault_readproof.py", "examples/make_examples.py"],
     [MASTERPLAN], ["W08-C2-J2"], ["python3 -I -B test_covault_readproof.py: 34 OK (R1 cases unchanged)"],
     ["W08-C3-J7"]),
    ("C3", "J7", "tool+tests", "Local CoVault/server fs canary kit: atomic create-only, readback, assemble",
     "a5b3997a", ["covault_fs_canary.py", "test_fs_canary.py"], [MASTERPLAN], ["W08-C3-J6"],
     ["python3 -I -B test_fs_canary.py: 11 OK x3; 8-process races exactly 1 winner"], ["W08-C4-J10", "W08-C4-J11"]),
    ("C3", "J8", "finding+package", "CoVault topology correction, protocol R2 doc, restart, envelopes, bundle",
     "bf9c91c1", ["FINDING_COVAULT_TOPOLOGY_R0.md", "COVAULT_READPROOF_PROTOCOL_R0.md", "RESTART.md",
              "landings/make_envelopes.py"], [MASTERPLAN, CUSTODY_R1], ["W08-C3-J6", "W08-C3-J7"],
     ["fresh-clone-from-bundle rerun of all tests"], ["W08-C4-J9"]),
    ("C4", "J12", "readproof", "Second-root readproof of pinned three-flagship sources and receipts", "8b53527c",
     ["flagship_readproof.py", "flagship/FLAGSHIP_READPROOF_R0.json"], [SITES_FANIN], ["W08-C2-J3"],
     ["10/11 PINNED_AT_HEAD; CoPolitic PR2 DRIFTED f9033cde->351a070e"], ["W08-C4-J13"]),
    ("C4", "J13", "independent-validation", "Non-axe headless-Chrome falsification of 3 pinned candidates + PR2",
     "8b53527c", ["flagship/independent_browser_check.cjs", "flagship/test_independent_browser_check.py",
                  "flagship/negative_control/index.html", "flagship/INDEPENDENT_BROWSER_CHECK_R0.json",
                  "flagship/FLAGSHIP_INDEPENDENT_REVIEW_R0.md"], [SITES_FANIN], ["W08-C4-J12"],
     ["negative controls 5/5 OK", "0 contrast/overflow/focus/anchor/third-party failures x4 sites x3 viewports",
      "4 owner findings: release-state copy, branch-bound evidence links, noindex divergence, favicon 404"],
     ["owner decisions; human/AT review; third independent root"]),
]


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def digest(env):
    return hashlib.sha256(canon({k: v for k, v in env.items()
                                 if k not in ("envelope_sha256", "signature")})).hexdigest()


def fsha(rel, commit):
    """sha256 of the file as it was at `commit` (working tree for HEAD/the current job)."""
    if commit == "HEAD":
        with open(os.path.join(W08, rel), "rb") as fh:
            return hashlib.sha256(fh.read()).hexdigest()
    data = subprocess.run(["git", "-C", W08, "show", "%s:./%s" % (commit, rel)],
                          capture_output=True, check=True).stdout
    return hashlib.sha256(data).hexdigest()


def build(job):
    cyc, jid, kind, title, commit, outs, ins, deps, tests, succ = job
    job_id = "W08-%s-%s" % (cyc, jid)
    env = {
        "schema_version": "CoLanding.Envelope.R0",
        "worker_id": "W08", "session_instance_id": SI, "cycle_id": "W08-" + cyc, "job_id": job_id,
        "attempt_id": job_id + "-a1",
        "idempotency_key": hashlib.sha256(("W08|%s|%s" % (job_id, BASE)).encode()).hexdigest(),
        "object_id": None, "kind": kind, "title": title,
        "input_refs": ins,
        "output_refs": [{"uri": "local:%s@%s:docs/CoOps/w08/%s" % (BRANCH, commit, p),
                         "sha256_or_commit": fsha(p, commit)} for p in outs],
        "dependency_ids": deps, "produced_utc": {"C1": "2026-11-18T17:36:21Z", "C2": "2026-11-18T20:14:47Z",
                         "C3": "2026-11-19T21:55:00Z", "C4": "2026-11-20T20:54:55Z"}[cyc],
        "claimed_actor": "claude-w08 (self-asserted, unsigned)",
        "evidence": [], "tests": tests,
        "disposition": "PREPARED", "lifecycle_state": "PREPARED",
        "authority_ref_or_null": None, "reviewer_ids": [],
        "collision_scope": "docs/CoOps/w08/** on %s; CoVault canary/** only" % BRANCH,
        "successor_job_ids": succ,
        "hold_reason_or_null": ("LOCAL_ONLY/LANDING_HOLD: no linked GitHub account (auth); " + {"C3": "CoVault is LAN/NAS, needs elected local actuator", "C4": "site release gates owned elsewhere; this is evidence only"}.get(cyc, "CoVault unreachable")),
        "privacy_class": "public-candidate; no secrets, tokens or personal data",
        "nonclaims": ["NOT_PUSHED", "NOT_RECEIVER_READBACK", "NOT_INDEPENDENTLY_REVIEWED", "NOT_INTEGRATED"],
    }
    env["object_id"] = "sha256:" + hashlib.sha256(canon(env["output_refs"])).hexdigest()
    env["envelope_sha256"] = digest(env)
    return env


def main(argv):
    verify = "--verify" in argv
    bad = 0
    for job in JOBS:
        env = build(job)
        p = os.path.join(HERE, env["job_id"] + ".envelope.json")
        if verify:
            with open(p, encoding="utf-8") as fh:
                got = json.load(fh)
            ok = got == env and digest(got) == got["envelope_sha256"]
            print(("OK  " if ok else "BAD ") + os.path.basename(p))
            bad += not ok
        else:
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(json.dumps(env, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
            print(env["envelope_sha256"], os.path.basename(p))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
