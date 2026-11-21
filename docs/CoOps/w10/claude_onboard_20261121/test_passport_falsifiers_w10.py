"""W10 falsifiers for tests/test_coomni_capability_passport_r0.validate (candidate @ a34c5665).
Each test PASSES when the weakness is present, i.e. documents what the validator currently accepts."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tests"))
from test_coomni_capability_passport_r0 import validate, fixture

OK = "RECEIVER_EVIDENCE_PRESENT_NOT_ACCEPTANCE"

class Falsifiers(unittest.TestCase):
    def test_self_receipt_accepted(self):
        # receiver is the worker itself: a self-ACK reaches the top state
        p = fixture(worker_id="w", receiver_id="w", receiver_readproof="trust me")
        self.assertEqual(validate(p)[0], OK)

    def test_free_text_readproof_accepted(self):
        # no uri/hash/origin structure is required of the readproof
        self.assertEqual(validate(fixture(receiver_id="r", receiver_readproof="yes I read it"))[0], OK)

    def test_placeholder_revision_counts_as_bound(self):
        # 'example-only', 'HEAD', 'main' all pass as a bound source revision
        for rev in ("example-only", "HEAD", "main", "latest"):
            self.assertEqual(validate(fixture(source_revision=rev, receiver_id="r",
                                              receiver_readproof="x"))[0], OK, rev)

    def test_readproof_not_bound_to_source(self):
        # proof about a different object than source_ref still passes
        p = fixture(source_ref="SESSION_BOOTSTRAP.md", source_revision="a"*40, receiver_id="r",
                    receiver_readproof={"path": "README.md", "sha256": "0"*64})
        self.assertEqual(validate(p)[0], OK)

    def test_capability_claims_unchecked(self):
        # claims of write/runtime capability need no evidence; empty limitations accepted
        p = fixture(capabilities=["github-write", "deploy"], limitations=[], authority_scope="all",
                    receiver_id="r", receiver_readproof="x")
        self.assertEqual(validate(p)[0], OK)

    def test_doc_fields_missing_from_contract(self):
        # handoff doc requires 'unavailable capabilities', 'selected WorkID' and 'task evidence';
        # the contract has no unavailable/task_evidence fields and calls the WorkID 'recommended'
        from test_coomni_capability_passport_r0 import REQUIRED
        for f in ("unavailable_capabilities", "task_evidence", "selected_work_id"):
            self.assertNotIn(f, REQUIRED)

if __name__ == "__main__":
    unittest.main()
