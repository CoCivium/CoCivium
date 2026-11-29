"""CoRecognition+ R0: relationship-relative, no-send CoMail review donor.

Accepts only synthetic caller assertions. It cannot infer actual recipient
preferences, identity, message contents or contact permission. An external
authenticated and consent-aware sender gate is still mandatory.
"""
from __future__ import annotations
import re

SCHEMA = "CoCivium.CoRecognition.StageReview.R0"
STAGES = {"UNKNOWN", "FIRST_INTRODUCTION", "EARLY_DIALOGUE",
          "WORKING_RELATIONSHIP", "ESTABLISHED"}
KINDS = {"NONE", "INTRO_CONTRIBUTION", "CONTEXTUAL_REFERENCE",
         "NEW_ACHIEVEMENT", "GENERIC_PRAISE"}
FIELDS = {
    "schema", "message_sha256", "reviewed_message_sha256",
    "relationship_stage", "stage_evidence_ref",
    "recipient_identity_verified", "contact_allowed", "recipient_disengaged",
    "intro_already_completed", "cross_channel_reset",
    "recognition_kind", "recognition_source_ref", "source_verified",
    "context_relevant", "repeated_prior_claim", "new_achievement_verified",
    "noncoercive_reviewed",
}
HEX = re.compile(r"[0-9a-f]{64}\Z")
BOOL_FIELDS = {
    "recipient_identity_verified", "contact_allowed", "recipient_disengaged",
    "intro_already_completed", "cross_channel_reset", "source_verified",
    "context_relevant", "repeated_prior_claim", "new_achievement_verified",
    "noncoercive_reviewed",
}


def evaluate(expected_message_sha256: str, review: dict) -> dict:
    """Checks declared recognition context, NEVER approves or sends a message."""
    if not isinstance(expected_message_sha256, str) or not HEX.fullmatch(expected_message_sha256):
        raise ValueError("INVALID_EXPECTED_MESSAGE_HASH")
    if not isinstance(review, dict) or set(review) != FIELDS or review.get("schema") != SCHEMA:
        raise ValueError("RECOGNITION_SCHEMA_MISMATCH")
    if any(type(review[k]) is not bool for k in BOOL_FIELDS):
        raise ValueError("INVALID_BOOLEAN_REVIEW_ASSERTION")
    if review["relationship_stage"] not in STAGES or review["recognition_kind"] not in KINDS:
        raise ValueError("UNKNOWN_STAGE_OR_KIND")
    for key in ("message_sha256", "reviewed_message_sha256"):
        if not isinstance(review[key], str) or not HEX.fullmatch(review[key]):
            raise ValueError("INVALID_" + key.upper())
    for key in ("stage_evidence_ref", "recognition_source_ref"):
        if review[key] is not None and (not isinstance(review[key], str) or not review[key].strip()):
            raise ValueError("INVALID_" + key.upper())

    why = []
    kind = review["recognition_kind"]
    stage = review["relationship_stage"]
    if review["message_sha256"] != expected_message_sha256 or review["reviewed_message_sha256"] != expected_message_sha256:
        why.append("HOLD_RECOGNITION_REVIEW_BODY_CHANGED")
    if not review["recipient_identity_verified"]:
        why.append("HOLD_UNVERIFIED_RECIPIENT_IDENTITY")
    if not review["contact_allowed"]:
        why.append("HOLD_CONTACT_NOT_ALLOWED")
    if review["recipient_disengaged"]:
        why.append("HOLD_RECIPIENT_DISENGAGED")
    if review["cross_channel_reset"]:
        why.append("HOLD_CROSS_CHANNEL_STAGE_RESET")
    if kind != "NONE":
        if not review["stage_evidence_ref"] or stage == "UNKNOWN":
            why.append("HOLD_RELATIONSHIP_STAGE_UNVERIFIED")
        if not review["recognition_source_ref"] or not review["source_verified"]:
            why.append("HOLD_RECOGNITION_SOURCE_UNVERIFIED")
        if not review["context_relevant"]:
            why.append("HOLD_RECOGNITION_NOT_RELEVANT")
        if review["repeated_prior_claim"]:
            why.append("HOLD_REPEAT_RECOGNITION")
        if not review["noncoercive_reviewed"]:
            why.append("HOLD_PERSUASIVE_PRESSURE")
        if kind == "GENERIC_PRAISE":
            why.append("HOLD_GENERIC_FLATTERY")
        if kind == "INTRO_CONTRIBUTION":
            if stage != "FIRST_INTRODUCTION" or review["intro_already_completed"]:
                why.append("HOLD_INTRODUCTION_ALREADY_ESTABLISHED")
        if kind == "CONTEXTUAL_REFERENCE" and stage not in (
                "EARLY_DIALOGUE", "WORKING_RELATIONSHIP", "ESTABLISHED"):
            why.append("HOLD_CONTEXTUAL_REFERENCE_STAGE")
        if kind == "NEW_ACHIEVEMENT" and not review["new_achievement_verified"]:
            why.append("HOLD_NEW_ACHIEVEMENT_UNVERIFIED")
    else:
        if review["recognition_source_ref"] is not None:
            why.append("HOLD_SILENT_RECOGNITION_EVIDENCE_CONFLICT")

    return {
        "schema": "CoCivium.CoRecognition.Disposition.R0",
        "status": "HOLD_RECOGNITION_REVIEW" if why else "RECOGNITION_CONTEXT_REVIEWED_ONLY",
        "holds": why,
        "effect": "NONE",
        "send_authority": "NOT_GRANTED",
        "receiver_ack": "UNPROVEN",
        "evidence_class": "CALLER_ASSERTIONS_NOT_INDEPENDENTLY_AUTHENTICATED",
        "next": "REQUALIFY" if why else "CONTINUE_SEPARATE_OUTREACH_GATE",
        "nonclaims": [
            "CONTENT_HASH_NE_CONTENT_ANALYSIS",
            "DECLARED_STAGE_NE_INDEPENDENT_RELATIONSHIP_PROOF",
            "REVIEWED_NE_AUTHORIZED_TO_SEND",
            "CONTACT_NOT_ALLOWED_OVERRIDES_RECOGNITION",
            "CHANNEL_CHANGE_NE_NEW_INTRODUCTION",
        ],
    }
