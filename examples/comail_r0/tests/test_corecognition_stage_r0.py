"""Synthetic-only regression and negative-control fixtures."""
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from corecognition_stage_r0 import RecognitionCue, RecognitionReview, assess_recognition


def digest(content: str) -> str:
    return sha256(content.encode()).hexdigest()


class CoRecognitionTests(unittest.TestCase):
    def setUp(self):
        d = digest('fictional-message-v0')
        self.bio = RecognitionCue('work-on-boundaries', 'BIOGRAPHICAL', 'source:bio-1', True, True)
        self.reply = RecognitionCue('new-research-question', 'CONTRIBUTION', 'source:reply-2', True, True,
                                    newly_observed_event_ref='thread-event-2')
        self.milestone = RecognitionCue('new-publication-event', 'MILESTONE', 'source:milestone-3', True, True,
                                        newly_observed_event_ref='event-3')
        self.review = RecognitionReview(
            work_id='fixture-conversation', content_sha256=d,
            reviewed_content_sha256=d, labelled_entire_message=True,
            relationship_stage='INTRODUCTION', stage_source_ref='relation-1',
            stage_source_revision='r1', current_stage_source_revision='r1',
            known_prior_claim_keys=(), recognition_cues=(self.bio,),
            prior_claim_inventory_reviewed=True)

    def check_hold(self, reason, **changes):
        result = assess_recognition(replace(self.review, **changes))
        self.assertEqual(result['state'], 'EDITORIAL_HELD')
        self.assertIn(reason, result['holds'])
        self.assertEqual(result['effect'], 'NONE')
        self.assertFalse(result['provider_send_authorized'])

    def test_intro_specific_biographical_ack_is_candidate_not_send(self):
        d = assess_recognition(self.review)
        self.assertEqual(d['state'], 'EDITORIAL_CANDIDATE_ONLY')
        self.assertFalse(d['recipient_contacted'])

    def test_intro_without_any_praise_is_acceptable(self):
        self.assertEqual(assess_recognition(replace(self.review, recognition_cues=()))['state'],
                         'EDITORIAL_CANDIDATE_ONLY')

    def test_first_message_two_praise_cues_is_overdoing_it(self):
        self.check_hold('HOLD_EXCESS_PRAISE', recognition_cues=(self.bio, self.reply))

    def test_repeated_key_even_reworded_is_caught_if_labelled(self):
        self.check_hold('HOLD_REPEATED_RECOGNITION_CLAIM', known_prior_claim_keys=('work-on-boundaries',))

    def test_missing_source(self):
        self.check_hold('HOLD_UNVERIFIED_RECOGNITION',
                        recognition_cues=(replace(self.bio, source_ref=None),))

    def test_unverified_fact(self):
        self.check_hold('HOLD_UNVERIFIED_RECOGNITION',
                        recognition_cues=(replace(self.bio, factual_reviewed=False),))

    def test_generic_flattery(self):
        self.check_hold('HOLD_GENERIC_FLATTERY',
                        recognition_cues=(replace(self.bio, specific_relevance=False),))

    def test_claiming_a_recipient_endorses_the_project(self):
        self.check_hold('HOLD_INFLATED_AFFILIATION_OR_CLAIM',
                        recognition_cues=(replace(self.bio, implies_endorsement=True),))

    def test_claiming_to_finish_lifes_work(self):
        self.check_hold('HOLD_INFLATED_AFFILIATION_OR_CLAIM',
                        recognition_cues=(replace(self.bio, presumes_life_work_completed=True),))

    def test_early_reply_actual_new_contribution_allowed(self):
        x = replace(self.review, relationship_stage='EARLY_EXCHANGE',
                    recognition_cues=(self.reply,), known_prior_claim_keys=('work-on-boundaries',))
        self.assertEqual(assess_recognition(x)['state'], 'EDITORIAL_CANDIDATE_ONLY')

    def test_early_reply_bio_reprise_rejected(self):
        self.check_hold('HOLD_REPEAT_BIOGRAPHICAL_PRAISE_AFTER_INTRO',
                        relationship_stage='EARLY_EXCHANGE')

    def test_early_reply_no_recent_event_rejected(self):
        self.check_hold('HOLD_NO_NEW_CONTRIBUTION_OR_MILESTONE',
                        relationship_stage='EARLY_EXCHANGE', recognition_cues=(replace(self.reply,
                            newly_observed_event_ref=None),))

    def test_established_milestone_qualifies(self):
        x = replace(self.review, relationship_stage='ESTABLISHED', recognition_cues=(self.milestone,))
        self.assertEqual(assess_recognition(x)['state'], 'EDITORIAL_CANDIDATE_ONLY')

    def test_collaborative_reply_can_be_no_praise(self):
        x = replace(self.review, relationship_stage='COLLABORATIVE', recognition_cues=())
        self.assertEqual(assess_recognition(x)['state'], 'EDITORIAL_CANDIDATE_ONLY')

    def test_collaborative_new_contribution_can_be_recognized(self):
        x = replace(self.review, relationship_stage='COLLABORATIVE', recognition_cues=(self.reply,))
        self.assertEqual(assess_recognition(x)['state'], 'EDITORIAL_CANDIDATE_ONLY')

    def test_recipient_prefers_no_praise(self):
        self.check_hold('HOLD_RECIPIENT_RECOGNITION_PREFERENCE', receiver_prefers_no_praise=True)

    def test_preference_does_not_prevent_unflattering_plain_message(self):
        x = replace(self.review, recognition_cues=(), receiver_prefers_no_praise=True)
        self.assertEqual(assess_recognition(x)['state'], 'EDITORIAL_CANDIDATE_ONLY')

    def test_stale_editorial_digest_holds(self):
        self.check_hold('HOLD_STALE_CONTENT_REVIEW', reviewed_content_sha256=digest('prior-version'))

    def test_missing_message_review_holds(self):
        self.check_hold('HOLD_UNREVIEWED_MESSAGE_SPANS', labelled_entire_message=False)

    def test_stage_source_absent_holds(self):
        self.check_hold('HOLD_RELATION_STAGE_SOURCE', stage_source_ref=None)

    def test_stage_revision_drift_holds(self):
        self.check_hold('HOLD_RELATION_STAGE_DRIFT', current_stage_source_revision='r2')

    def test_unreviewed_claim_history_holds(self):
        self.check_hold('HOLD_PRIOR_RECOGNITION_HISTORY', prior_claim_inventory_reviewed=False)

    def test_same_claim_key_twice_holds(self):
        self.check_hold('HOLD_REPEATED_RECOGNITION_CLAIM', recognition_cues=(self.bio, self.bio))

    def test_unknown_stage_rejected(self):
        with self.assertRaises(ValueError):
            assess_recognition(replace(self.review, relationship_stage='MAGICAL_BEST_FRIEND'))

    def test_false_boolean_string_rejected(self):
        with self.assertRaises(ValueError):
            assess_recognition(replace(self.review, labelled_entire_message='true'))

    def test_raw_email_or_names_not_projected(self):
        result = str(assess_recognition(replace(self.review, work_id='secret@email.invalid',
                                                  stage_source_ref='personal-backstory-private')))
        self.assertNotIn('secret@email.invalid', result)
        self.assertNotIn('personal-backstory-private', result)

    def test_input_not_mutated(self):
        original = self.review
        assess_recognition(original)
        self.assertEqual(self.review, original)

    def test_deterministic(self):
        self.assertEqual(assess_recognition(self.review), assess_recognition(self.review))

    def test_too_many_cues_rejected(self):
        with self.assertRaises(ValueError):
            assess_recognition(replace(self.review, recognition_cues=(self.bio,) * 9))

    def test_invalid_claim_key_rejected(self):
        with self.assertRaises(ValueError):
            assess_recognition(replace(self.review, recognition_cues=(replace(self.bio, claim_key='not a key'),)))

    def test_malformed_digest_rejected(self):
        with self.assertRaises(ValueError):
            assess_recognition(replace(self.review, content_sha256='xyz'))

    def test_duplicate_history_keys_rejected(self):
        with self.assertRaises(ValueError):
            assess_recognition(replace(self.review, known_prior_claim_keys=('work-on-boundaries', 'work-on-boundaries')))

    def test_wrong_cue_type_rejected(self):
        with self.assertRaises(ValueError):
            assess_recognition(replace(self.review, recognition_cues=({'claim_key':'foo'},)))

    def test_new_milestone_is_not_claimed_verified_without_independent_readback(self):
        r = assess_recognition(replace(self.review, relationship_stage='ESTABLISHED',
                                      recognition_cues=(self.milestone,)))
        self.assertFalse(r['source_assertions_independently_verified'])
        self.assertFalse(r['provider_message_created'])
        self.assertFalse(r['receiver_ack'])

if __name__ == '__main__':
    unittest.main(verbosity=2)
