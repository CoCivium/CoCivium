#!/usr/bin/env python3
"""Stdlib tests for covault_readproof_validator R1. Run: python3 -I -B test_covault_readproof.py"""
import copy
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from covault_readproof_validator import evaluate, load_receipt, validate, DuplicateKey  # noqa: E402

EX = os.path.join(HERE, "examples")
BODY = b"W08 canary (synthetic example, not landed). harmless text.\n"


def load(name):
    with open(os.path.join(EX, name + ".json"), encoding="utf-8") as fh:
        return load_receipt(fh.read())


def rules(r, b=None):
    return {rule for rule, _ in validate(r, b)}


class Required(unittest.TestCase):
    """Packet tests (a)-(d) plus the accept control."""

    def test_accept_control(self):
        r = load("accept_keep_master")
        self.assertEqual(validate(r), [])
        self.assertEqual(evaluate(r)[0], "RECEIVER_READBACK")

    def test_a_sender_only_receipt(self):
        self.assertEqual(rules(load("reject_a_sender_only")), {"L3"})

    def test_b_hash_mismatch(self):
        self.assertEqual(rules(load("reject_b_hash_mismatch")), {"L6"})

    def test_c_missing_readback(self):
        self.assertEqual(rules(load("reject_c_missing_readback")), {"L5"})

    def test_d_drain_without_retention_authority(self):
        self.assertEqual(rules(load("reject_d_drain_no_authority")), {"R1"})

    def test_declared_expectations_match(self):
        for fn in sorted(x for x in os.listdir(EX) if x.endswith(".json")):
            r = load(fn[:-5])
            exp = r["expected"].split(":")
            got = "PASS" if not validate(r) else "HOLD"
            self.assertEqual(got, exp[0], fn)
            if exp[0] == "HOLD":
                self.assertIn(exp[1], rules(r), fn)
            else:
                self.assertEqual(evaluate(r)[0], exp[1], fn)


class R0Weaknesses(unittest.TestCase):
    """The four weaknesses published with R0, now closed."""

    def setUp(self):
        self.ok = load("accept_keep_master")

    def test_w1_freeform_landing_ref_rejected(self):
        r = copy.deepcopy(self.ok)
        r["receiver"]["landing_ref"] = "self-reported"
        self.assertEqual(rules(r), {"L4"})
        r["receiver"]["landing_ref"] = dict(self.ok["receiver"]["landing_ref"], commit="abc")
        self.assertEqual(rules(r), {"L4"})

    def test_w2_self_asserted_identity_caps_state(self):
        r = load("hold_self_asserted_keep_master")
        self.assertEqual(evaluate(r)[0], "HASH_VERIFIED")
        self.assertEqual(rules(r), {"A1"})
        r2 = copy.deepcopy(self.ok)
        r2["receiver"]["attestation"]["verifier_identity"] = r2["sender"]["identity"]
        self.assertEqual(rules(r2), {"A1"})
        r3 = copy.deepcopy(self.ok)
        r3["receiver"]["attestation"]["verified"] = "true"  # string is not True
        self.assertEqual(rules(r3), {"A1"})

    def test_w3_duplicate_keys_rejected(self):
        with open(os.path.join(EX, "reject_dup_keys.json.txt"), encoding="utf-8") as fh:
            txt = fh.read()
        json.loads(txt)  # stock parser silently accepts it
        with self.assertRaises(DuplicateKey):
            load_receipt(txt)

    def test_w4_self_readback_caps_state(self):
        r = copy.deepcopy(self.ok)
        r["readback"]["reader_identity"] = r["sender"]["identity"]
        self.assertEqual(evaluate(r)[0], "HASH_VERIFIED")
        self.assertEqual(rules(r), {"A1"})

    def test_none_disposition_reports_state_without_blocking(self):
        r = load("state_hash_verified_none")
        self.assertEqual(validate(r), [])
        self.assertEqual(evaluate(r)[0], "HASH_VERIFIED")


class R2FsReceiver(unittest.TestCase):
    """LAN/NAS receiver (MasterPlan: CoVault/server), pointer-only public receipts."""

    def setUp(self):
        self.fs = load("accept_fs_keep_master")

    def test_fs_accept(self):
        self.assertEqual(validate(self.fs), [])
        self.assertEqual(evaluate(self.fs)[0], "RECEIVER_READBACK")

    def test_raw_path_and_unc_leak_rejected(self):
        self.assertEqual(rules(load("reject_fs_raw_path_leak")), {"P1"})

    def test_each_leak_form_rejected_anywhere_in_receipt(self):
        for leak in ("D:\\CoCivium\\CoVault\\x", "\\\\nas01\\CoVault", "/volume1/CoVault/x",
                     "smb://nas01/covault", "file:///mnt/covault/x"):
            r = copy.deepcopy(self.fs)
            r["readback"]["method"] = leak
            self.assertEqual(rules(r), {"P1"}, leak)

    def test_public_https_evidence_not_a_leak(self):
        r = copy.deepcopy(self.fs)
        r["receiver"]["attestation"]["evidence_uri"] = "https://example.org/attest/1"
        self.assertEqual(validate(r), [])

    def test_pointer_mismatch(self):
        self.assertEqual(rules(load("reject_fs_pointer_mismatch")), {"L4"})

    def test_fs_bytes_mismatch(self):
        r = copy.deepcopy(self.fs)
        r["receiver"]["landing_ref"]["bytes"] += 1
        self.assertEqual(rules(r), {"L4"})

    def test_fs_kind_refused_under_r1_schema(self):
        r = copy.deepcopy(self.fs)
        r["schema"] = "CoVaultReadproof.R1"
        self.assertEqual(rules(r), {"L4"})

    def test_r1_receipts_not_subject_to_p1(self):
        r = load("accept_keep_master")
        r["readback"]["method"] = "file:///tmp/x"
        self.assertEqual(validate(r), [])


class Adversarial(unittest.TestCase):
    def setUp(self):
        self.ok = load("accept_keep_master")

    def mut(self, fn):
        r = copy.deepcopy(self.ok)
        fn(r)
        return r

    def test_receiver_block_absent(self):
        self.assertIn("L3", rules(self.mut(lambda r: r.pop("receiver"))))

    def test_receiver_attested_by_sender(self):
        self.assertIn("L3", rules(self.mut(lambda r: r["receiver"].update(attested_by="claude-w08-sender"))))

    def test_readback_same_session_as_sender(self):
        self.assertEqual(rules(self.mut(lambda r: r["readback"].update(session_id="S1-w08"))), {"L5"})

    def test_readback_same_session_as_writer(self):
        self.assertEqual(rules(self.mut(lambda r: r["readback"].update(session_id="RCV-1"))), {"L5"})

    def test_readback_without_reader_identity(self):
        self.assertEqual(rules(self.mut(lambda r: r["readback"].pop("reader_identity"))), {"L5"})

    def test_stored_hash_mismatch(self):
        self.assertEqual(rules(self.mut(lambda r: r["receiver"].update(stored_sha256="0" * 64))), {"L6"})

    def test_uppercase_hash_rejected(self):
        self.assertIn("L2", rules(self.mut(lambda r: r["object"].update(sha256=r["object"]["sha256"].upper()))))

    def test_bool_bytes_rejected(self):
        self.assertIn("L2", rules(self.mut(lambda r: r["object"].update(bytes=True))))

    def test_readback_before_landing(self):
        self.assertEqual(rules(self.mut(lambda r: r["readback"].update(read_utc="2026-11-18T17:00:00Z"))), {"L7"})

    def test_non_object_receipt(self):
        self.assertEqual(evaluate([])[0], "HOLD")

    def _drain(self, authority, granted, expires=None):
        def f(r):
            r["disposition"] = "DRAIN_SOURCE"
            r["drain_utc"] = "2026-11-18T17:40:00Z"
            r["retention"] = {"authority_id": "auth:x", "policy": "keep-90d",
                              "authority_identity": authority, "granted_utc": granted}
            if expires:
                r["retention"]["expires_utc"] = expires
        return self.mut(f)

    def test_drain_self_authorized(self):
        self.assertEqual(rules(self._drain("claude-w08-sender", "2026-11-18T17:35:00Z")), {"R2"})

    def test_drain_authority_late_or_expired(self):
        self.assertEqual(rules(self._drain("retention-steward", "2026-11-18T17:45:00Z")), {"R3"})
        self.assertEqual(rules(self._drain("retention-steward", "2026-11-18T17:35:00Z",
                                           "2026-11-18T17:39:00Z")), {"R3"})

    def test_drain_with_valid_authority_passes(self):
        self.assertEqual(validate(self._drain("retention-steward", "2026-11-18T17:35:00Z")), [])

    def test_drain_valid_authority_but_self_asserted_receiver_holds(self):
        r = self._drain("retention-steward", "2026-11-18T17:35:00Z")
        del r["receiver"]["attestation"]
        self.assertEqual(rules(r), {"A1"})

    def test_object_bytes_rehash_and_blob(self):
        self.assertEqual(validate(self.ok, BODY), [])
        self.assertIn("L2", rules(self.ok, b"tampered\n"))


if __name__ == "__main__":
    unittest.main(verbosity=1)
