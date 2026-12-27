"""CoRecognition R0 fan-in: pure, effectless composition of existing gates.

Mode/personal preference lives in corecognition_r0.policy.
Relationship stage, claim keys, and draft digest live in comail_r0.corecognition_stage_r0.
Identity, consent, thread and actual sending remain with the separately authorized
CoMail/CoLUE gate. There is no mailbox or runtime here.
"""
from __future__ import annotations

from examples.corecognition_r0.policy import Context, decide
from examples.comail_r0.corecognition_stage_r0 import RecognitionReview, assess_recognition


def compose(mode_context: Context, editorial_review: RecognitionReview) -> dict:
    """Conservatively reconcile two source-only assertions.

    A reviewer-labelled claimed source is never independently verified merely
    because both pure functions return favorable results. Any explicit praise
    remains HOLD until an external, evidence-qualified human/receiver review.
    """
    if not isinstance(mode_context, Context):
        raise TypeError("CoRecognition Context required")
    mode = decide(mode_context)
    editorial = assess_recognition(editorial_review)

    holds = list(editorial["holds"])

    def hold(reason: str) -> None:
        if reason not in holds:
            holds.append(reason)

    consistent = (
        (mode_context.stage == "first" and editorial_review.relationship_stage == "INTRODUCTION")
        or (
            mode_context.stage == "ongoing"
            and editorial_review.relationship_stage in
                {"EARLY_EXCHANGE", "ESTABLISHED", "COLLABORATIVE"}
        )
    )
    if not consistent:
        hold("HOLD_STAGE_ALIGNMENT")

    cue_count = len(editorial_review.recognition_cues)
    if cue_count:
        if mode.mode in {"NONE", "FACTUAL_CREDIT_ONLY"}:
            hold("HOLD_RECOGNITION_MODE_SUPPRESSED")
        # All source labels and event IDs are asserted by the caller. This
        # adapter cannot validate the underlying messages or their meaning.
        hold("HOLD_INDEPENDENT_SOURCE_AND_SEMANTIC_REVIEW")

    state = "EDITORIAL_HELD" if holds else "NO_PRAISE_EDITORIAL_CANDIDATE_NOT_SENT"
    return {
        "schema": "CoRecognition.NoSendFanIn.R0",
        "state": state,
        "recognition_mode": mode.mode,
        "stage": editorial_review.relationship_stage,
        "cue_count": cue_count,
        "holds": holds,
        "next_safe_action": holds[0] if holds else "CHECK_INCUMBENT_COMAIL_IDENTITY_THREAD_CONSENT_AND_EXACT_DIGEST",
        "source_assertions_independently_verified": False,
        "semantic_duplicate_review_independently_verified": False,
        "effect": "NONE",
        "provider_send_authorized": False,
        "recipient_contacted": False,
        "receiver_ack": False,
        "nonclaims": [
            "MODE_NE_PERMISSION_TO_PRAISE",
            "SOURCE_LABEL_NE_INDEPENDENT_PROVENANCE",
            "FANIN_NE_COMAIL_PREFLIGHT",
            "EDITORIAL_PASS_NE_SEND_AUTHORITY",
            "TESTS_NE_RUNTIME_OR_RECEIVER_ACK",
        ],
    }
