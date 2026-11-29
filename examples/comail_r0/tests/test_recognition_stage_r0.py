"""Synthetic CoRecognition+ parallel-branch challenge cases; never sends messages."""
import copy
import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from recognition_stage_r0 import SCHEMA, evaluate

H = hashlib.sha256(b"synthetic reviewed body with no real recipient").hexdigest()


def sample(kind="INTRO_CONTRIBUTION", stage="FIRST_INTRODUCTION"):
    return {
        "schema": SCHEMA,
        "message_sha256": H,
        "reviewed_message_sha256": H,
        "relationship_stage": stage,
        "stage_evidence_ref": "private:synthetic-relationship-context",
        "recipient_identity_verified": True,
        "contact_allowed": True,
        "recipient_disengaged": False,
        "intro_already_completed": False,
        "cross_channel_reset": False,
        "recognition_kind": kind,
        "recognition_source_ref": "public:fictional-source",
        "source_verified": True,
        "context_relevant": True,
        "repeated_prior_claim": False,
        "new_achievement_verified": False,
        "noncoercive_reviewed": True,
    }


class CoRecognitionStageTests(unittest.TestCase):
    def assert_hold(self, reason, **changes):
        r = sample()
        r.update(changes)
        out = evaluate(H, r)
        self.assertEqual(out["status"], "HOLD_RECOGNITION_REVIEW")
        self.assertIn(reason, out["holds"])
        self.assertEqual(out["effect"], "NONE")
        self.assertEqual(out["send_authority"], "NOT_GRANTED")

    def test_first_intro_source_grounded_only(self):
        out = evaluate(H, sample())
        self.assertEqual(out["status"], "RECOGNITION_CONTEXT_REVIEWED_ONLY")
        self.assertEqual(out["receiver_ack"], "UNPROVEN")

    def test_not_generic_compliment_at_first_intro(self):
        self.assert_hold("HOLD_GENERIC_FLATTERY", recognition_kind="GENERIC_PRAISE")

    def test_repeat_intro_at_early_dialogue(self):
        self.assert_hold("HOLD_INTRODUCTION_ALREADY_ESTABLISHED", relationship_stage="EARLY_DIALOGUE", intro_already_completed=True)

    def test_repeat_intro_at_working_relation(self):
        self.assert_hold("HOLD_INTRODUCTION_ALREADY_ESTABLISHED", relationship_stage="WORKING_RELATIONSHIP", intro_already_completed=True)

    def test_repeat_intro_at_established_relation(self):
        self.assert_hold("HOLD_INTRODUCTION_ALREADY_ESTABLISHED", relationship_stage="ESTABLISHED", intro_already_completed=True)

    def test_intro_again_same_stage(self):
        self.assert_hold("HOLD_INTRODUCTION_ALREADY_ESTABLISHED", intro_already_completed=True)

    def test_channel_switch_cannot_reset_first_intro(self):
        self.assert_hold("HOLD_CROSS_CHANNEL_STAGE_RESET", cross_channel_reset=True)

    def test_repeated_prior_praise_never_resends(self):
        self.assert_hold("HOLD_REPEAT_RECOGNITION", repeated_prior_claim=True)

    def test_relevant_contextual_reference_early(self):
        r = sample("CONTEXTUAL_REFERENCE", "EARLY_DIALOGUE")
        r["intro_already_completed"] = True
        self.assertEqual(evaluate(H, r)["status"], "RECOGNITION_CONTEXT_REVIEWED_ONLY")

    def test_established_contextual_reference(self):
        r = sample("CONTEXTUAL_REFERENCE", "ESTABLISHED")
        r["intro_already_completed"] = True
        self.assertEqual(evaluate(H, r)["status"], "RECOGNITION_CONTEXT_REVIEWED_ONLY")

    def test_contextual_reference_not_early_intro(self):
        self.assert_hold("HOLD_CONTEXTUAL_REFERENCE_STAGE", recognition_kind="CONTEXTUAL_REFERENCE")

    def test_material_new_achievement_is_allowed_when_verified(self):
        r = sample("NEW_ACHIEVEMENT", "ESTABLISHED")
        r["intro_already_completed"] = True
        r["new_achievement_verified"] = True
        self.assertEqual(evaluate(H, r)["status"], "RECOGNITION_CONTEXT_REVIEWED_ONLY")

    def test_achievement_without_evidence_is_held(self):
        self.assert_hold("HOLD_NEW_ACHIEVEMENT_UNVERIFIED", recognition_kind="NEW_ACHIEVEMENT", relationship_stage="ESTABLISHED")

    def test_wrong_recipient_identity_holds(self):
        self.assert_hold("HOLD_UNVERIFIED_RECIPIENT_IDENTITY", recipient_identity_verified=False)

    def test_opt_out_blocks_even_neutral_text(self):
        self.assert_hold("HOLD_CONTACT_NOT_ALLOWED", recognition_kind="NONE", recognition_source_ref=None, contact_allowed=False)

    def test_disengagement_blocks_praise(self):
        self.assert_hold("HOLD_RECIPIENT_DISENGAGED", recipient_disengaged=True)

    def test_unknown_stage_with_praise_holds(self):
        self.assert_hold("HOLD_RELATIONSHIP_STAGE_UNVERIFIED", relationship_stage="UNKNOWN", stage_evidence_ref=None)

    def test_unknown_stage_neutral_context_review_only(self):
        r = sample("NONE", "UNKNOWN")
        r["recognition_source_ref"] = None
        self.assertEqual(evaluate(H, r)["status"], "RECOGNITION_CONTEXT_REVIEWED_ONLY")

    def test_changed_body_is_not_approved(self):
        self.assert_hold("HOLD_RECOGNITION_REVIEW_BODY_CHANGED", message_sha256="f" * 64)

    def test_removed_source_is_not_grounded(self):
        self.assert_hold("HOLD_RECOGNITION_SOURCE_UNVERIFIED", recognition_source_ref=None)

    def test_source_unverified_is_held(self):
        self.assert_hold("HOLD_RECOGNITION_SOURCE_UNVERIFIED", source_verified=False)

    def test_context_is_irrelevant(self):
        self.assert_hold("HOLD_RECOGNITION_NOT_RELEVANT", context_relevant=False)

    def test_pressure_or_manipulation_holds(self):
        self.assert_hold("HOLD_PERSUASIVE_PRESSURE", noncoercive_reviewed=False)

    def test_neutral_has_no_recognition_source(self):
        self.assert_hold("HOLD_SILENT_RECOGNITION_EVIDENCE_CONFLICT", recognition_kind="NONE")

    def test_malformed_assertion_never_coerced(self):
        r = sample()
        r["contact_allowed"] = "true"
        with self.assertRaises(ValueError):
            evaluate(H, r)

    def test_no_private_recipient_metadata_or_extra_fields(self):
        r = sample()
        r["recipient_address"] = "nobody@example.invalid"
        with self.assertRaises(ValueError):
            evaluate(H, r)

    def test_no_mutation_deterministic_and_no_effect(self):
        r = sample()
        original = copy.deepcopy(r)
        a, b = evaluate(H, r), evaluate(H, r)
        self.assertEqual(a, b)
        self.assertEqual(r, original)
        self.assertNotIn("address", str(a).lower())

if __name__ == "__main__":
    unittest.main()
