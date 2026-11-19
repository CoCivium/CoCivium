#!/usr/bin/env python3
"""Tests for covault_fs_canary against a temp directory standing in for CoVault/server.
SIMULATED receiver: not evidence about the real NAS. Run: python3 -I -B test_fs_canary.py"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ProcessPoolExecutor
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import covault_fs_canary as k  # noqa: E402
from covault_readproof_validator import evaluate, validate  # noqa: E402

TOOL = os.path.join(HERE, "covault_fs_canary.py")
VID = "covault-server-sim"


def _race_writer(args):
    root, name, data = args
    return k.write(root, VID, name, data, identity="w-%d" % os.getpid(), session_id="S%d" % os.getpid())


def run(*a):
    p = subprocess.run([sys.executable, "-I", "-B", TOOL] + list(a), capture_output=True)
    return p.returncode, (json.loads(p.stdout) if p.stdout.strip() else None), p.stderr.decode()


class FsCanary(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(prefix="w08-simnas-")
        self.root = os.path.join(self.t.name, "CoVault")
        os.mkdir(self.root)

    def tearDown(self):
        self.t.cleanup()

    def bytes_at(self, name):
        p = os.path.join(self.root, "canary", name)
        return open(p, "rb").read() if os.path.exists(p) else None

    def test_end_to_end_separate_processes_no_path_leak(self):
        name = "w08-20261119T213000Z-S1.txt"
        src = os.path.join(self.t.name, "payload.txt")
        open(src, "wb").write(b"W08 local canary. harmless.\n")
        rc, w, _ = run("write", "--root", self.root, "--vault-id", VID, "--name", name, "--file", src,
                       "--identity", "claude-w08", "--session-id", "S1")
        self.assertEqual((rc, w["status"], w["write_mode"]), (0, "WRITTEN_PENDING_READBACK", "tmp_fsync_link_atomic"))
        rc, rb, _ = run("readback", "--root", self.root, "--vault-id", VID, "--rel", w["rel"],
                        "--expect-sha256", w["sha256"], "--reader-identity", "local-auditor", "--session-id", "S2")
        self.assertEqual((rc, rb["verdict"]), (0, "HASH_VERIFIED"))
        wp, rp = os.path.join(self.t.name, "w.json"), os.path.join(self.t.name, "r.json")
        json.dump(w, open(wp, "w")), json.dump(rb, open(rp, "w"))
        rc, receipt, _ = run("assemble", "--write", wp, "--readback", rp,
                             "--receiver-identity", "covault-server-receiver", "--disposition", "KEEP_MASTER")
        self.assertEqual(rc, 0)
        blob = json.dumps([w, rb, receipt])
        self.assertNotIn(self.root, blob)          # no vault topology anywhere
        self.assertNotIn(self.t.name, blob)
        state, fails, caps = evaluate(receipt, b"W08 local canary. harmless.\n")
        self.assertEqual((state, fails), ("HASH_VERIFIED", []))          # P1 clean, structurally sound
        self.assertEqual({r for r, _ in validate(receipt)}, {"A1"})      # KEEP_MASTER held: no attestation
        att = {"method": "SIM_local_signature", "verifier_identity": "key-registry-verifier",
               "evidence_uri": "https://example.org/sim", "verified": True}
        receipt["receiver"]["attestation"] = att
        self.assertEqual(evaluate(receipt)[0], "RECEIVER_READBACK")
        self.assertEqual(validate(receipt), [])

    def test_twice_run_noop_and_assemble_refuses_noop(self):
        a = k.write(self.root, VID, "w08-twice.txt", b"same\n")
        b = k.write(self.root, VID, "w08-twice.txt", b"same\n")
        self.assertEqual((a["status"], b["status"]), ("WRITTEN_PENDING_READBACK", "NOOP_ALREADY_PRESENT"))
        rb = k.readback(self.root, VID, "canary/w08-twice.txt", a["sha256"])
        with self.assertRaises(ValueError):
            k.assemble(b, rb, "rcv")
        self.assertEqual(k.assemble(a, rb, "rcv")["schema"], "CoVaultReadproof.R2")

    def test_different_bytes_never_overwrite(self):
        k.write(self.root, VID, "w08-c.txt", b"first\n")
        self.assertEqual(k.write(self.root, VID, "w08-c.txt", b"second\n")["status"], "COLLISION_HOLD")
        self.assertEqual(self.bytes_at("w08-c.txt"), b"first\n")

    def test_bad_names_refused(self):
        for n in ("../escape.txt", "a/b.txt", ".w08tmp-1-x", ".hidden", "", "a\\b"):
            self.assertEqual(k.write(self.root, VID, n, b"x")["status"], "COLLISION_HOLD", n)
        self.assertFalse(os.path.exists(os.path.join(self.t.name, "escape.txt")))

    def test_readback_traversal_refused(self):
        open(os.path.join(self.t.name, "outside.txt"), "w").write("x")
        self.assertEqual(k.readback(self.root, VID, "../outside.txt")["verdict"], "MISMATCH_OR_ABSENT")

    def test_unmounted_root_is_unreachable_and_not_created(self):
        ghost = os.path.join(self.t.name, "not-mounted")
        self.assertEqual(k.write(ghost, VID, "w08-x.txt", b"x")["status"], "RECEIVER_UNREACHABLE")
        self.assertFalse(os.path.exists(ghost))
        self.assertEqual(k.readback(ghost, VID, "canary/w08-x.txt")["verdict"], "RECEIVER_UNREACHABLE")

    def test_crash_leftover_is_counted_not_deleted(self):
        os.makedirs(os.path.join(self.root, "canary"))
        dead = os.path.join(self.root, "canary", ".w08tmp-999-deadbeef")
        open(dead, "wb").write(b"partial")
        r = k.write(self.root, VID, "w08-after-crash.txt", b"ok\n")
        self.assertEqual((r["status"], r["foreign_tmp_leftovers"]), ("WRITTEN_PENDING_READBACK", 1))
        self.assertTrue(os.path.exists(dead))
        self.assertEqual(sorted(os.listdir(os.path.join(self.root, "canary"))),
                         [".w08tmp-999-deadbeef", "w08-after-crash.txt"])   # own tmp cleaned

    def test_no_hardlink_filesystem_falls_back_create_only(self):
        with mock.patch.object(k.os, "link", side_effect=PermissionError(1, "no links")):
            r = k.write(self.root, VID, "w08-smb.txt", b"x\n")
            self.assertEqual((r["status"], r["write_mode"]),
                             ("WRITTEN_PENDING_READBACK", "excl_create_nonatomic_fallback"))
            self.assertEqual(k.write(self.root, VID, "w08-smb.txt", b"y\n")["status"], "COLLISION_HOLD")
        self.assertEqual(self.bytes_at("w08-smb.txt"), b"x\n")

    def test_readback_detects_tamper(self):
        w = k.write(self.root, VID, "w08-t.txt", b"orig\n")
        open(os.path.join(self.root, "canary", "w08-t.txt"), "wb").write(b"tampered\n")
        rb = k.readback(self.root, VID, w["rel"], w["sha256"])
        self.assertEqual(rb["verdict"], "MISMATCH_OR_ABSENT")
        with self.assertRaises(ValueError):
            k.assemble(w, rb, "rcv")

    def _race(self, payloads, name="w08-contended.txt"):
        with ProcessPoolExecutor(max_workers=len(payloads)) as ex:
            return list(ex.map(_race_writer, [(self.root, name, p) for p in payloads]))

    def test_concurrent_processes_different_bytes_exactly_one_winner(self):
        for _ in range(5):
            name = "w08-race-%s.txt" % os.urandom(3).hex()
            payloads = [b"writer %d\n" % i for i in range(8)]
            res = [_r for _r in self._race(payloads, name)]
            win = [i for i, r in enumerate(res) if r["status"] == "WRITTEN_PENDING_READBACK"]
            self.assertEqual(len(win), 1, [r["status"] for r in res])
            self.assertEqual(sum(r["status"] == "COLLISION_HOLD" for r in res), 7)
            self.assertEqual(self.bytes_at(name), payloads[win[0]])
        left = [x for x in os.listdir(os.path.join(self.root, "canary")) if x.startswith(".w08tmp-")]
        self.assertEqual(left, [])

    def test_concurrent_processes_same_bytes_one_write_rest_noop(self):
        res = self._race([b"same\n"] * 8, "w08-same.txt")
        st = sorted(r["status"] for r in res)
        self.assertEqual(st, ["NOOP_ALREADY_PRESENT"] * 7 + ["WRITTEN_PENDING_READBACK"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
