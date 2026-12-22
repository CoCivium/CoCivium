#!/usr/bin/env python3
"""CoEyes+ R1 private video custody -> optional commons derivative policy.

Pure, deterministic synthetic metadata preflight. DOES NOT open sensors, access
files, encode media, de-identify anyone, publish, train a model or verify consent.
A passing metadata review is only a candidate for independent, person-specific
privacy/source/recipient approval. It never authorizes a public release.
"""
from __future__ import annotations

import re

SCHEMA = "CoEyes.MediaCustodyCommons.R1.SYNTHETIC"
SHA = re.compile(r"^[a-f0-9]{64}$")
TOKEN = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")
CUSTODY_KEYS = frozenset({
    "storage", "encrypted_at_rest", "raw_ttl_seconds", "auto_expiry",
    "remote_sync", "keyboard_mouse_untouched", "raw_data_exported",
    "raw_training_default_off", "pin_lease_seconds", "pin_explicitly_approved",
})
EXPORT_KEYS = frozenset({
    "kind", "purpose", "separate_opt_in", "third_party_rights_reviewed",
    "original_source_digest", "derivative_digest", "lineage_reviewed",
    "publication_preview_reviewed", "independent_privacy_reviewed",
    "publication_signoff_declared", "destination_verified",
    "raw_video_included", "includes_faces", "includes_voices",
    "includes_identifiable_background", "includes_screen_content",
    "includes_precise_timestamp_or_geolocation", "includes_unique_gait",
    "cell_min_count", "cell_suppression_reviewed", "inferred_private_states",
    "model_training_requested", "separate_training_opt_in",
})
PUBLIC_KINDS = {"AGGREGATED_STATISTICS_CANDIDATE", "REDACTED_MEDIA_CANDIDATE"}
RELEASE_PURPOSES = {"GENERAL_STATISTICS", "OPTICAL_HYPOTHESIS_TEST", "PUBLIC_ILLUSTRATION"}


def require_exact_fields(value: object, fields: frozenset, reason: str) -> dict:
    if not isinstance(value, dict) or frozenset(value) != fields:
        raise ValueError(reason)
    return value


def sha(value: object) -> bool:
    return isinstance(value, str) and bool(SHA.fullmatch(value))


def policy(packet: dict) -> dict:
    if not isinstance(packet, dict) or set(packet) != {"schema", "source_ref", "custody", "export"}:
        raise ValueError("EXACT_METADATA_ONLY_PACKET_REQUIRED")
    if packet["schema"] != SCHEMA:
        raise ValueError("INVALID_SCHEMA")
    if not isinstance(packet["source_ref"], str) or not TOKEN.fullmatch(packet["source_ref"]):
        raise ValueError("SYNTHETIC_SOURCE_TOKEN_REQUIRED")
    custody = require_exact_fields(packet["custody"], CUSTODY_KEYS, "EXACT_CUSTODY_POLICY_REQUIRED")
    if custody["storage"] != "ENCRYPTED_LOCAL_ONLY" or custody["encrypted_at_rest"] is not True:
        raise ValueError("PRIVATE_RAW_MUST_STAY_ENCRYPTED_LOCAL")
    if custody["raw_ttl_seconds"] != 600 or custody["auto_expiry"] is not True:
        raise ValueError("TEN_MINUTE_RAW_EXPIRY_REQUIRED")
    if custody["remote_sync"] is not False or custody["raw_data_exported"] is not False:
        raise ValueError("PRIVATE_RAW_NEVER_UPLOAD_OR_SYNC")
    if custody["keyboard_mouse_untouched"] is not True:
        raise ValueError("INPUT_CONTROL_MUST_REMAIN_USABLE")
    if custody["raw_training_default_off"] is not True:
        raise ValueError("NO_IMPLICIT_MODEL_TRAINING")
    pin = custody["pin_lease_seconds"]
    if isinstance(pin, bool) or not isinstance(pin, int) or pin < 0 or pin > 86400:
        raise ValueError("BOUNDED_INCIDENT_PIN_REQUIRED")
    if pin and custody["pin_explicitly_approved"] is not True:
        raise ValueError("PIN_REQUIRES_SEPARATE_CONSENT")
    release = packet["export"]
    if release is None:
        return _result("PRIVATE_LOCAL_POLICY_CANDIDATE", [], None)
    release = require_exact_fields(release, EXPORT_KEYS, "EXACT_EXPORT_POLICY_REQUIRED")
    if release["kind"] not in PUBLIC_KINDS or release["purpose"] not in RELEASE_PURPOSES:
        raise ValueError("UNKNOWN_EXPORT_SCOPE")
    for name in ("original_source_digest", "derivative_digest"):
        if not sha(release[name]):
            raise ValueError("UNQUALIFIED_LINEAGE_HASH")
    holds: list[str] = []
    def hold(code: str) -> None:
        if code not in holds:
            holds.append(code)
    if release["separate_opt_in"] is not True:
        hold("HOLD_NO_PER_EXPORT_PARTICIPANT_OPT_IN")
    if release["third_party_rights_reviewed"] is not True:
        hold("HOLD_BYSTANDER_AND_THIRD_PARTY_RIGHTS")
    if release["lineage_reviewed"] is not True:
        hold("HOLD_SOURCE_DERIVATIVE_PROVENANCE")
    if release["independent_privacy_reviewed"] is not True:
        hold("HOLD_INDEPENDENT_REIDENTIFICATION_REVIEW")
    if release["publication_preview_reviewed"] is not True:
        hold("HOLD_PARTICIPANT_PUBLIC_PREVIEW")
    if release["publication_signoff_declared"] is not True or release["destination_verified"] is not True:
        hold("HOLD_FINAL_EXPLICIT_PUBLICATION_AUTHORITY")
    if release["raw_video_included"] is not False:
        hold("HOLD_RAW_FOOTAGE_NOT_COMMONS")
    if release["model_training_requested"] is True and release["separate_training_opt_in"] is not True:
        hold("HOLD_TRAINING_IS_SEPARATE_PERMISSION")
    if release["inferred_private_states"] is not False:
        hold("HOLD_UNSUPPORTED_PSYCHOLOGICAL_OR_PRIVATE_STATE_INFERENCE")
    if release["kind"] == "AGGREGATED_STATISTICS_CANDIDATE":
        # An illustrative small-cell floor is a screening gate, never a
        # k-anonymity guarantee. Independent disclosure-risk review is vital.
        cell = release["cell_min_count"]
        if isinstance(cell, bool) or not isinstance(cell, int) or cell < 20:
            hold("HOLD_SMALL_OR_UNQUALIFIED_AGGREGATE_CELL")
        if release["cell_suppression_reviewed"] is not True:
            hold("HOLD_AGGREGATE_CELL_SUPPRESSION_REVIEW")
        if any(release[name] is not False for name in (
            "includes_faces", "includes_voices", "includes_identifiable_background",
            "includes_screen_content", "includes_precise_timestamp_or_geolocation",
            "includes_unique_gait"
        )):
            hold("HOLD_PERSON_IDENTIFIERS_IN_STATISTICAL_EXPORT")
    else:
        # Edited video retains reidentification risk even after apparent blur.
        if any(release[name] is not False for name in (
            "includes_faces", "includes_voices", "includes_identifiable_background",
            "includes_screen_content", "includes_precise_timestamp_or_geolocation",
            "includes_unique_gait"
        )):
            hold("HOLD_MEDIA_REIDENTIFICATION_EXPOSURE")
        if release["cell_min_count"] is not None or release["cell_suppression_reviewed"] is not False:
            hold("HOLD_STATISTICS_ONLY_FIELDS_IN_MEDIA_EXPORT")
    state = "EXPORT_HELD" if holds else "INDEPENDENT_RECEIVER_REVIEW_CANDIDATE_NO_PUBLICATION"
    return _result(state, holds, release["kind"])


def _result(state: str, holds: list[str], kind: str | None) -> dict:
    return {
        "schema": "CoEyes.MediaCustodyCommonsDecision.R1",
        "state": state,
        "requested_kind": kind,
        "holds": list(holds),
        "local_original": "PRESERVE_PRIVATE_WITH_600S_EXPIRY_POLICY",
        "private_source_digest_independently_checked": False,
        "derivative_privacy_deidentification_performed": False,
        "reidentification_risk_eliminated": False,
        "participant_and_bystander_consent_independently_verified": False,
        "model_training_authorized": False,
        "commons_publication_authorized": False,
        "raw_video_uploaded": False,
        "external_message_sent": False,
        "effect": "NONE",
        "lifecycle_state": "SOURCE_POLICY_CANDIDATE_NOT_RUNTIME_OR_RECEIVER_ACK",
        "next_deed": "PRIVACY_SOURCE_AND_RECIPIENT_INDEPENDENT_REVIEW" if kind else "NONE",
        "nonclaims": [
            "CAMERA_NOT_ACCESSED", "REDACTION_POLICY_NE_ANONYMIZATION",
            "SMALL_CELL_THRESHOLD_NE_DIFFERENTIAL_PRIVACY",
            "METADATA_CONSENT_NE_INDEPENDENT_PERMISSION",
            "LOCAL_HASH_NE_INDEPENDENT_ORIGIN_ATTESTATION",
            "PUBLIC_CANDIDATE_NE_PUBLICATION",
            "COMMONS_SHARING_NE_MODEL_TRAINING_PERMISSION",
            "PERSONAL_WITNESS_NE_PUBLIC_EVIDENCE",
            "SOURCE_POLICY_NE_INSTALLED_STORAGE_OR_RETENTION",
        ],
    }
