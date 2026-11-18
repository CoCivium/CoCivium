#!/usr/bin/env python3
"""SIMULATED-receiver tests: a local bare git repo stands in for CoVault.
Nothing here is evidence about the real CoVault. Run: python3 -I -B test_canary_sim.py"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from canary_writer import land_canary  # noqa: E402
from covault_readproof_validator import evaluate, validate  # noqa: E402

OK = ("PUSHED_PENDING_READBACK", "NOOP_ALREADY_PRESENT")


def sh(*a, cwd=None):
    return subprocess.run(list(a), cwd=cwd, capture_output=True, check=True).stdout.decode().strip()


class SimVault(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="w08-simvault-")
        self.bare = os.path.join(self.tmp.name, "vault.git")
        sh("git", "-c", "init.defaultBranch=main", "init", "-q", "--bare", self.bare)
        self.url = "file://" + self.bare

    def tearDown(self):
        self.tmp.cleanup()

    def remote_bytes(self, path):
        try:
            return subprocess.run(["git", "--git-dir", self.bare, "cat-file", "blob", "main:" + path],
                                  capture_output=True, check=True).stdout
        except subprocess.CalledProcessError:
            return None

    # --- end to end: write, separate-process readback, receipt, validator ---
    def test_end_to_end_reaches_hash_verified_not_keep_master(self):
        data = b"W08 simulated canary. harmless.\n"
        path = "canary/w08-20261118T200000Z-S1sim.txt"
        w = land_canary(self.url, path, data, identity="claude-w08", session_id="S1-sim")
        self.assertEqual(w["status"], "PUSHED_PENDING_READBACK")
        out = subprocess.run([sys.executable, "-I", "-B", os.path.join(HERE, "readback_git.py"),
                              "--repo", self.url, "--commit", w["commit"], "--path", path,
                              "--expect-blob", w["blob"], "--expect-sha256", w["sha256"],
                              "--reader-identity", "claude-w08", "--session-id", "S2-sim"],
                             capture_output=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        rb = json.loads(out.stdout)
        receipt = {
            "schema": "CoVaultReadproof.R1",
            "object": {"id": "sha256:" + w["sha256"], "sha256": w["sha256"], "bytes": w["bytes"], "path": path},
            "sender": {"identity": "claude-w08", "session_id": "S1-sim", "sent_utc": w["sent_utc"]},
            "receiver": {"identity": "simvault-receiver", "attested_by": "simvault-receiver",
                         "vault": self.url, "path": path, "stored_sha256": rb["sha256"],
                         "write_session_id": "S1-sim-push", "landed_utc": w["sent_utc"],
                         "landing_ref": {"kind": "git", "repo": self.url, "commit": w["commit"],
                                         "path": path, "blob": rb["blob"]}},
            "readback": {"session_id": rb["session_id"], "reader_identity": rb["reader_identity"],
                         "method": rb["method"], "read_utc": rb["read_utc"], "sha256": rb["sha256"]},
            "disposition": "KEEP_MASTER",
        }
        state, fails, caps = evaluate(receipt, data)
        self.assertEqual(fails, [])
        self.assertEqual(state, "HASH_VERIFIED")  # same identity + self-asserted receiver
        self.assertEqual({r for r, _ in validate(receipt)}, {"A1"})  # KEEP_MASTER correctly held

    # --- same job twice ---
    def test_twice_run_is_idempotent_noop(self):
        data, path = b"same\n", "canary/w08-twice.txt"
        a = land_canary(self.url, path, data)
        b = land_canary(self.url, path, data)
        self.assertEqual(a["status"], "PUSHED_PENDING_READBACK")
        self.assertEqual(b["status"], "NOOP_ALREADY_PRESENT")
        self.assertEqual(a["commit"], b["commit"])
        self.assertEqual(sh("git", "--git-dir", self.bare, "rev-list", "--count", "main"), "1")

    def test_same_path_different_bytes_never_overwrites(self):
        path = "canary/w08-collide.txt"
        self.assertEqual(land_canary(self.url, path, b"first\n")["status"], "PUSHED_PENDING_READBACK")
        self.assertEqual(land_canary(self.url, path, b"second\n")["status"], "COLLISION_HOLD")
        self.assertEqual(self.remote_bytes(path), b"first\n")

    def test_writer_refuses_paths_outside_canary(self):
        r = land_canary(self.url, "docs/evil.txt", b"x")
        self.assertEqual(r["status"], "COLLISION_HOLD")
        self.assertIsNone(self.remote_bytes("docs/evil.txt"))

    # --- concurrent workers ---
    def _race(self, jobs):
        res, gate = [None] * len(jobs), threading.Barrier(len(jobs))

        def run(i, path, data):
            gate.wait()
            res[i] = land_canary(self.url, path, data, identity="w%d" % i, session_id="S%d" % i)
        ts = [threading.Thread(target=run, args=(i, p, d)) for i, (p, d) in enumerate(jobs)]
        [t.start() for t in ts]
        [t.join() for t in ts]
        return res

    def test_concurrent_distinct_paths_no_lost_or_clobbered_write(self):
        jobs = [("canary/w08-par-%d.txt" % i, b"payload %d\n" % i) for i in range(6)]
        res = self._race(jobs)
        for (path, data), r in zip(jobs, res):
            self.assertIn(r["status"], OK + ("PUSH_RACE_HOLD",), r)
            if r["status"] in OK:
                self.assertEqual(self.remote_bytes(path), data)  # claimed => really there
            else:
                self.assertIsNone(self.remote_bytes(path))        # held => not half-landed
        # liveness regression: ref-lock contention must be retried, not held on first failure
        self.assertGreaterEqual(sum(r["status"] in OK for r in res), 4, [r["status"] for r in res])

    def test_concurrent_same_path_at_most_one_winner(self):
        path = "canary/w08-contended.txt"
        jobs = [(path, b"writer %d\n" % i) for i in range(4)]
        res = self._race(jobs)
        winners = [i for i, r in enumerate(res) if r["status"] == "PUSHED_PENDING_READBACK"]
        self.assertLessEqual(len(winners), 1, res)
        for r in res:
            self.assertIn(r["status"], ("PUSHED_PENDING_READBACK", "COLLISION_HOLD", "PUSH_RACE_HOLD"))
        if winners:
            self.assertEqual(self.remote_bytes(path), jobs[winners[0]][1])

    # --- receiver rejects ---
    def test_receiver_rejection_is_not_landing(self):
        hook = os.path.join(self.bare, "hooks", "pre-receive")
        with open(hook, "w") as fh:
            fh.write("#!/bin/sh\necho 'simvault: writes refused' >&2\nexit 1\n")
        os.chmod(hook, 0o755)
        r = land_canary(self.url, "canary/w08-rejected.txt", b"x\n")
        self.assertEqual(r["status"], "RECEIVER_REJECTED")
        self.assertIsNone(r["commit"])
        self.assertIsNone(self.remote_bytes("canary/w08-rejected.txt"))

    def test_unreachable_receiver_is_transport_hold(self):
        r = land_canary("file:///nonexistent/w08/vault.git", "canary/w08-x.txt", b"x")
        self.assertEqual(r["status"], "TRANSPORT_HOLD")


if __name__ == "__main__":
    unittest.main(verbosity=1)
