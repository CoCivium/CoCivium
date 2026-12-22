#!/usr/bin/env python3
"""CoEyes R1: private human-plus-machine ten-minute event witness, not a recorder.

All inputs are synthetic or caller-labelled. No OS sensors, screenshot capture,
video/audio access, keystrokes, file writes, network, background work, or actuation.
Consent assertions in metadata are not authenticated permission grants.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import re

SCHEMA = "CoEyes.ForensicWitnessRing.R1.SYNTHETIC"
WINDOW_SECONDS = 600
MAX_INPUT_EVENTS = 512
MAX_RETAINED_EVENTS = 240
EVENT_KEYS = frozenset((
    "event_id", "observed_at", "kind", "observer_class",
    "privacy_class", "incident_code", "evidence_sha256",
    "surface_ref", "episode_ref"
))
KINDS = {
    "HUMAN_WITNESS": "HUMAN_FIRST_PERSON",
    "INPUT_ACTIVITY_TRANSITION": "LOCAL_ACTIVITY_METADATA",
    "UI_RENDER_DELTA": "LOCAL_UI_OBSERVER",
    "UI_HEARTBEAT": "LOCAL_UI_OBSERVER",
    "OS_PROCESS_STATE": "LOCAL_OS_OBSERVER",
    "RECEIVER_STATE": "RECEIVER_OBSERVER",
    "POPUP_OBSERVATION": "LOCAL_OS_OBSERVER",
    "SENSOR_MOTION_METADATA": "CONSENTED_SENSOR_METADATA",
    "CAMERA_GESTURE_METADATA": "CONSENTED_SENSOR_METADATA",
    "REAR_ZONE_MOTION_METADATA": "CONSENTED_SENSOR_METADATA",
}
PRIVACY_CLASSES = {"PUBLIC_SAFE_SYNTHETIC", "LOCAL_PRIVATE_METADATA", "REDACTED_METADATA"}
CODES = {
    "RENDER_FROZEN", "REFRESH_RESTORED", "UI_UNRESPONSIVE",
    "POPUP_INTERRUPTION", "INPUT_ACTIVE", "INPUT_IDLE",
    "RENDER_CHANGED", "RENDER_ALIVE", "PROCESS_PRESENT",
    "PROCESS_MISSING", "RECEIVER_ACK", "RECEIVER_HELD",
    "MOTION_DETECTED", "GESTURE_LEAN_BACK", "USER_REPORTED_SATISFACTION",
    "REAR_ZONE_ACTIVITY", "UNKNOWN"
}
IDENTIFIER = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")
HEX256 = re.compile(r"^[a-f0-9]{64}$")
SENSOR_MODES = {"OFF", "READY_NO_SENSOR_ACCESS", "CONSENTED_SESSION"}


def utc(text: str) -> datetime:
    if not isinstance(text, str):
        raise ValueError("INVALID_TIME")
    try:
        moment = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("INVALID_TIME") from exc
    if moment.tzinfo is None or moment.utcoffset() is None:
        raise ValueError("NAIVE_TIME")
    return moment.astimezone(timezone.utc)


def _policy(policy: dict) -> dict:
    if not isinstance(policy, dict):
        raise ValueError("POLICY_REQUIRED")
    if policy.get("keyboard_mouse") != "ACTIVITY_TRANSITIONS_ONLY":
        raise ValueError("RAW_KEYS_NOT_PERMITTED")
    if policy.get("input_passthrough") is not True:
        raise ValueError("KEYBOARD_MOUSE_MUST_REMAIN_USABLE")
    if policy.get("retention_seconds") != WINDOW_SECONDS:
        raise ValueError("TEN_MINUTE_WINDOW_REQUIRED")
    if policy.get("max_retained_events") != MAX_RETAINED_EVENTS:
        raise ValueError("EVENT_CAPACITY_REQUIRED")
    if policy.get("local_only") is not True or policy.get("no_cloud_upload") is not True:
        raise ValueError("LOCAL_NO_UPLOAD_REQUIRED")
    if policy.get("auto_expiry") is not True:
        raise ValueError("AUTO_EXPIRY_REQUIRED")
    for sensor in ("screen", "camera", "microphone"):
        mode = policy.get(sensor)
        if mode not in SENSOR_MODES:
            raise ValueError("INVALID_SENSOR_MODE_" + sensor)
        if mode == "CONSENTED_SESSION":
            required = [
                sensor + "_consent_confirmed",
                "visible_recording_indicator",
                "stop_control_present",
                "on_device_encrypted_storage",
            ]
            if sensor == "screen":
                required += ["mask_sensitive_windows", "allowlisted_surfaces"]
            if sensor in ("camera", "microphone"):
                required += ["others_consent_confirmed"]
            if not all(policy.get(key) is True for key in required):
                raise ValueError("UNQUALIFIED_CONSENT_AND_STOP_" + sensor)
    if policy.get("motion_trigger_requested") is True and policy["camera"] != "CONSENTED_SESSION":
        raise ValueError("MOTION_REQUIRES_ACTIVE_CONSENTED_CAMERA")
    if policy.get("facial_identity_as_sole_authentication") is True:
        raise ValueError("FACE_NOT_SOLE_AUTHENTICATION")
    if policy.get("expression_as_thought_reading") is True:
        raise ValueError("NO_THOUGHT_INFERENCE_FROM_FACE")
    # No implied device/biometric consent from an occupation, role or past nod.
    # A local always-ready health monitor is distinct from a video recorder.
    latch = policy.get("safety_latch", "OFF")
    if latch not in {"OFF", "OPT_IN_LOCAL_ROLLING"}:
        raise ValueError("UNKNOWN_SAFETY_LATCH_MODE")
    if latch == "OPT_IN_LOCAL_ROLLING":
        required = (
            policy.get("camera") == "CONSENTED_SESSION",
            policy.get("safety_latch_opt_in") is True,
            policy.get("purpose") == "LOCAL_FORENSIC_SAFETY",
            policy.get("microphone") == "OFF",
            policy.get("shutter_has_absolute_priority") is True,
            policy.get("stop_disables_capture") is True,
            policy.get("no_background_reactivation_after_stop") is True,
            policy.get("camera_device_selected_by_participant") is True,
            policy.get("recording_notifies_bystanders") is True,
        )
        if not all(required):
            raise ValueError("SAFETY_LATCH_REQUIRES_EXPLICIT_SCOPED_CONSENT")
    if policy.get("automatic_reopen_closed_shutter") is True:
        raise ValueError("NEVER_OVERRIDE_PHYSICAL_SHUTTER")
    if policy.get("reactivate_after_explicit_stop") is True:
        raise ValueError("STOP_IS_FINAL_WITHOUT_NEW_OPT_IN")
    # Watching behind a participant is a distinct optional purpose, not a
    # generic permission to identify people, follow them or raise alarms.
    rear_zone = policy.get("rear_zone_alerts", "OFF")
    if rear_zone not in {"OFF", "OPT_IN_REVIEW_CANDIDATE"}:
        raise ValueError("UNKNOWN_REAR_ZONE_MODE")
    if rear_zone == "OPT_IN_REVIEW_CANDIDATE":
        if not all((
            policy.get("camera") == "CONSENTED_SESSION",
            policy.get("rear_zone_user_opt_in") is True,
            policy.get("rear_zone_calibrated") is True,
            policy.get("rear_zone_quiet_notifications") is True,
            policy.get("no_auto_emergency_contact") is True,
            policy.get("rear_zone_visible_pause") is True,
            policy.get("others_consent_confirmed") is True,
        )):
            raise ValueError("REAR_ZONE_REQUIRES_SEPARATE_CONSENT_AND_CALIBRATION")
    return {
        "keyboard_mouse": "ACTIVE_UNINTERRUPTED",
        "key_contents_collected": False,
        "input_transitions_only": True,
        "capture_modes": {key: policy[key] for key in ("screen", "camera", "microphone")},
        "actual_sensors_started": False,
        "actual_recording_performed": False,
        "consent_source_independently_authenticated": False,
        "motion_ready_requires_live_camera_processing": True,
        "facial_identity_verification": "NOT_PERFORMED",
        "expression_thought_inference": "DISABLED",
        "safety_latch": latch,
        "camera_privacy_shutter_state": "UNOBSERVED_HARDWARE_STATE",
        "camera_microphone_controls_independent": True,
        "physical_shutter_blocks_only_ITS_CAMERA_LENS": True,
        "camera_source_identity_authenticated": False,
        "video_ring_600s_installed": False,
        "live_safety_latch_activated": False,
        "post_stop_reactivation_authorized": False,
        "rear_zone_alerts": rear_zone,
        "actual_safety_alerts_sent": 0,
        "safety_guarantee_proven": False,
    }


def assess(packet: dict) -> dict:
    if not isinstance(packet, dict) or packet.get("schema") != SCHEMA:
        raise ValueError("INVALID_SCHEMA")
    now = utc(packet.get("as_of"))
    policy = _policy(packet.get("policy"))
    events = packet.get("events")
    if not isinstance(events, list) or len(events) > MAX_INPUT_EVENTS:
        raise ValueError("INPUT_EVENT_BUDGET")
    distinct: dict[str, dict] = {}
    stale = 0
    for e in events:
        if not isinstance(e, dict) or set(e) != EVENT_KEYS:
            raise ValueError("METADATA_ONLY_EVENT_FIELDS")
        event_id = e["event_id"]
        if not isinstance(event_id, str) or not IDENTIFIER.fullmatch(event_id):
            raise ValueError("INVALID_EVENT_ID")
        for scoped in ("surface_ref", "episode_ref"):
            if not isinstance(e[scoped], str) or not IDENTIFIER.fullmatch(e[scoped]):
                raise ValueError("INVALID_SCOPED_WITNESS_REF")
        if e["kind"] not in KINDS or e["observer_class"] != KINDS[e["kind"]]:
            raise ValueError("MISMATCHED_WITNESS_IDENTITY_CLASS")
        if e["privacy_class"] not in PRIVACY_CLASSES or e["incident_code"] not in CODES:
            raise ValueError("INVALID_PRIVACY_OR_EVENT_CLASS")
        if e["evidence_sha256"] is not None and (
            not isinstance(e["evidence_sha256"], str)
            or not HEX256.fullmatch(e["evidence_sha256"])
        ):
            raise ValueError("INVALID_EVIDENCE_DIGEST")
        if e["kind"] == "SENSOR_MOTION_METADATA" and (
            policy["capture_modes"]["camera"] != "CONSENTED_SESSION"
            or e["incident_code"] != "MOTION_DETECTED"
        ):
            raise ValueError("MOTION_OBSERVER_NOT_CONSENT_QUALIFIED")
        if e["kind"] == "CAMERA_GESTURE_METADATA" and (
            policy["capture_modes"]["camera"] != "CONSENTED_SESSION"
            or e["incident_code"] != "GESTURE_LEAN_BACK"
        ):
            raise ValueError("GESTURE_REQUIRES_CONSENTED_CAMERA_METADATA")
        if e["kind"] == "REAR_ZONE_MOTION_METADATA" and (
            policy["rear_zone_alerts"] != "OPT_IN_REVIEW_CANDIDATE"
            or e["incident_code"] != "REAR_ZONE_ACTIVITY"
        ):
            raise ValueError("REAR_ZONE_REQUIRES_ADMITTED_OPTION")
        if e["kind"] == "HUMAN_WITNESS" and e["incident_code"] not in {
            "RENDER_FROZEN", "REFRESH_RESTORED", "UI_UNRESPONSIVE",
            "POPUP_INTERRUPTION", "USER_REPORTED_SATISFACTION", "UNKNOWN"
        }:
            raise ValueError("HUMAN_REPORT_CODE_MISMATCH")
        time = utc(e["observed_at"])
        age = (now - time).total_seconds()
        if age < -2:
            raise ValueError("FUTURE_EVENT_HELD")
        if event_id in distinct:
            if distinct[event_id] != e:
                raise ValueError("DUPLICATE_ID_CONFLICT")
            continue
        if age > WINDOW_SECONDS:
            stale += 1
            continue
        if age < 0:
            raise ValueError("FUTURE_EVENT_HELD")
        distinct[event_id] = e
    kept = sorted(distinct.values(), key=lambda e: (utc(e["observed_at"]), e["event_id"]))
    evicted_capacity = max(0, len(kept) - MAX_RETAINED_EVENTS)
    if evicted_capacity:
        kept = kept[-MAX_RETAINED_EVENTS:]
    # Deterministic only; no background clock or independent write evidence.
    counts = Counter(e["kind"] for e in kept)
    human_codes = [e["incident_code"] for e in kept if e["kind"] == "HUMAN_WITNESS"]
    machine_codes = [e["incident_code"] for e in kept if e["kind"] != "HUMAN_WITNESS"]
    has_reported_freeze = any(x in {"RENDER_FROZEN", "UI_UNRESPONSIVE"} for x in human_codes)
    human_candidates = [
        e for e in kept if e["kind"] == "HUMAN_WITNESS"
        and e["incident_code"] in {"RENDER_FROZEN", "UI_UNRESPONSIVE"}
    ]
    machine_candidates = [
        e for e in kept if e["kind"] != "HUMAN_WITNESS"
        and e["incident_code"] == "UI_UNRESPONSIVE"
    ]
    has_correlated_machine_alert = any(
        h["surface_ref"] == m["surface_ref"]
        and h["episode_ref"] == m["episode_ref"]
        and abs((utc(h["observed_at"]) - utc(m["observed_at"])).total_seconds()) <= 120
        for h in human_candidates for m in machine_candidates
    )
    # A user-described gesture meaning is not a universal psychological
    # classifier. Matching labels and episodes only yields a candidate link.
    reported_satisfaction = [
        e for e in kept if e["kind"] == "HUMAN_WITNESS"
        and e["incident_code"] == "USER_REPORTED_SATISFACTION"
    ]
    observed_gesture = [
        e for e in kept if e["kind"] == "CAMERA_GESTURE_METADATA"
        and e["incident_code"] == "GESTURE_LEAN_BACK"
    ]
    personalized_pair_candidate = any(
        h["surface_ref"] == m["surface_ref"]
        and h["episode_ref"] == m["episode_ref"]
        and abs((utc(h["observed_at"]) - utc(m["observed_at"])).total_seconds()) <= 120
        for h in reported_satisfaction for m in observed_gesture
    )
    if has_reported_freeze and has_correlated_machine_alert:
        state = "DECLARED_MULTISOURCE_INCIDENT_NOT_AUTHENTICATED_OR_CAUSAL"
    elif has_reported_freeze:
        state = "HUMAN_WITNESS_RENDER_INCIDENT_PENDING_CORROBORATION"
    elif kept:
        state = "BOUNDED_OBSERVATIONS_NO_CAUSE_PROOF"
    else:
        state = "NO_FRESH_EVENTS"
    public_projection = [
        {
            "event_id": e["event_id"],
            "observed_at": utc(e["observed_at"]).isoformat(),
            "kind": e["kind"],
            "observer_class": e["observer_class"],
            "incident_code": e["incident_code"],
            "surface_ref": e["surface_ref"],
            "episode_ref": e["episode_ref"],
            "privacy_class": e["privacy_class"],
            "digest_present": e["evidence_sha256"] is not None,
        }
        for e in kept
    ]
    digest = hashlib.sha256(
        json.dumps(public_projection, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    return {
        "schema": "CoEyes.ForensicWitnessDecision.R1.SYNTHETIC",
        "state": state,
        "as_of": now.isoformat(),
        "ring": {
            "window_seconds": WINDOW_SECONDS,
            "eviction": "OLDEST_FIRST",
            "playback": "CHRONOLOGICAL_OR_REVERSE_CHRONOLOGICAL",
            "retained": len(kept),
            "expired": stale,
            "evicted_capacity": evicted_capacity,
            "counts_by_kind": dict(sorted(counts.items())),
            "projection_sha256": digest,
            "projection_is_independent_anchor": False,
        },
        "witness": {
            "first_person_reports": counts["HUMAN_WITNESS"],
            "human_report_preserved": bool(counts["HUMAN_WITNESS"]),
            "human_report_proves_root_cause": False,
            "reported_identity_authenticated": False,
            "cross_source_ids_are_caller_claimed": True,
            "machine_evidence_proves_inner_thoughts": False,
            "render_freeze_reported": has_reported_freeze,
            "refresh_restored_reported": "REFRESH_RESTORED" in human_codes,
            "separate_machine_alert_present": has_correlated_machine_alert,
            "face_presence_identity_proven": False,
        },
        "participant_feedback": {
            "reported_satisfaction_count": len(reported_satisfaction),
            "consented_camera_lean_back_count": len(observed_gesture),
            "declared_same_episode_gesture_report_candidate": personalized_pair_candidate,
            "automatic_happiness_or_thought_detection": False,
            "new_biometric_or_psychological_model_trained": False,
            "observer_identity_authenticated": False,
        },
        "rear_zone_safety": {
            "candidate_motion_events": counts["REAR_ZONE_MOTION_METADATA"],
            "alerts_sent": 0,
            "person_identity_detected": False,
            "danger_or_intent_detected": False,
            "physical_safety_guaranteed": False,
            "scope": "SYNTHETIC_CANDIDATE_ONLY",
        },
        "policy": policy,
        "events": public_projection,
        "effect": "NONE",
        "capture_runtime": "NOT_INSTALLED",
        "receiver_ack": "NOT_OBSERVED",
        "nonclaims": [
            "PERSONAL_WITNESS_NE_ROOT_CAUSE",
            "DECLARED_SCOPE_NE_AUTHENTICATED_WITNESS",
            "SCREENSHOT_NE_RUNTIME",
            "FACE_RECORDING_NE_SECURE_IDENTITY_AUTH",
            "FACE_EXPRESSION_NE_THOUGHT_DECODING",
            "MOTION_TRIGGER_NE_CAMERA_OFF",
            "HARDWARE_SHUTTER_NE_MICROPHONE_MUTE",
            "SHUTTER_ONE_CAMERA_NE_ALL_CAMERAS_DISABLED",
            "OPT_IN_POLICY_NE_VERIFIED_OS_CONSENT",
            "SAFETY_LATCH_CANDIDATE_NE_LIVE_VIDEO_RING",
            "STOP_NE_AUTOMATIC_RESTART",
            "GESTURE_NE_EMOTION_OR_THOUGHT",
            "PERSONAL_GESTURE_NE_GENERAL_POPULATION_CLASSIFIER",
            "REAR_MOTION_NE_THREAT_OR_INTENT",
            "ALERT_CANDIDATE_NE_SAFETY_GUARANTEE",
            "POLICY_ASSERTION_NE_DEVICE_CONSENT",
            "SYNTHETIC_RING_NE_REAL_SCREEN_MOVIE",
            "LOCAL_DIGEST_NE_INDEPENDENT_TAMPER_PROOF",
            "UI_VISIBLE_NE_RECEIVER_ACK",
        ],
    }
