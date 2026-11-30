"""Adversarial local CoLUE staging tests. No Gmail calls or send effects."""
from __future__ import annotations

import copy
import importlib.util
from pathlib import Path
import unittest

SOURCE = Path(__file__).resolve().parents[1] / 'colue_stage_r1.py'
spec = importlib.util.spec_from_file_location('colue', SOURCE)
colue = importlib.util.module_from_spec(spec)
spec.loader.exec_module(colue)


def packet():
    a = colue.content_sha256('synthetic v0')
    return dict(work_id='fixture-work-1', sender_mailbox_id='mailbox-a',
                connected_mailbox_id='mailbox-a', recipient_ref='fictional-recipient',
                thread_ref='thread-fixture-1', purpose_id='fictional-intent',
                versions=[dict(revision=0, content_sha256=a, predecessor_sha256=None)],
                approval_sha256=a, route_verified=True, thread_verified=True,
                claims_verified=True, consent_current=True, opt_out=False,
                approver_authorized=True, inbound_reply_readproof=False,
                outcome_verified=False, collision_inventory_verified=True, sent_receipt=None)


class Tests(unittest.TestCase):
    def test_preflight_never_issues_send(self):
        d = colue.assess(packet())
        self.assertEqual(d['state'], 'PREFLIGHT_PASS_NO_SEND')
        self.assertFalse(d['authorized_send'])
        self.assertEqual(d['effect'], 'NONE')

    def test_wrong_mailbox_fails_closed(self):
        p = packet(); p['connected_mailbox_id'] = 'other-mailbox'
        self.assertEqual(colue.assess(p)['state'], 'HOLD_WRONG_MAILBOX')

    def test_reply_requires_native_latest_thread(self):
        p = packet(); p['thread_verified'] = False
        self.assertEqual(colue.assess(p)['state'], 'HOLD_LATEST_THREAD')

    def test_new_thread_does_not_require_prior_thread_read(self):
        p = packet(); p['thread_ref'] = None; p['thread_verified'] = False
        self.assertEqual(colue.assess(p)['state'], 'PREFLIGHT_PASS_NO_SEND')

    def test_recipient_identity_must_be_verified(self):
        p = packet(); p['route_verified'] = False
        self.assertEqual(colue.assess(p)['state'], 'HOLD_RECIPIENT_ROUTE')

    def test_permission_and_opt_out_override_approval(self):
        p = packet(); p['consent_current'] = False
        self.assertEqual(colue.assess(p)['state'], 'HOLD_RELATION_PERMISSION')
        p['opt_out'] = True
        self.assertEqual(colue.assess(p)['state'], 'CLOSED_OPT_OUT')

    def test_claims_unchecked_holds(self):
        p = packet(); p['claims_verified'] = False
        self.assertEqual(colue.assess(p)['state'], 'HOLD_EVIDENCE')

    def test_unreviewed_draft_holds(self):
        p = packet(); p['approval_sha256'] = None
        self.assertEqual(colue.assess(p)['state'], 'REVIEW_REQUIRED_OR_STALE')

    def test_new_revision_invalidates_previous_approval(self):
        p = packet(); before=p['versions'][-1]['content_sha256']
        p['versions'].append(dict(revision=1, content_sha256=colue.content_sha256('synthetic v1'),
                                  predecessor_sha256=before))
        self.assertEqual(colue.assess(p)['state'], 'REVIEW_REQUIRED_OR_STALE')

    def test_broken_version_lineage_rejected(self):
        p = packet(); p['versions'].append(dict(revision=1, content_sha256=colue.content_sha256('v1'),
                                                 predecessor_sha256='0'*64))
        with self.assertRaisesRegex(ValueError, 'HOLD_BROKEN_PREDECESSOR'):
            colue.assess(p)

    def test_review_authority_is_distinct(self):
        p = packet(); p['approver_authorized'] = False
        self.assertEqual(colue.assess(p)['state'], 'HOLD_APPROVER_AUTHORITY')

    def test_collision_detected_even_if_copy_looks_new(self):
        p = packet(); peer = copy.deepcopy(p)
        peer['work_id'] = 'fixture-other-version'; peer['approval_sha256']=None
        self.assertEqual(colue.assess(p, (peer,))['state'], 'HOLD_COLLISION')

    def test_different_account_same_recipient_not_same_collision(self):
        p = packet(); peer = copy.deepcopy(p)
        peer['work_id'] = 'fixture-other'; peer['sender_mailbox_id'] = 'another-identity'
        self.assertEqual(colue.assess(p, (peer,))['state'], 'PREFLIGHT_PASS_NO_SEND')

    def test_provider_sent_not_receiver_read(self):
        p = packet(); p['sent_receipt'] = dict(provider_message_ref='provider-001',
             sender_mailbox_id=p['sender_mailbox_id'], thread_ref=p['thread_ref'],
             content_sha256=p['versions'][-1]['content_sha256'])
        d=colue.assess(p)
        self.assertEqual(d['state'], 'SENT_RECEIPT_ASSERTED_UNVERIFIED')
        self.assertFalse(d['receiver_ack'])

    def test_reply_does_not_imply_adoption(self):
        p = packet(); p['sent_receipt'] = dict(provider_message_ref='provider-001',
             sender_mailbox_id=p['sender_mailbox_id'], thread_ref=p['thread_ref'],
             content_sha256=p['versions'][-1]['content_sha256'])
        p['inbound_reply_readproof']=True
        self.assertEqual(colue.assess(p)['state'], 'REPLY_READPROOF_ASSERTED_NOT_INDEPENDENT')

    def test_forged_sent_receipt_rejected(self):
        p = packet(); p['sent_receipt'] = dict(provider_message_ref='provider-001',
             sender_mailbox_id='different-mailbox', thread_ref=p['thread_ref'],
             content_sha256=p['versions'][-1]['content_sha256'])
        self.assertEqual(colue.assess(p)['state'], 'HOLD_RECEIPT_MISMATCH')

    def test_string_true_is_not_approved_boolean(self):
        p = packet(); p['approver_authorized'] = 'true'
        with self.assertRaisesRegex(ValueError, 'HOLD_BOOLEAN_FLAG'):
            colue.assess(p)

    def test_unobserved_collision_inventory_blocks_send_readiness(self):
        p = packet(); p['collision_inventory_verified'] = False
        self.assertEqual(colue.assess(p)['state'], 'HOLD_COLLISION_INVENTORY')

    def test_work_output_contains_no_recipient_or_body(self):
        d = colue.assess(packet())
        raw = str(d)
        self.assertNotIn('fictional-recipient', raw)
        self.assertNotIn('synthetic v0', raw)
        self.assertNotIn('mailbox-a', raw)
        self.assertNotIn('fixture-work-1', raw)

    def test_unknown_outcome_not_promoted_to_true_adoption(self):
        p=packet(); p['sent_receipt'] = dict(provider_message_ref='provider-001',
              sender_mailbox_id=p['sender_mailbox_id'], thread_ref=p['thread_ref'],
              content_sha256=p['versions'][-1]['content_sha256'])
        p['outcome_verified']=True
        self.assertEqual(colue.assess(p)['state'], 'OUTCOME_ASSERTED_REQUIRES_INDEPENDENT_PROOF')

    def test_historical_sent_revision_survives_unsent_successor(self):
        p = packet()
        sent_hash = p['versions'][-1]['content_sha256']
        p['sent_receipt'] = dict(provider_message_ref='provider-fixture',
             sender_mailbox_id=p['sender_mailbox_id'], thread_ref=p['thread_ref'],
             content_sha256=sent_hash)
        p['versions'].append(dict(revision=1,
             content_sha256=colue.content_sha256('synthetic successor v1'),
             predecessor_sha256=sent_hash))
        result = colue.assess(p)
        self.assertEqual(result['state'], 'SENT_HISTORY_WITH_UNSENT_SUCCESSOR')
        self.assertEqual(result['next_event'], 'REVIEW_NEW_REVISION')
        self.assertFalse(result['authorized_send'])

    def test_unchanged_content_does_not_create_fake_evolution(self):
        p=packet()
        digest=p['versions'][0]['content_sha256']
        p['versions'].append(dict(revision=1, content_sha256=digest,
                                  predecessor_sha256=digest))
        with self.assertRaisesRegex(ValueError, 'HOLD_NONMATERIAL_REVISION'):
            colue.assess(p)

    def test_wrong_account_blocks_even_claimed_provider_receipt(self):
        p=packet()
        p['connected_mailbox_id']='other-account'
        p['sent_receipt']=dict(provider_message_ref='provider-fixture',
            sender_mailbox_id=p['sender_mailbox_id'], thread_ref=p['thread_ref'],
            content_sha256=p['versions'][-1]['content_sha256'])
        self.assertEqual(colue.assess(p)['state'], 'HOLD_WRONG_MAILBOX')

    def test_receipt_not_in_version_history_is_held(self):
        p=packet()
        p['sent_receipt']=dict(provider_message_ref='provider-fixture',
            sender_mailbox_id=p['sender_mailbox_id'], thread_ref=p['thread_ref'],
            content_sha256=colue.content_sha256('forged history'))
        self.assertEqual(colue.assess(p)['state'], 'HOLD_RECEIPT_MISMATCH')

    def test_peer_missing_required_identity_is_fail_closed(self):
        p=packet()
        with self.assertRaisesRegex(ValueError, 'HOLD_PEER_SCHEMA'):
            colue.assess(p, ({'work_id':'other'},))

    def test_peer_with_unusable_identity_is_fail_closed(self):
        p=packet()
        peer=dict(p);peer['work_id']='different';peer['recipient_ref']=None
        with self.assertRaisesRegex(ValueError, 'HOLD_PEER_SCHEMA'):
            colue.assess(p, (peer,))

    def test_idempotent_without_time_or_randomness(self):
        self.assertEqual(colue.assess(packet()), colue.assess(packet()))

class RecognitionTests(unittest.TestCase):
    """Synthetic metadata only: recognition never grants send authority."""

    def base(self):
        return dict(
            relationship_stage="INTRODUCTION", history_verified=True,
            recognition_kind="SPECIFIC_INTRO", basis_ref="synthetic-reason-01",
            previous_recognition_refs=[], recipient_declines_recognition=False,
            new_milestone_verified=False, personal_claims_reviewed=True,
        )

    def test_neutral_existing_packet_stays_compatible(self):
        self.assertEqual(colue.assess(packet())["state"], "PREFLIGHT_PASS_NO_SEND")

    def test_new_intro_specific_source_checked_recognition_is_candidate_only(self):
        p = packet()
        p["recognition"] = self.base()
        r = colue.assess(p)
        self.assertEqual(r["state"], "PREFLIGHT_PASS_NO_SEND")
        self.assertFalse(r["authorized_send"])
        self.assertFalse(r["receiver_ack"])

    def test_established_relation_rejects_intro_replay(self):
        p = packet(); meta = self.base()
        meta["relationship_stage"] = "ONGOING"
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"], "HOLD_INTRO_RECOGNITION_REPLAY")

    def test_previous_recognition_blocks_reusing_same_basis(self):
        p = packet(); meta = self.base()
        meta["previous_recognition_refs"] = ["synthetic-reason-01"]
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"], "HOLD_REPEATED_RECOGNITION")

    def test_prior_acknowledgment_blocks_second_intro(self):
        p = packet(); meta = self.base()
        meta["previous_recognition_refs"] = ["previous-intro-source"]
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"], "HOLD_INTRO_RECOGNITION_REPLAY")

    def test_contextual_recognition_needs_existing_relation(self):
        p = packet(); meta = self.base()
        meta["recognition_kind"] = "CONTEXTUAL"
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"], "HOLD_RECOGNITION_CONTEXT_MISMATCH")
        meta["relationship_stage"] = "ONGOING"
        self.assertEqual(colue.assess(p)["state"], "HOLD_UNCLASSIFIED_ONGOING_RECOGNITION")
        meta.update(recognition_focus="CONTRIBUTION", new_event_ref="fresh-contribution-02",
                    new_event_verified=True)
        self.assertEqual(colue.assess(p)["state"], "PREFLIGHT_PASS_NO_SEND")

    def test_new_milestone_requires_distinct_verification(self):
        p = packet(); meta = self.base()
        meta["relationship_stage"] = "ONGOING"
        meta["recognition_kind"] = "NEW_MILESTONE"
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"], "HOLD_UNVERIFIED_MILESTONE")
        meta["new_milestone_verified"] = True
        self.assertEqual(colue.assess(p)["state"], "HOLD_NO_NEW_VERIFIED_RECOGNITION_EVENT")
        meta.update(recognition_focus="MILESTONE", new_event_ref="fresh-milestone-03",
                    new_event_verified=True)
        self.assertEqual(colue.assess(p)["state"], "PREFLIGHT_PASS_NO_SEND")

    def test_declined_recognition_blocks_even_with_new_milestone(self):
        p = packet(); meta = self.base()
        meta["recognition_kind"] = "NEW_MILESTONE"
        meta["new_milestone_verified"] = True
        meta["recipient_declines_recognition"] = True
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"], "HOLD_RECOGNITION_PREFERENCE")

    def test_unsupported_personal_claim_and_no_history_are_held(self):
        p = packet(); meta = self.base()
        meta["personal_claims_reviewed"] = False
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"], "HOLD_UNVERIFIED_PERSONAL_PRAISE")
        meta["personal_claims_reviewed"] = True
        meta["history_verified"] = False
        self.assertEqual(colue.assess(p)["state"], "HOLD_RECOGNITION_HISTORY")

    def test_unknown_stage_does_not_infer_new_introduction(self):
        p = packet(); meta = self.base()
        meta["relationship_stage"] = "UNKNOWN"
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"], "HOLD_RECOGNITION_STAGE_UNBOUND")

    def test_neutral_message_needs_no_extra_praise_evidence(self):
        p = packet(); meta = self.base()
        meta.update(recognition_kind="NONE", history_verified=False,
                    basis_ref=None, recipient_declines_recognition=True,
                    personal_claims_reviewed=False)
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"], "PREFLIGHT_PASS_NO_SEND")

    def test_missing_basis_and_malformed_history_fail_closed(self):
        p = packet(); meta = self.base()
        meta["basis_ref"] = None
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"], "HOLD_RECOGNITION_BASIS")
        meta["basis_ref"] = "synthetic-reason-01"
        meta["previous_recognition_refs"] = ["duplicate", "duplicate"]
        with self.assertRaisesRegex(ValueError, "HOLD_RECOGNITION_HISTORY_SCHEMA"):
            colue.assess(p)

    def test_input_flag_type_and_malformed_schema_fail_closed(self):
        p = packet(); meta = self.base()
        meta["history_verified"] = "true"
        p["recognition"] = meta
        with self.assertRaisesRegex(ValueError, "HOLD_RECOGNITION_FLAG"):
            colue.assess(p)
        p["recognition"] = {"relationship_stage": "INTRODUCTION"}
        with self.assertRaisesRegex(ValueError, "HOLD_RECOGNITION_SCHEMA"):
            colue.assess(p)

    def test_private_basis_and_history_stay_out_of_result(self):
        p = packet(); meta = self.base()
        meta["basis_ref"] = "private-source-pointer"
        meta["previous_recognition_refs"] = ["historical-private-source"]
        meta["relationship_stage"] = "ONGOING"
        meta["recognition_kind"] = "CONTEXTUAL"
        meta.update(recognition_focus="CONTRIBUTION",
                    new_event_ref="private-new-event-not-to-be-projected",
                    new_event_verified=True)
        p["recognition"] = meta
        r = colue.assess(p)
        self.assertEqual(r["state"], "PREFLIGHT_PASS_NO_SEND")
        self.assertNotIn("private-source-pointer", str(r))
        self.assertNotIn("historical-private-source", str(r))
        self.assertNotIn("private-new-event-not-to-be-projected", str(r))
        self.assertNotIn("fictional-recipient", str(r))

    def test_stop_and_identity_holds_precede_recognition(self):
        p = packet(); meta = self.base()
        meta["relationship_stage"] = "ONGOING"
        p["recognition"] = meta
        p["opt_out"] = True
        self.assertEqual(colue.assess(p)["state"], "CLOSED_OPT_OUT")
        p["opt_out"] = False
        p["connected_mailbox_id"] = "wrong-mailbox"
        self.assertEqual(colue.assess(p)["state"], "HOLD_WRONG_MAILBOX")

    def test_ongoing_unsourced_contextual_praise_holds(self):
        p = packet(); meta = self.base()
        meta.update(relationship_stage="ONGOING", recognition_kind="CONTEXTUAL",
                    recognition_focus="CONTRIBUTION")
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"],
                         "HOLD_NO_NEW_VERIFIED_RECOGNITION_EVENT")

    def test_unreviewed_event_claim_is_not_a_new_reason(self):
        p = packet(); meta = self.base()
        meta.update(relationship_stage="ONGOING", recognition_kind="CONTEXTUAL",
                    recognition_focus="CONTRIBUTION", new_event_ref="claimed-new-1",
                    new_event_verified=False)
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"],
                         "HOLD_NO_NEW_VERIFIED_RECOGNITION_EVENT")

    def test_old_biography_rephrased_with_new_basis_still_holds(self):
        p = packet(); meta = self.base()
        meta.update(relationship_stage="ONGOING", recognition_kind="CONTEXTUAL",
                    recognition_focus="BIOGRAPHICAL", basis_ref="old-work-new-words",
                    previous_recognition_refs=["old-work-intro"],
                    new_event_ref="new-looking-label", new_event_verified=True)
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"],
                         "HOLD_REPEAT_BIOGRAPHICAL_PRAISE_AFTER_INTRO")

    def test_same_event_cannot_be_reintroduced_under_new_basis_key(self):
        p = packet(); meta = self.base()
        meta.update(relationship_stage="ONGOING", recognition_kind="CONTEXTUAL",
                    recognition_focus="CONTRIBUTION", basis_ref="new-prose",
                    previous_recognition_refs=["same-event-17"],
                    new_event_ref="same-event-17", new_event_verified=True)
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"], "HOLD_REPEATED_RECOGNITION")

    def test_milestone_event_must_be_new_not_only_claimed_verified(self):
        p = packet(); meta = self.base()
        meta.update(relationship_stage="ONGOING", recognition_kind="NEW_MILESTONE",
                    new_milestone_verified=True, recognition_focus="MILESTONE",
                    new_event_ref="milestone-already-said",
                    previous_recognition_refs=["milestone-already-said"],
                    new_event_verified=True)
        p["recognition"] = meta
        self.assertEqual(colue.assess(p)["state"], "HOLD_REPEATED_RECOGNITION")

    def test_new_event_flag_string_fails_closed(self):
        p = packet(); meta = self.base()
        meta["new_event_verified"] = "true"
        p["recognition"] = meta
        with self.assertRaisesRegex(ValueError, "HOLD_RECOGNITION_FLAG"):
            colue.assess(p)

    def test_unknown_recognition_focus_fails_closed(self):
        p = packet(); meta = self.base()
        meta["recognition_focus"] = "CHARM"
        p["recognition"] = meta
        with self.assertRaisesRegex(ValueError, "HOLD_RECOGNITION_FOCUS"):
            colue.assess(p)

    def test_neutral_packet_has_no_new_fields_or_send_side_effect(self):
        p = packet()
        p["recognition"] = dict(self.base(),
                                recognition_kind="NONE", new_event_verified=False,
                                recognition_focus=None, new_event_ref=None)
        result = colue.assess(p)
        self.assertEqual(result["state"], "PREFLIGHT_PASS_NO_SEND")
        self.assertEqual(result["effect"], "NONE")
        self.assertFalse(result["authorized_send"])

    def test_two_message_intro_then_reply_is_useful_without_praise(self):
        # One fictional source/relationship, two immutable draft revisions,
        # an actual-looking reply scenario without claiming a real send/ACK.
        p = packet(); p["recognition"] = self.base()
        intro = colue.assess(p)
        self.assertEqual(intro["state"], "PREFLIGHT_PASS_NO_SEND")
        self.assertFalse(intro["authorized_send"])
        original = p["versions"][0]["content_sha256"]
        revised = colue.content_sha256("synthetic substantive reply v1")
        p["versions"].append(dict(revision=1, content_sha256=revised,
                                  predecessor_sha256=original))
        p["approval_sha256"] = revised
        meta = self.base()
        meta.update(relationship_stage="ONGOING", recognition_kind="NONE",
                    basis_ref=None, previous_recognition_refs=["synthetic-reason-01"],
                    personal_claims_reviewed=False)
        p["recognition"] = meta
        reply = colue.assess(p)
        self.assertEqual(reply["state"], "PREFLIGHT_PASS_NO_SEND")
        self.assertFalse(reply["authorized_send"])
        self.assertEqual(reply["effect"], "NONE")
        # A recycled first-introduction compliment reworded as contextual
        # recognition must fail even though reply content was newly reviewed.
        meta.update(recognition_kind="CONTEXTUAL",
                    basis_ref="synthetic-old-biography-in-new-words",
                    recognition_focus="BIOGRAPHICAL",
                    new_event_ref="new-looking-label",
                    new_event_verified=True)
        # Unreviewed personal claims must hold before assessing content stage.
        self.assertEqual(colue.assess(p)["state"],
                         "HOLD_UNVERIFIED_PERSONAL_PRAISE")
        meta["personal_claims_reviewed"] = True
        rejected = colue.assess(p)
        self.assertEqual(rejected["state"],
                         "HOLD_REPEAT_BIOGRAPHICAL_PRAISE_AFTER_INTRO")
        self.assertFalse(rejected["authorized_send"])


if __name__ == '__main__':
    unittest.main(verbosity=2)
