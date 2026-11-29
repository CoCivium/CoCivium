"""Integration challenges for shadow-only CoMail + CoRecognition review."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from stage_review_r0 import SCHEMA, evaluate, evaluate_with_recognition
from recognition_stage_r0 import SCHEMA as REC_SCHEMA


class CoRecognitionBridgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads((ROOT / "fixture.json").read_text(encoding="utf-8"))

    def stage(self):
        f = self.fixture
        return {
            "schema": SCHEMA,
            "stage_id": "fictional.intro.stage.v1",
            "predecessor_stage_id": None,
            "resource_id": f["resource"]["resource_id"],
            "pinned_resource_sha256": f["resource"]["current_sha256"],
            "pinned_message_sha256": f["fixed_message"]["sha256"],
            "policy_revision": "recognition.review.v1",
            "current_policy_revision": "recognition.review.v1",
            "sender_qualified": True,
            "recipient_qualified": True,
            "thread_qualified": True,
            "claims_reviewed": True,
            "consent_checked": True,
            "delivery": "NOT_SENT",
        }

    def review(self, stage):
        return {
            "schema": REC_SCHEMA,
            "message_sha256": stage["pinned_message_sha256"],
            "reviewed_message_sha256": stage["pinned_message_sha256"],
            "relationship_stage": "FIRST_INTRODUCTION",
            "stage_evidence_ref": "private:fictional-introduction",
            "recipient_identity_verified": True,
            "contact_allowed": True,
            "recipient_disengaged": False,
            "intro_already_completed": False,
            "cross_channel_reset": False,
            "recognition_kind": "INTRO_CONTRIBUTION",
            "recognition_source_ref": "public:fictional-citation",
            "source_verified": True,
            "context_relevant": True,
            "repeated_prior_claim": False,
            "new_achievement_verified": False,
            "noncoercive_reviewed": True,
        }

    def test_pass_still_requires_actual_sender_effect(self):
        stage = self.stage()
        out = evaluate_with_recognition(self.fixture, stage, self.review(stage))
        self.assertEqual(out["status"], "READY_FOR_EXPLICIT_HUMAN_REVIEW")
        self.assertEqual(out["effect"], "NONE")
        self.assertEqual(out["delivery"], "NOT_SENT")
        self.assertEqual(out["sender_authority"], "NOT_GRANTED")
        self.assertEqual(out["recognition_status"], "RECOGNITION_CONTEXT_REVIEWED_ONLY")

    def test_exclusion_after_introduction_does_not_inherit_old_pass(self):
        stage = self.stage()
        review = self.review(stage)
        review.update(relationship_stage="WORKING_RELATIONSHIP", intro_already_completed=True)
        out = evaluate_with_recognition(self.fixture, stage, review)
        self.assertEqual(out["status"], "HOLD_FOR_REQUALIFICATION")
        self.assertIn("HOLD_INTRODUCTION_ALREADY_ESTABLISHED", out["reasons"])

    def test_unverified_source_still_holds_when_other_five_stage_checks_pass(self):
        stage = self.stage()
        review = self.review(stage)
        review["source_verified"] = False
        self.assertIn("HOLD_RECOGNITION_SOURCE_UNVERIFIED",
                      evaluate_with_recognition(self.fixture, stage, review)["reasons"])

    def test_optout_recognition_holds_even_if_old_gate_fixture_passes(self):
        stage = self.stage()
        review = self.review(stage)
        review["contact_allowed"] = False
        self.assertEqual(evaluate(self.fixture, stage)["status"], "READY_FOR_EXPLICIT_HUMAN_REVIEW")
        self.assertEqual(evaluate_with_recognition(self.fixture, stage, review)["status"],
                         "HOLD_FOR_REQUALIFICATION")

    def test_body_hash_bound_to_historical_stage_message(self):
        stage = self.stage()
        review = self.review(stage)
        review["reviewed_message_sha256"] = "a" * 64
        self.assertIn("HOLD_RECOGNITION_REVIEW_BODY_CHANGED",
                      evaluate_with_recognition(self.fixture, stage, review)["reasons"])

    def test_policy_version_changed_holds_even_if_recognition_review_passes(self):
        stage = self.stage()
        stage["current_policy_revision"] = "recognition.review.v2"
        out = evaluate_with_recognition(self.fixture, stage, self.review(stage))
        self.assertIn("REVIEW_POLICY_EVOLVED", out["reasons"])

    def test_original_evaluate_unchanged_for_backward_compatibility(self):
        stage = self.stage()
        original = copy.deepcopy(stage)
        result = evaluate(self.fixture, stage)
        self.assertEqual(result["status"], "READY_FOR_EXPLICIT_HUMAN_REVIEW")
        self.assertEqual(stage, original)
        self.assertNotIn("recognition_status", result)

    def test_schema_excludes_raw_personal_identifiers(self):
        stage = self.stage()
        review = self.review(stage)
        review["recipient_email"] = "fictional@example.invalid"
        with self.assertRaises(ValueError):
            evaluate_with_recognition(self.fixture, stage, review)

if __name__ == "__main__":
    unittest.main()
