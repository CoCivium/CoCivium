#!/usr/bin/env python3
"""R1 passport tests: R0 parity on R0 fixtures + the five R0 falsifiers now HOLD."""
import os, shutil, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, ".."))
import fanin, fixture_repo  # noqa: E402
from passport_r1 import validate  # noqa: E402

C2 = "fcc430573e71c96ee9bd404693d56801dea2b39b"
SRC_SHA = fanin.sha256_hex(b"source v2\n")
R = "fixture://w10"


def fixture(**o):  # mirrors R0 fixture()
    p = dict(worker_id="candidate-worker", provider="unknown", model_id="unknown",
             source_ref="SESSION_BOOTSTRAP.md", source_revision="example-only",
             capabilities=["read-only-review"], limitations=["no-runtime-access"],
             tool_access=[], authority_scope="read-only", privacy_scope="public-safe",
             alternatives=["human-review"], recommended_work_id=None,
             receiver_id=None, receiver_readproof=None)
    p.update(o)
    return p


def good(**o):
    p = fixture(source_ref="src/input.md", source_revision=C2, receiver_id="claude-w10",
                worker_id="claude-w10",
                receiver_readproof={"uri": f"{R}@{C2}:src/input.md", "sha256": SRC_SHA,
                                    "observed_utc": "2026-11-21T03:50:00Z"})
    p.update(o)
    return p


class R1(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="w10pp_")
        cls.repo = os.path.join(cls.tmp, "repo")
        fixture_repo.build(cls.repo)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def res(self):
        return fanin.Resolver({R: self.repo}, cache_dir=os.path.join(self.tmp, "c"), offline=True)

    # R0 parity (states R0 produces for its own fixtures, where still meaningful)
    def test_r0_missing_fields(self):
        self.assertEqual(validate({})[0], "HOLD_MISSING_FIELDS")

    def test_r0_unbound_source(self):
        self.assertEqual(validate(fixture(source_revision=""))[0], "HOLD_UNBOUND_SOURCE")

    def test_r0_no_pickup(self):
        self.assertEqual(validate(fixture(source_revision=C2))[0], "SOURCE_ONLY_NO_PICKUP")

    # R0 falsifiers now held
    def test_placeholder_revisions_hold(self):
        for rev in ("example-only", "HEAD", "main", "latest", "abc123"):
            self.assertEqual(validate(good(source_revision=rev))[0],
                             "HOLD_MUTABLE_OR_PLACEHOLDER_REVISION", rev)

    def test_free_text_readproof_holds(self):
        self.assertEqual(validate(good(receiver_readproof="yes I read it"))[0],
                         "HOLD_READPROOF_NOT_RECOMPUTABLE")

    def test_readproof_for_other_object_holds(self):
        rp = {"uri": f"{R}@{C2}:out/job.md", "sha256": SRC_SHA, "observed_utc": "x"}
        self.assertEqual(validate(good(receiver_readproof=rp))[0], "HOLD_READPROOF_NOT_BOUND_TO_SOURCE")

    def test_empty_limitations_hold(self):
        self.assertEqual(validate(good(limitations=[]))[0], "HOLD_NO_LIMITATIONS")

    def test_unevidenced_capabilities_flagged(self):
        st, fl = validate(good(capabilities=["github-write", "deploy"]))
        self.assertIn("CAPABILITY_UNEVIDENCED", fl)
        st, fl = validate(good(capabilities=[{"name": "read", "evidence": "git fetch log"}]))
        self.assertNotIn("CAPABILITY_UNEVIDENCED", fl)

    def test_doc_fields_flagged(self):
        _, fl = validate(good())
        self.assertIn("DOC_FIELD_ABSENT:task_evidence", fl)

    # recomputation
    def test_unverified_without_resolver(self):
        self.assertEqual(validate(good())[0], "RECEIVER_EVIDENCE_PRESENT_UNVERIFIED")

    def test_self_verification_is_not_independent(self):
        self.assertEqual(validate(good(), self.res(), "claude-w10")[0], "SELF_VERIFIED_NOT_INDEPENDENT")

    def test_independent_verifier_recomputes(self):
        self.assertEqual(validate(good(), self.res(), "chatgpt-incumbent")[0],
                         "RECEIVER_EVIDENCE_VERIFIED_NOT_ACCEPTANCE")

    def test_wrong_hash_detected(self):
        rp = dict(good()["receiver_readproof"], sha256="0" * 64)
        self.assertEqual(validate(good(receiver_readproof=rp), self.res(), "other")[0],
                         "HOLD_READPROOF_HASH_MISMATCH")

    def test_worker_as_own_receiver_is_legitimate(self):
        st, _ = validate(good(worker_id="claude-w10", receiver_id="claude-w10"), self.res(), "other")
        self.assertEqual(st, "RECEIVER_EVIDENCE_VERIFIED_NOT_ACCEPTANCE")

    def test_garbage(self):
        self.assertEqual(validate("x")[0], "HOLD_MISSING_FIELDS")


if __name__ == "__main__":
    unittest.main()
