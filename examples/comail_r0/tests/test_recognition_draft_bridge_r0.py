"""CoLUE + CoRecognition exact-current-draft binding, synthetic/no-send tests."""
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from outreach_stage_gate_r0 import DraftEvidence, evaluate_with_recognition
from recognition_stage_r0 import SCHEMA as RECOGNITION_SCHEMA

H = sha256(b"synthetic current draft bytes; no personal content").hexdigest()
OTHER = sha256(b"synthetic changed draft bytes").hexdigest()


def draft():
    return DraftEvidence(
        work_id="synthetic-mail.work.v1", draft_id="synthetic-draft-1",
        draft_mailbox_id="account-A", connected_mailbox_id="account-A",
        source_revision="src-v1", current_source_revision="src-v1",
        content_sha256=H, recipient_route_ref="private:synthetic-route",
        recipient_route_verified=True, relationship_provenance_ref="private:synthetic-history",
        sender_authorized_for_mailbox=True, thread_or_new_route_verified=True,
        latest_thread_and_sent_checked=True, duplicate_outreach_checked=True,
        consent_or_lawful_basis_ref="private:synthetic-basis", opt_out=False,
        factual_claims_reviewed=True, reviewed_content_sha256=H,
        approved_content_sha256=H,
        specific_send_authority_ref="private:synthetic-authorization-claim",
    )


def recognition(draft_digest=H):
    return {
        "schema": RECOGNITION_SCHEMA,
        "message_sha256": draft_digest,
        "reviewed_message_sha256": draft_digest,
        "relationship_stage": "FIRST_INTRODUCTION",
        "stage_evidence_ref": "private:synthetic-stage",
        "recipient_identity_verified": True,
        "contact_allowed": True,
        "recipient_disengaged": False,
        "intro_already_completed": False,
        "cross_channel_reset": False,
        "recognition_kind": "INTRO_CONTRIBUTION",
        "recognition_source_ref": "public:synthetic-citation",
        "source_verified": True,
        "context_relevant": True,
        "repeated_prior_claim": False,
        "new_achievement_verified": False,
        "noncoercive_reviewed": True,
    }


class RecognitionSenderShadowBridgeTests(unittest.TestCase):
    def test_positive_still_not_sent_or_provider_authorized(self):
        result = evaluate_with_recognition(draft(), recognition())
        self.assertEqual(result["state"], "PROVIDER_SEND_CANDIDATE_NOT_SENT")
        self.assertEqual(result["observed_effect"], "NONE")
        self.assertTrue(result["no_live_provider_enforcement"])
        self.assertIsNone(result["sender_provider_receipt"])
        self.assertFalse(result["delivery_verified"])

    def test_private_optout_from_sender_record_wins(self):
        d = replace(draft(), opt_out=True)
        r = evaluate_with_recognition(d, recognition())
        self.assertEqual(r["state"], "STAGED_HELD")
        self.assertIn("HOLD_OPTOUT", r["holds"])

    def test_recognition_disengagement_is_a_separate_hold(self):
        review = recognition()
        review["recipient_disengaged"] = True
        r = evaluate_with_recognition(draft(), review)
        self.assertIn("HOLD_RECIPIENT_DISENGAGED", r["holds"])

    def test_sender_route_mailbox_mismatch_holds(self):
        d = replace(draft(), connected_mailbox_id="account-B")
        r = evaluate_with_recognition(d, recognition())
        self.assertIn("HOLD_WRONG_MAILBOX", r["holds"])

    def test_review_reused_after_draft_edit_is_stale(self):
        d = replace(draft(), content_sha256=OTHER)
        r = evaluate_with_recognition(d, recognition())
        self.assertIn("HOLD_REVIEW_STALE_OR_ABSENT", r["holds"])
        self.assertIn("HOLD_APPROVAL_STALE_OR_ABSENT", r["holds"])
        self.assertIn("HOLD_RECOGNITION_REVIEW_BODY_CHANGED", r["holds"])

    def test_historical_message_hash_not_current_draft_hash(self):
        r = evaluate_with_recognition(draft(), recognition(OTHER))
        self.assertIn("HOLD_RECOGNITION_REVIEW_BODY_CHANGED", r["holds"])

    def test_second_introduction_is_suppressed(self):
        review = recognition()
        review.update(relationship_stage="WORKING_RELATIONSHIP",
                      intro_already_completed=True)
        r = evaluate_with_recognition(draft(), review)
        self.assertIn("HOLD_INTRODUCTION_ALREADY_ESTABLISHED", r["holds"])

    def test_same_stage_switching_channels_is_suppressed(self):
        review = recognition()
        review["cross_channel_reset"] = True
        r = evaluate_with_recognition(draft(), review)
        self.assertIn("HOLD_CROSS_CHANNEL_STAGE_RESET", r["holds"])

    def test_new_verified_achievement_can_be_reviewed_without_resending_intro(self):
        review = recognition()
        review.update(relationship_stage="ESTABLISHED",
                      intro_already_completed=True,
                      recognition_kind="NEW_ACHIEVEMENT",
                      new_achievement_verified=True)
        r = evaluate_with_recognition(draft(), review)
        self.assertEqual(r["recognition_status"], "RECOGNITION_CONTEXT_REVIEWED_ONLY")
        self.assertEqual(r["observed_effect"], "NONE")

    def test_fraudulent_review_cannot_override_no_consent(self):
        d = replace(draft(), consent_or_lawful_basis_ref=None)
        review = recognition()
        review["contact_allowed"] = True
        r = evaluate_with_recognition(d, review)
        self.assertIn("HOLD_CONSENT_OR_LAWFUL_BASIS", r["holds"])

    def test_wrong_sender_without_specific_authority_cannot_be_upgraded(self):
        d = replace(draft(), sender_authorized_for_mailbox=False, specific_send_authority_ref=None)
        r = evaluate_with_recognition(d, recognition())
        self.assertIn("HOLD_SENDER_AUTHORITY", r["holds"])
        self.assertIn("HOLD_SPECIFIC_SEND_AUTHORITY", r["holds"])

if __name__ == "__main__":
    unittest.main()
