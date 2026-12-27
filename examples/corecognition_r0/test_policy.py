"""Synthetic policy regression checks: no user-specific data."""
import unittest
from policy import Context, decide

class CoRecognitionTests(unittest.TestCase):
    def mode(self, **kwargs):
        return decide(Context(**kwargs)).mode

    def test_first_introduction_once(self):
        self.assertEqual(self.mode(stage="first", evidence="user_supplied", relevant=True, new_event=True), "FIRST_CONTACT_SPECIFIC")

    def test_first_introduction_without_evidence_is_plain(self):
        self.assertEqual(self.mode(stage="first", relevant=True, new_event=True), "NONE")

    def test_repeat_suppressed_after_ack(self):
        self.assertEqual(self.mode(stage="first", evidence="verified", relevant=True, new_event=True, already_acknowledged=True), "NONE")

    def test_longtime_relationship_no_replay(self):
        self.assertEqual(self.mode(stage="ongoing", evidence="verified", relevant=True, new_event=False, materiality=3), "NONE")

    def test_real_milestone_can_receive_brief_ack(self):
        d=decide(Context(stage="ongoing", evidence="verified", relevant=True, new_event=True, materiality=3))
        self.assertEqual(d.mode, "NEW_MILESTONE_BRIEF")
        self.assertEqual(d.max_sentences_of_recognition, 1)

    def test_minor_progress_no_automatic_praise(self):
        self.assertEqual(self.mode(stage="ongoing", evidence="verified", relevant=True, new_event=True, materiality=2), "NONE")

    def test_quiet_opt_out_of_unsolicited_praise(self):
        self.assertEqual(self.mode(stage="ongoing", preference="quiet", evidence="verified", relevant=True, new_event=True, materiality=3), "NONE")

    def test_full_off_still_preserves_factual_credit_on_request(self):
        d=decide(Context(stage="ongoing", preference="off", explicitly_requested=True, evidence="verified"))
        self.assertEqual(d.mode, "FACTUAL_CREDIT_ONLY")
        self.assertEqual(d.max_sentences_of_recognition, 0)

    def test_user_requested_feedback_is_contextual(self):
        self.assertEqual(self.mode(stage="ongoing", evidence="verified", explicitly_requested=True), "REQUESTED_FACTUAL")

    def test_user_request_no_evidence_no_fake_praise(self):
        self.assertEqual(self.mode(stage="ongoing", evidence="none", explicitly_requested=True), "NONE")

    def test_no_inferred_personality_needed(self):
        self.assertEqual(set(Context.__dataclass_fields__), {"stage","preference","evidence","relevant","new_event","already_acknowledged","materiality","explicitly_requested"})

    def test_first_introduction_can_refer_to_old_work_once(self):
        self.assertEqual(self.mode(stage="first", evidence="verified", relevant=True,
                                   new_event=False, already_acknowledged=False),
                         "FIRST_CONTACT_SPECIFIC")

    def test_first_introduction_old_work_still_suppressed_if_acknowledged(self):
        self.assertEqual(self.mode(stage="first", evidence="verified", relevant=True,
                                   new_event=False, already_acknowledged=True), "NONE")

    def test_recognition_off_cannot_invent_requested_factual_credit(self):
        self.assertEqual(self.mode(stage="ongoing", preference="off",
                                   explicitly_requested=True, evidence="none"), "NONE")

    def test_quiet_first_introduction_suppresses_unsolicited_praise(self):
        self.assertEqual(self.mode(stage="first", preference="quiet", evidence="verified",
                                   relevant=True, new_event=True), "NONE")

    def test_quiet_explicit_evidence_bound_request_gets_factual_answer(self):
        self.assertEqual(self.mode(stage="first", preference="quiet", evidence="verified",
                                   relevant=True, explicitly_requested=True), "REQUESTED_FACTUAL")

    def test_off_with_evidence_still_allows_only_factual_credit_not_praise(self):
        d = decide(Context(stage="ongoing", preference="off", evidence="verified",
                           explicitly_requested=True))
        self.assertEqual(d.mode, "FACTUAL_CREDIT_ONLY")
        self.assertEqual(d.max_sentences_of_recognition, 0)

    def test_reject_unbounded_materiality(self):
        with self.assertRaises(ValueError):
            decide(Context(stage="ongoing", materiality=999))

if __name__ == "__main__":
    unittest.main()
