"""Cross-PR synthetic contract: no provider access, no invented identities."""
from dataclasses import replace
from hashlib import sha256
import unittest

from examples.corecognition_r0.policy import Context
from examples.corecognition_r0.fanin_r0 import compose
from examples.comail_r0.corecognition_stage_r0 import RecognitionCue, RecognitionReview


def digest(x: str) -> str:
    return sha256(x.encode("utf-8")).hexdigest()


class FanInTests(unittest.TestCase):
    def setUp(self):
        d = digest("fictional-note-v0")
        self.bio = RecognitionCue("older-work-credit", "BIOGRAPHICAL", "fixture:source-old", True, True)
        self.reply = RecognitionCue(
            "new-factual-contribution", "CONTRIBUTION", "fixture:new-reply",
            True, True, newly_observed_event_ref="fixture:event-2"
        )
        self.milestone = RecognitionCue(
            "new-evidenced-milestone", "MILESTONE", "fixture:milestone-3",
            True, True, newly_observed_event_ref="fixture:event-3"
        )
        self.review = RecognitionReview(
            work_id="synthetic-work", content_sha256=d, reviewed_content_sha256=d,
            labelled_entire_message=True, relationship_stage="INTRODUCTION",
            stage_source_ref="fixture:relationship", stage_source_revision="r1",
            current_stage_source_revision="r1", known_prior_claim_keys=(),
            recognition_cues=(self.bio,), prior_claim_inventory_reviewed=True
        )

    def check_effectless(self, result):
        self.assertEqual(result["effect"], "NONE")
        self.assertFalse(result["provider_send_authorized"])
        self.assertFalse(result["recipient_contacted"])
        self.assertFalse(result["receiver_ack"])
        self.assertFalse(result["source_assertions_independently_verified"])

    def test_grounded_old_work_at_intro_is_candidate_but_holds_provenance(self):
        c = Context(stage="first", evidence="verified", relevant=True, new_event=False)
        r = compose(c, self.review)
        self.assertEqual(r["recognition_mode"], "FIRST_CONTACT_SPECIFIC")
        self.assertIn("HOLD_INDEPENDENT_SOURCE_AND_SEMANTIC_REVIEW", r["holds"])
        self.check_effectless(r)

    def test_intro_can_be_nonaligned_but_no_implied_send(self):
        c = Context(stage="first", evidence="none")
        r = compose(c, replace(self.review, recognition_cues=()))
        self.assertEqual(r["state"], "NO_PRAISE_EDITORIAL_CANDIDATE_NOT_SENT")
        self.check_effectless(r)

    def test_already_recognized_is_suppressed(self):
        c = Context(stage="first", evidence="verified", relevant=True,
                    new_event=True, already_acknowledged=True)
        r = compose(c, self.review)
        self.assertIn("HOLD_RECOGNITION_MODE_SUPPRESSED", r["holds"])

    def test_quiet_at_intro_suppresses_unsolicited_praise(self):
        c = Context(stage="first", preference="quiet", evidence="verified",
                    relevant=True, new_event=True)
        r = compose(c, self.review)
        self.assertEqual(r["recognition_mode"], "NONE")
        self.assertIn("HOLD_RECOGNITION_MODE_SUPPRESSED", r["holds"])

    def test_off_requested_verified_factual_credit_is_not_a_compliment(self):
        c = Context(stage="ongoing", preference="off", evidence="verified",
                    explicitly_requested=True)
        review = replace(self.review, relationship_stage="ESTABLISHED", recognition_cues=())
        r = compose(c, review)
        self.assertEqual(r["recognition_mode"], "FACTUAL_CREDIT_ONLY")
        self.assertEqual(r["state"], "NO_PRAISE_EDITORIAL_CANDIDATE_NOT_SENT")
        self.check_effectless(r)

    def test_off_no_evidence_does_not_invent_credit(self):
        c = Context(stage="ongoing", preference="off", evidence="none",
                    explicitly_requested=True)
        r = compose(c, replace(self.review, relationship_stage="ESTABLISHED", recognition_cues=()))
        self.assertEqual(r["recognition_mode"], "NONE")
        self.check_effectless(r)

    def test_small_new_reply_may_be_factual_but_not_unsolicited_praise(self):
        c = Context(stage="ongoing", evidence="verified", relevant=True,
                    new_event=True, materiality=1)
        r = compose(c, replace(self.review, relationship_stage="EARLY_EXCHANGE",
                               recognition_cues=(self.reply,)))
        self.assertEqual(r["recognition_mode"], "NONE")
        self.assertIn("HOLD_RECOGNITION_MODE_SUPPRESSED", r["holds"])

    def test_material_new_milestone_requires_independent_review(self):
        c = Context(stage="ongoing", evidence="verified", relevant=True,
                    new_event=True, materiality=3)
        r = compose(c, replace(self.review, relationship_stage="ESTABLISHED",
                               recognition_cues=(self.milestone,)))
        self.assertEqual(r["recognition_mode"], "NEW_MILESTONE_BRIEF")
        self.assertIn("HOLD_INDEPENDENT_SOURCE_AND_SEMANTIC_REVIEW", r["holds"])

    def test_mismatched_first_and_established_stage_holds(self):
        c = Context(stage="first", evidence="verified", relevant=True, new_event=False)
        r = compose(c, replace(self.review, relationship_stage="ESTABLISHED",
                               recognition_cues=()))
        self.assertIn("HOLD_STAGE_ALIGNMENT", r["holds"])

    def test_stale_review_hash_holds_even_when_mode_allows(self):
        c = Context(stage="first", evidence="verified", relevant=True, new_event=False)
        r = compose(c, replace(self.review, reviewed_content_sha256=digest("changed")))
        self.assertIn("HOLD_STALE_CONTENT_REVIEW", r["holds"])

    def test_relabelled_old_praise_never_silently_promoted(self):
        c = Context(stage="ongoing", evidence="verified", relevant=True,
                    new_event=True, materiality=3)
        forged = replace(self.milestone, claim_key="invented-new-key",
                         source_ref="fixture:unverified", newly_observed_event_ref="fixture:fake")
        r = compose(c, replace(self.review, relationship_stage="ESTABLISHED",
                               recognition_cues=(forged,)))
        self.assertIn("HOLD_INDEPENDENT_SOURCE_AND_SEMANTIC_REVIEW", r["holds"])
        self.check_effectless(r)

    def test_unreviewed_message_spans_hold_without_praise(self):
        c = Context(stage="ongoing")
        r = compose(c, replace(self.review, relationship_stage="COLLABORATIVE",
                               recognition_cues=(), labelled_entire_message=False))
        self.assertIn("HOLD_UNREVIEWED_MESSAGE_SPANS", r["holds"])

    def test_invalid_types_fail_closed(self):
        with self.assertRaises(TypeError):
            compose(object(), self.review)
        with self.assertRaises(TypeError):
            compose(Context(stage="first"), object())

    def test_no_person_or_message_leak_to_projection(self):
        c = Context(stage="first", evidence="verified", relevant=True, new_event=True)
        private = replace(self.review, work_id="secret@example.invalid",
                          stage_source_ref="private-story")
        r = compose(c, private)
        self.assertNotIn("secret@example.invalid", str(r))
        self.assertNotIn("private-story", str(r))
        self.check_effectless(r)


if __name__ == "__main__":
    unittest.main()
