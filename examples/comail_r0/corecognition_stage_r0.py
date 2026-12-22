"""CoRecognition+ R0: deterministic, send-disabled recognition review.

This evaluates a *reviewer-labelled* synthetic metadata packet. It cannot
recognize compliments in unreviewed prose, infer consent, read messages, or
provide authority to send. Keep personal message text outside this module.
"""
from __future__ import annotations

from dataclasses import dataclass
import re

_SHA = re.compile(r"[0-9a-f]{64}\Z")
_KEY = re.compile(r"[a-z0-9][a-z0-9._-]{2,95}\Z")
_STAGES = {"INTRODUCTION", "EARLY_EXCHANGE", "ESTABLISHED", "COLLABORATIVE"}
_KINDS = {"BIOGRAPHICAL", "CONTRIBUTION", "MILESTONE"}


@dataclass(frozen=True)
class RecognitionCue:
    claim_key: str
    kind: str
    source_ref: str | None
    specific_relevance: bool
    factual_reviewed: bool
    newly_observed_event_ref: str | None = None
    implies_endorsement: bool = False
    presumes_life_work_completed: bool = False


@dataclass(frozen=True)
class RecognitionReview:
    work_id: str
    content_sha256: str
    reviewed_content_sha256: str | None
    labelled_entire_message: bool
    relationship_stage: str
    stage_source_ref: str | None
    stage_source_revision: str
    current_stage_source_revision: str
    known_prior_claim_keys: tuple[str, ...]
    recognition_cues: tuple[RecognitionCue, ...]
    receiver_prefers_no_praise: bool = False
    prior_claim_inventory_reviewed: bool = False


def _ref(value: str | None) -> bool:
    return isinstance(value, str) and bool(value.strip()) and len(value) <= 256


def _digest(value: str | None) -> bool:
    return isinstance(value, str) and bool(_SHA.fullmatch(value))


def _validate(review: RecognitionReview) -> None:
    if not isinstance(review, RecognitionReview):
        raise TypeError("RecognitionReview required")
    if not _ref(review.work_id) or not _digest(review.content_sha256):
        raise ValueError("HOLD_WORK_OR_CONTENT_ID")
    if review.reviewed_content_sha256 is not None and not _digest(review.reviewed_content_sha256):
        raise ValueError("HOLD_REVIEW_DIGEST_FORMAT")
    if review.relationship_stage not in _STAGES:
        raise ValueError("HOLD_UNKNOWN_RELATION_STAGE")
    if not _ref(review.stage_source_revision) or not _ref(review.current_stage_source_revision):
        raise ValueError("HOLD_RELATION_REVISION_FORMAT")
    for field in ("labelled_entire_message", "receiver_prefers_no_praise", "prior_claim_inventory_reviewed"):
        if type(getattr(review, field)) is not bool:
            raise ValueError("HOLD_BOOLEAN_TYPE")
    if type(review.known_prior_claim_keys) is not tuple or type(review.recognition_cues) is not tuple:
        raise ValueError("HOLD_LIST_TYPE")
    if len(review.known_prior_claim_keys) > 40 or len(review.recognition_cues) > 8:
        raise ValueError("HOLD_SIZE_LIMIT")
    if any(not isinstance(key, str) or not _KEY.fullmatch(key) for key in review.known_prior_claim_keys):
        raise ValueError("HOLD_CLAIM_KEY_FORMAT")
    if len(set(review.known_prior_claim_keys)) != len(review.known_prior_claim_keys):
        raise ValueError("HOLD_REPEATED_HISTORY_KEY")
    for cue in review.recognition_cues:
        if not isinstance(cue, RecognitionCue):
            raise ValueError("HOLD_CUE_TYPE")
        if not isinstance(cue.claim_key, str) or not _KEY.fullmatch(cue.claim_key):
            raise ValueError("HOLD_CLAIM_KEY_FORMAT")
        if cue.kind not in _KINDS:
            raise ValueError("HOLD_CUE_KIND")
        for field in ("specific_relevance", "factual_reviewed", "implies_endorsement", "presumes_life_work_completed"):
            if type(getattr(cue, field)) is not bool:
                raise ValueError("HOLD_BOOLEAN_TYPE")
        for field in ("source_ref", "newly_observed_event_ref"):
            v = getattr(cue, field)
            if v is not None and not _ref(v):
                raise ValueError("HOLD_REFERENCE_FORMAT")


def assess_recognition(review: RecognitionReview) -> dict:
    """Evaluate one review snapshot, not message contents or a provider send.

    The decision intentionally contains no raw message/recipient strings. Caller
    assertions alone cannot establish independently verified underlying facts.
    """
    _validate(review)
    holds: list[str] = []
    def hold(label: str) -> None:
        if label not in holds:
            holds.append(label)
    if not review.labelled_entire_message:
        hold("HOLD_UNREVIEWED_MESSAGE_SPANS")
    if review.reviewed_content_sha256 != review.content_sha256:
        hold("HOLD_STALE_CONTENT_REVIEW")
    if not _ref(review.stage_source_ref):
        hold("HOLD_RELATION_STAGE_SOURCE")
    if review.stage_source_revision != review.current_stage_source_revision:
        hold("HOLD_RELATION_STAGE_DRIFT")
    if not review.prior_claim_inventory_reviewed:
        hold("HOLD_PRIOR_RECOGNITION_HISTORY")
    if len(review.recognition_cues) > 1:
        hold("HOLD_EXCESS_PRAISE")
    seen: set[str] = set()
    for cue in review.recognition_cues:
        if cue.claim_key in seen or cue.claim_key in review.known_prior_claim_keys:
            hold("HOLD_REPEATED_RECOGNITION_CLAIM")
        seen.add(cue.claim_key)
        if not _ref(cue.source_ref) or not cue.factual_reviewed:
            hold("HOLD_UNVERIFIED_RECOGNITION")
        if not cue.specific_relevance:
            hold("HOLD_GENERIC_FLATTERY")
        if cue.implies_endorsement or cue.presumes_life_work_completed:
            hold("HOLD_INFLATED_AFFILIATION_OR_CLAIM")
        if review.receiver_prefers_no_praise:
            hold("HOLD_RECIPIENT_RECOGNITION_PREFERENCE")
        if review.relationship_stage != "INTRODUCTION":
            if cue.kind == "BIOGRAPHICAL":
                hold("HOLD_REPEAT_BIOGRAPHICAL_PRAISE_AFTER_INTRO")
            if not _ref(cue.newly_observed_event_ref):
                hold("HOLD_NO_NEW_CONTRIBUTION_OR_MILESTONE")
    return {
        "schema": "CoRecognition.EditorialStage.R0",
        "state": "EDITORIAL_HELD" if holds else "EDITORIAL_CANDIDATE_ONLY",
        "holds": holds,
        "recognition_count": len(review.recognition_cues),
        "stage": review.relationship_stage,
        "next_safe_action": holds[0] if holds else "CHECK_INCUMBENT_COMAIL_IDENTITY_AND_EFFECT_GATES",
        "source_assertions_independently_verified": False,
        "effect": "NONE",
        "provider_send_authorized": False,
        "provider_message_created": False,
        "recipient_contacted": False,
        "receiver_ack": False,
        "nonclaims": ["CLASSIFIED_METADATA_NE_ACTUAL_MESSAGE_SCAN", "EDITORIAL_PASS_NE_SEND_AUTHORITY",
                      "RECOGNITION_NE_ENDORSEMENT", "CLAIM_KEY_NE_SEMANTIC_DEDUPLICATION",
                      "SOURCE_ASSERTION_NE_INDEPENDENT_SOURCE_READPROOF"],
    }
