#!/usr/bin/env python3
"""Stdlib tests for covault_readproof_validator. Run: python3 -I test_covault_readproof.py"""
import copy
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from covault_readproof_validator import validate  # noqa: E402

EX = os.path.join(HERE, "examples")


def load(name):
    with open(os.path.join(EX, name + ".json"), encoding="utf-8") as fh:
        return json.load(fh)


def rules(r):
    return {rule for rule, _ in validate(r)}


class Required(unittest.TestCase):
    def test_accept_control(self):
        self.assertEqual(validate(load("accept_keep_master")), [])

    def test_a_sender_only_receipt(self):
        self.assertEqual(rules(load("reject_a_sender_only")), {"L3"})

    def test_b_hash_mismatch(self):
        self.assertEqual(rules(load("reject_b_hash_mismatch")), {"L6"})

    def test_c_missing_readback(self):
        self.assertEqual(rules(load("reject_c_missing_readback")), {"L5"})

    def test_d_drain_without_retention_authority(self):
        self.assertEqual(rules(load("reject_d_drain_no_authority")), {"R1"})

    def test_declared_expectations_match(self):
        for fn in sorted(os.listdir(EX)):
            r = load(fn[:-5])
            got = "PASS" if not validate(r) else "HOLD"
            self.assertEqual(got, r["expected"].split(":")[0], fn)
            if ":" in r["expected"]:
                self.assertIn(r["expected"].split(":")[1], rules(r), fn)


class Adversarial(unittest.TestCase):
    def setUp(self):
        self.ok = load("accept_keep_master")

    def test_receiver_block_absent(self):
        r = copy.deepcopy(self.ok); del r["receiver"]
        self.assertIn("L3", rules(r))

    def test_receiver_attested_by_sender(self):
        r = copy.deepcopy(self.ok); r["receiver"]["attested_by"] = r["sender"]["identity"]
        self.assertIn("L3", rules(r))

    def test_readback_same_session_as_sender(self):
        r = copy.deepcopy(self.ok); r["readback"]["session_id"] = r["sender"]["session_id"]
        self.assertEqual(rules(r), {"L5"})

    def test_readback_same_session_as_writer(self):
        r = copy.deepcopy(self.ok); r["readback"]["session_id"] = r["receiver"]["write_session_id"]
        self.assertEqual(rules(r), {"L5"})

    def test_stored_hash_mismatch(self):
        r = copy.deepcopy(self.ok); r["receiver"]["stored_sha256"] = "0" * 64
        self.assertEqual(rules(r), {"L6"})

    def test_uppercase_hash_rejected(self):
        r = copy.deepcopy(self.ok); r["object"]["sha256"] = r["object"]["sha256"].upper()
        self.assertIn("L2", rules(r))

    def test_readback_before_landing(self):
        r = copy.deepcopy(self.ok); r["readback"]["read_utc"] = "2026-11-18T17:00:00Z"
        self.assertEqual(rules(r), {"L7"})

    def test_drain_self_authorized(self):
        r = copy.deepcopy(self.ok); r["disposition"] = "DRAIN_SOURCE"; r["drain_utc"] = "2026-11-18T17:40:00Z"
        r["retention"] = {"authority_id": "auth:x", "policy": "keep-90d", "authority_identity": r["sender"]["identity"],
                          "granted_utc": "2026-11-18T17:35:00Z"}
        self.assertEqual(rules(r), {"R2"})

    def test_drain_authority_late_or_expired(self):
        r = copy.deepcopy(self.ok); r["disposition"] = "DRAIN_SOURCE"; r["drain_utc"] = "2026-11-18T17:40:00Z"
        r["retention"] = {"authority_id": "auth:x", "policy": "keep-90d", "authority_identity": "retention-steward",
                          "granted_utc": "2026-11-18T17:45:00Z"}
        self.assertEqual(rules(r), {"R3"})
        r["retention"]["granted_utc"] = "2026-11-18T17:35:00Z"; r["retention"]["expires_utc"] = "2026-11-18T17:39:00Z"
        self.assertEqual(rules(r), {"R3"})

    def test_drain_with_valid_authority_passes(self):
        r = copy.deepcopy(self.ok); r["disposition"] = "DRAIN_SOURCE"; r["drain_utc"] = "2026-11-18T17:40:00Z"
        r["retention"] = {"authority_id": "auth:x", "policy": "keep-90d", "authority_identity": "retention-steward",
                          "granted_utc": "2026-11-18T17:35:00Z"}
        self.assertEqual(validate(r), [])

    def test_object_bytes_rehash(self):
        self.assertEqual(validate(self.ok, b"W08 canary (synthetic example, not landed). harmless text.\n"), [])
        self.assertIn("L2", rules_with(self.ok, b"tampered\n"))


def rules_with(r, b):
    return {rule for rule, _ in validate(r, b)}


if __name__ == "__main__":
    unittest.main(verbosity=2)
