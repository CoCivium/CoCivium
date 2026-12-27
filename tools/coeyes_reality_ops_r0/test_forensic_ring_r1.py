"""CoEyes R1: synthetic only; explicit non-claims and negative controls."""
import copy
import unittest

from forensic_ring_r1 import assess, KINDS, SCHEMA, WINDOW_SECONDS, MAX_RETAINED_EVENTS

NOW = "2026-11-30T12:55:00Z"
OLD = "2026-11-30T12:44:00Z"
PRIOR = "2026-11-30T12:54:00Z"


def policy():
    return {
        "keyboard_mouse": "ACTIVITY_TRANSITIONS_ONLY",
        "input_passthrough": True,
        "retention_seconds": WINDOW_SECONDS,
        "max_retained_events": MAX_RETAINED_EVENTS,
        "local_only": True,
        "no_cloud_upload": True,
        "auto_expiry": True,
        "screen": "OFF",
        "camera": "READY_NO_SENSOR_ACCESS",
        "microphone": "OFF",
    }


def event(event_id="h1", kind="HUMAN_WITNESS", code="RENDER_FROZEN",
          when=NOW, surface="X1_ChatA", episode="incident_1"):
    return {
        "event_id": event_id,
        "observed_at": when,
        "kind": kind,
        "observer_class": KINDS[kind],
        "privacy_class": "PUBLIC_SAFE_SYNTHETIC",
        "incident_code": code,
        "evidence_sha256": None,
        "surface_ref": surface,
        "episode_ref": episode,
    }


def packet(*events):
    return {"schema": SCHEMA, "as_of": NOW,
            "policy": policy(), "events": list(events)}


class ForensicWitnessTests(unittest.TestCase):
    def test_no_events_no_camera_and_keyboard_retained(self):
        d = assess(packet())
        self.assertEqual(d["state"], "NO_FRESH_EVENTS")
        self.assertEqual(d["ring"]["retained"], 0)
        self.assertEqual(d["policy"]["keyboard_mouse"], "ACTIVE_UNINTERRUPTED")
        self.assertFalse(d["policy"]["actual_sensors_started"])
        self.assertFalse(d["policy"]["actual_recording_performed"])
        self.assertEqual(d["capture_runtime"], "NOT_INSTALLED")
        self.assertEqual(d["effect"], "NONE")

    def test_first_person_render_stall_is_valid_witness(self):
        d = assess(packet(event()))
        self.assertEqual(d["state"], "HUMAN_WITNESS_RENDER_INCIDENT_PENDING_CORROBORATION")
        self.assertTrue(d["witness"]["human_report_preserved"])
        self.assertTrue(d["witness"]["render_freeze_reported"])
        self.assertFalse(d["witness"]["human_report_proves_root_cause"])
        self.assertFalse(d["witness"]["reported_identity_authenticated"])

    def test_manual_refresh_is_preserved_separately(self):
        d = assess(packet(event(), event("h2", code="REFRESH_RESTORED", when=NOW)))
        self.assertTrue(d["witness"]["refresh_restored_reported"])
        self.assertEqual(d["witness"]["first_person_reports"], 2)

    def test_same_surface_episode_temporal_machine_alert_not_causal_proof(self):
        alert = event("os1", "UI_RENDER_DELTA", "UI_UNRESPONSIVE", PRIOR)
        d = assess(packet(event(), alert))
        self.assertEqual(d["state"], "DECLARED_MULTISOURCE_INCIDENT_NOT_AUTHENTICATED_OR_CAUSAL")
        self.assertTrue(d["witness"]["separate_machine_alert_present"])
        self.assertFalse(d["witness"]["human_report_proves_root_cause"])

    def test_other_device_alert_does_not_corroborate(self):
        alert = event("os1", "UI_RENDER_DELTA", "UI_UNRESPONSIVE", PRIOR, surface="X2_ChatA")
        d = assess(packet(event(), alert))
        self.assertEqual(d["state"], "HUMAN_WITNESS_RENDER_INCIDENT_PENDING_CORROBORATION")
        self.assertFalse(d["witness"]["separate_machine_alert_present"])

    def test_other_episode_alert_does_not_corroborate(self):
        alert = event("os1", "UI_RENDER_DELTA", "UI_UNRESPONSIVE", PRIOR, episode="incident_2")
        d = assess(packet(event(), alert))
        self.assertFalse(d["witness"]["separate_machine_alert_present"])

    def test_six_minute_gap_is_not_correlated(self):
        alert = event("os1", "UI_RENDER_DELTA", "UI_UNRESPONSIVE",
                      "2026-11-30T12:47:00Z")
        d = assess(packet(event(), alert))
        self.assertFalse(d["witness"]["separate_machine_alert_present"])

    def test_stale_event_expires_not_represented_as_zero_work(self):
        d = assess(packet(event(when=OLD)))
        self.assertEqual(d["state"], "NO_FRESH_EVENTS")
        self.assertEqual(d["ring"]["expired"], 1)
        self.assertEqual(d["ring"]["retained"], 0)

    def test_exact_ten_minute_boundary_retained(self):
        d = assess(packet(event(when="2026-11-30T12:45:00Z")))
        self.assertEqual(d["ring"]["retained"], 1)

    def test_reverse_order_is_sorted_for_replay(self):
        d = assess(packet(event("new", when=NOW), event("old", when=PRIOR)))
        self.assertEqual([e["event_id"] for e in d["events"]], ["old", "new"])
        self.assertEqual(d["ring"]["eviction"], "OLDEST_FIRST")

    def test_ring_capacity_evicts_oldest_first(self):
        data = [event("e%03d" % i, "UI_HEARTBEAT", "RENDER_ALIVE") for i in range(245)]
        d = assess(packet(*data))
        self.assertEqual(d["ring"]["retained"], 240)
        self.assertEqual(d["ring"]["evicted_capacity"], 5)
        self.assertEqual(d["events"][0]["event_id"], "e005")

    def test_exact_duplicate_once_not_fake_extra_witness(self):
        e = event()
        d = assess(packet(e, dict(e)))
        self.assertEqual(d["ring"]["retained"], 1)
        self.assertEqual(d["witness"]["first_person_reports"], 1)

    def test_duplicate_id_with_changed_data_holds(self):
        with self.assertRaisesRegex(ValueError, "DUPLICATE_ID_CONFLICT"):
            assess(packet(event(), event(code="REFRESH_RESTORED")))

    def test_future_event_holds(self):
        with self.assertRaisesRegex(ValueError, "FUTURE_EVENT_HELD"):
            assess(packet(event(when="2026-11-30T12:56:00Z")))

    def test_naive_timestamp_holds(self):
        with self.assertRaisesRegex(ValueError, "NAIVE_TIME"):
            assess(packet(event(when="2026-11-30T12:55:00")))

    def test_raw_keys_not_allowed_in_packet(self):
        e = event()
        e["raw_keystrokes"] = "secret"
        with self.assertRaisesRegex(ValueError, "METADATA_ONLY_EVENT_FIELDS"):
            assess(packet(e))

    def test_raw_text_or_face_frame_not_allowed_in_packet(self):
        e = event()
        e["face_jpeg"] = "private"
        with self.assertRaisesRegex(ValueError, "METADATA_ONLY_EVENT_FIELDS"):
            assess(packet(e))

    def test_typed_human_witness_mismatch_holds(self):
        e = event()
        e["observer_class"] = "RECEIVER_OBSERVER"
        with self.assertRaisesRegex(ValueError, "MISMATCHED_WITNESS_IDENTITY_CLASS"):
            assess(packet(e))

    def test_invalid_source_scope_rejected(self):
        e = event()
        e["surface_ref"] = "https://private.example/path"
        with self.assertRaisesRegex(ValueError, "INVALID_SCOPED_WITNESS_REF"):
            assess(packet(e))

    def test_untrusted_sha_string_holds(self):
        e = event()
        e["evidence_sha256"] = "not-validated"
        with self.assertRaisesRegex(ValueError, "INVALID_EVIDENCE_DIGEST"):
            assess(packet(e))

    def test_hashed_evidence_is_not_independent_tamper_anchor(self):
        e = event()
        e["evidence_sha256"] = "a" * 64
        d = assess(packet(e))
        self.assertTrue(d["events"][0]["digest_present"])
        self.assertNotIn("evidence_sha256", d["events"][0])
        self.assertFalse(d["ring"]["projection_is_independent_anchor"])

    def test_keyboard_mouse_cannot_be_disabled(self):
        p = packet()
        p["policy"]["input_passthrough"] = False
        with self.assertRaisesRegex(ValueError, "KEYBOARD_MOUSE_MUST_REMAIN_USABLE"):
            assess(p)

    def test_keyboard_keylogging_cannot_be_enabled(self):
        p = packet()
        p["policy"]["keyboard_mouse"] = "RAW_KEYS"
        with self.assertRaisesRegex(ValueError, "RAW_KEYS_NOT_PERMITTED"):
            assess(p)

    def test_more_than_ten_minutes_storage_not_admitted(self):
        p = packet()
        p["policy"]["retention_seconds"] = 3600
        with self.assertRaisesRegex(ValueError, "TEN_MINUTE_WINDOW_REQUIRED"):
            assess(p)

    def test_no_cloud_upload_and_auto_expiry_required(self):
        p = packet()
        p["policy"]["no_cloud_upload"] = False
        with self.assertRaisesRegex(ValueError, "LOCAL_NO_UPLOAD_REQUIRED"):
            assess(p)
        p = packet()
        p["policy"]["auto_expiry"] = False
        with self.assertRaisesRegex(ValueError, "AUTO_EXPIRY_REQUIRED"):
            assess(p)

    def test_armed_camera_does_not_enable_motion_detection(self):
        p = packet()
        p["policy"]["motion_trigger_requested"] = True
        with self.assertRaisesRegex(ValueError, "MOTION_REQUIRES_ACTIVE_CONSENTED_CAMERA"):
            assess(p)

    def test_sensor_motion_metadata_rejected_without_camera_consent(self):
        e = event("cam1", "SENSOR_MOTION_METADATA", "MOTION_DETECTED")
        with self.assertRaisesRegex(ValueError, "MOTION_OBSERVER_NOT_CONSENT_QUALIFIED"):
            assess(packet(e))

    def test_camera_consent_requires_bystander_and_visible_stop(self):
        p = packet()
        p["policy"].update(camera="CONSENTED_SESSION",
                           camera_consent_confirmed=True,
                           others_consent_confirmed=False,
                           visible_recording_indicator=True,
                           stop_control_present=True,
                           on_device_encrypted_storage=True)
        with self.assertRaisesRegex(ValueError, "UNQUALIFIED_CONSENT_AND_STOP_camera"):
            assess(p)

    def test_consented_camera_metadata_is_still_not_a_real_capture(self):
        p = packet(event("cam1", "SENSOR_MOTION_METADATA", "MOTION_DETECTED"))
        p["policy"].update(camera="CONSENTED_SESSION",
                           motion_trigger_requested=True,
                           camera_consent_confirmed=True,
                           others_consent_confirmed=True,
                           visible_recording_indicator=True,
                           stop_control_present=True,
                           on_device_encrypted_storage=True)
        d = assess(p)
        self.assertEqual(d["ring"]["retained"], 1)
        self.assertFalse(d["policy"]["actual_recording_performed"])
        self.assertFalse(d["policy"]["actual_sensors_started"])
        self.assertFalse(d["policy"]["consent_source_independently_authenticated"])

    def test_screen_recording_requires_consent_masking_allowlist_and_stop(self):
        p = packet()
        p["policy"].update(screen="CONSENTED_SESSION",
                           screen_consent_confirmed=True,
                           mask_sensitive_windows=False,
                           allowlisted_surfaces=True,
                           visible_recording_indicator=True,
                           stop_control_present=True,
                           on_device_encrypted_storage=True)
        with self.assertRaisesRegex(ValueError, "UNQUALIFIED_CONSENT_AND_STOP_screen"):
            assess(p)

    def test_microphone_recording_requires_other_peoples_consent(self):
        p = packet()
        p["policy"].update(microphone="CONSENTED_SESSION",
                           microphone_consent_confirmed=True,
                           others_consent_confirmed=False,
                           visible_recording_indicator=True,
                           stop_control_present=True,
                           on_device_encrypted_storage=True)
        with self.assertRaisesRegex(ValueError, "UNQUALIFIED_CONSENT_AND_STOP_microphone"):
            assess(p)

    def test_face_is_not_sufficient_authentication(self):
        p = packet()
        p["policy"]["facial_identity_as_sole_authentication"] = True
        with self.assertRaisesRegex(ValueError, "FACE_NOT_SOLE_AUTHENTICATION"):
            assess(p)

    def test_face_expression_is_not_thought_reading(self):
        p = packet()
        p["policy"]["expression_as_thought_reading"] = True
        with self.assertRaisesRegex(ValueError, "NO_THOUGHT_INFERENCE_FROM_FACE"):
            assess(p)
        d = assess(packet())
        self.assertEqual(d["policy"]["expression_thought_inference"], "DISABLED")
        self.assertFalse(d["witness"]["face_presence_identity_proven"])

    def test_input_overflow_holds(self):
        with self.assertRaisesRegex(ValueError, "INPUT_EVENT_BUDGET"):
            assess(packet(*[event("e%d" % i) for i in range(513)]))

    def test_safety_latch_default_off_not_recording(self):
        d = assess(packet())
        self.assertEqual(d["policy"]["safety_latch"], "OFF")
        self.assertFalse(d["policy"]["video_ring_600s_installed"])
        self.assertFalse(d["policy"]["live_safety_latch_activated"])
        self.assertTrue(d["policy"]["camera_microphone_controls_independent"])

    def _consented_safety_profile(self):
        p = packet()
        p["policy"].update(
            camera="CONSENTED_SESSION",
            camera_consent_confirmed=True,
            others_consent_confirmed=True,
            visible_recording_indicator=True,
            stop_control_present=True,
            on_device_encrypted_storage=True,
            safety_latch="OPT_IN_LOCAL_ROLLING",
            safety_latch_opt_in=True,
            purpose="LOCAL_FORENSIC_SAFETY",
            shutter_has_absolute_priority=True,
            stop_disables_capture=True,
            no_background_reactivation_after_stop=True,
            camera_device_selected_by_participant=True,
            recording_notifies_bystanders=True,
        )
        return p

    def test_safety_latch_explicit_consent_policy_not_real_sensor_start(self):
        d = assess(self._consented_safety_profile())
        self.assertEqual(d["policy"]["safety_latch"], "OPT_IN_LOCAL_ROLLING")
        self.assertFalse(d["policy"]["actual_sensors_started"])
        self.assertFalse(d["policy"]["actual_recording_performed"])
        self.assertFalse(d["policy"]["consent_source_independently_authenticated"])
        self.assertEqual(d["policy"]["camera_privacy_shutter_state"], "UNOBSERVED_HARDWARE_STATE")

    def test_safety_latch_without_explicit_opt_in_holds(self):
        p = self._consented_safety_profile()
        p["policy"]["safety_latch_opt_in"] = False
        with self.assertRaisesRegex(ValueError, "SAFETY_LATCH_REQUIRES_EXPLICIT_SCOPED_CONSENT"):
            assess(p)

    def test_safety_latch_must_be_camera_consented(self):
        p = packet()
        p["policy"].update(safety_latch="OPT_IN_LOCAL_ROLLING",
                           safety_latch_opt_in=True)
        with self.assertRaisesRegex(ValueError, "SAFETY_LATCH_REQUIRES_EXPLICIT_SCOPED_CONSENT"):
            assess(p)

    def test_safety_latch_camera_has_separate_microphone_off(self):
        p = self._consented_safety_profile()
        p["policy"].update(microphone="CONSENTED_SESSION",
                           microphone_consent_confirmed=True)
        # Safety-latch policy forbids microphone even if its separate consent
        # has not been qualified; this earliest error is the safer boundary.
        with self.assertRaisesRegex(ValueError, "SAFETY_LATCH_REQUIRES_EXPLICIT_SCOPED_CONSENT"):
            assess(p)
        p["policy"]["others_consent_confirmed"] = True
        p["policy"]["microphone_consent_confirmed"] = True
        with self.assertRaisesRegex(ValueError, "SAFETY_LATCH_REQUIRES_EXPLICIT_SCOPED_CONSENT"):
            assess(p)

    def test_safety_latch_hardware_shutter_wins(self):
        p = self._consented_safety_profile()
        p["policy"]["shutter_has_absolute_priority"] = False
        with self.assertRaisesRegex(ValueError, "SAFETY_LATCH_REQUIRES_EXPLICIT_SCOPED_CONSENT"):
            assess(p)
        p = self._consented_safety_profile()
        p["policy"]["automatic_reopen_closed_shutter"] = True
        with self.assertRaisesRegex(ValueError, "NEVER_OVERRIDE_PHYSICAL_SHUTTER"):
            assess(p)

    def test_safety_latch_stop_disables_recording_no_reactivation(self):
        p = self._consented_safety_profile()
        p["policy"]["stop_disables_capture"] = False
        with self.assertRaisesRegex(ValueError, "SAFETY_LATCH_REQUIRES_EXPLICIT_SCOPED_CONSENT"):
            assess(p)
        p = self._consented_safety_profile()
        p["policy"]["reactivate_after_explicit_stop"] = True
        with self.assertRaisesRegex(ValueError, "STOP_IS_FINAL_WITHOUT_NEW_OPT_IN"):
            assess(p)

    def test_safety_latch_requires_participant_selected_device_and_notice(self):
        p = self._consented_safety_profile()
        p["policy"]["camera_device_selected_by_participant"] = False
        with self.assertRaisesRegex(ValueError, "SAFETY_LATCH_REQUIRES_EXPLICIT_SCOPED_CONSENT"):
            assess(p)
        p = self._consented_safety_profile()
        p["policy"]["recording_notifies_bystanders"] = False
        with self.assertRaisesRegex(ValueError, "SAFETY_LATCH_REQUIRES_EXPLICIT_SCOPED_CONSENT"):
            assess(p)

    def test_safety_latch_mode_invalid_holds(self):
        p = packet()
        p["policy"]["safety_latch"] = "FOREVER_HIDDEN_RECORDING"
        with self.assertRaisesRegex(ValueError, "UNKNOWN_SAFETY_LATCH_MODE"):
            assess(p)

    def test_user_satisfaction_report_is_first_person_not_automatic_emotion(self):
        d = assess(packet(event("u1", "HUMAN_WITNESS", "USER_REPORTED_SATISFACTION")))
        self.assertEqual(d["participant_feedback"]["reported_satisfaction_count"], 1)
        self.assertFalse(d["participant_feedback"]["automatic_happiness_or_thought_detection"])
        self.assertFalse(d["participant_feedback"]["declared_same_episode_gesture_report_candidate"])

    def test_camera_posture_with_camera_off_is_rejected(self):
        e = event("g1", "CAMERA_GESTURE_METADATA", "GESTURE_LEAN_BACK")
        with self.assertRaisesRegex(ValueError, "GESTURE_REQUIRES_CONSENTED_CAMERA_METADATA"):
            assess(packet(e))

    def test_user_labeled_gesture_pair_requires_consented_camera_and_same_context(self):
        p = self._consented_safety_profile()
        p["events"] = [
            event("u1", "HUMAN_WITNESS", "USER_REPORTED_SATISFACTION"),
            event("g1", "CAMERA_GESTURE_METADATA", "GESTURE_LEAN_BACK", when=PRIOR),
        ]
        d = assess(p)
        self.assertTrue(d["participant_feedback"]["declared_same_episode_gesture_report_candidate"])
        self.assertEqual(d["participant_feedback"]["consented_camera_lean_back_count"], 1)
        self.assertFalse(d["participant_feedback"]["automatic_happiness_or_thought_detection"])
        self.assertFalse(d["participant_feedback"]["new_biometric_or_psychological_model_trained"])
        self.assertEqual(d["effect"], "NONE")

    def test_lean_back_without_a_user_report_is_not_called_happiness(self):
        p = self._consented_safety_profile()
        p["events"] = [event("g1", "CAMERA_GESTURE_METADATA", "GESTURE_LEAN_BACK")]
        d = assess(p)
        self.assertFalse(d["participant_feedback"]["declared_same_episode_gesture_report_candidate"])
        self.assertEqual(d["participant_feedback"]["reported_satisfaction_count"], 0)

    def test_lean_back_on_other_surface_cannot_validate_this_witness(self):
        p = self._consented_safety_profile()
        p["events"] = [
            event("u1", "HUMAN_WITNESS", "USER_REPORTED_SATISFACTION"),
            event("g1", "CAMERA_GESTURE_METADATA", "GESTURE_LEAN_BACK", surface="X2_Camera"),
        ]
        d = assess(p)
        self.assertFalse(d["participant_feedback"]["declared_same_episode_gesture_report_candidate"])

    def test_lean_back_other_episode_cannot_validate_this_witness(self):
        p = self._consented_safety_profile()
        p["events"] = [
            event("u1", "HUMAN_WITNESS", "USER_REPORTED_SATISFACTION"),
            event("g1", "CAMERA_GESTURE_METADATA", "GESTURE_LEAN_BACK", episode="different"),
        ]
        d = assess(p)
        self.assertFalse(d["participant_feedback"]["declared_same_episode_gesture_report_candidate"])

    def test_rear_zone_notice_requires_separate_opt_in(self):
        p = self._consented_safety_profile()
        p["policy"]["rear_zone_alerts"] = "OPT_IN_REVIEW_CANDIDATE"
        with self.assertRaisesRegex(ValueError, "REAR_ZONE_REQUIRES_SEPARATE_CONSENT_AND_CALIBRATION"):
            assess(p)

    def test_rear_zone_requires_camera_consent_and_calibration(self):
        p = packet()
        p["policy"].update(
            rear_zone_alerts="OPT_IN_REVIEW_CANDIDATE",
            rear_zone_user_opt_in=True,
            rear_zone_calibrated=True,
            rear_zone_quiet_notifications=True,
            no_auto_emergency_contact=True,
            rear_zone_visible_pause=True,
            others_consent_confirmed=True,
        )
        with self.assertRaisesRegex(ValueError, "REAR_ZONE_REQUIRES_SEPARATE_CONSENT_AND_CALIBRATION"):
            assess(p)

    def test_opted_in_rear_zone_motion_is_not_threat_or_real_alert(self):
        p = self._consented_safety_profile()
        p["policy"].update(
            rear_zone_alerts="OPT_IN_REVIEW_CANDIDATE",
            rear_zone_user_opt_in=True,
            rear_zone_calibrated=True,
            rear_zone_quiet_notifications=True,
            no_auto_emergency_contact=True,
            rear_zone_visible_pause=True,
        )
        p["events"] = [event("rz1", "REAR_ZONE_MOTION_METADATA", "REAR_ZONE_ACTIVITY")]
        d = assess(p)
        self.assertEqual(d["rear_zone_safety"]["candidate_motion_events"], 1)
        self.assertEqual(d["rear_zone_safety"]["alerts_sent"], 0)
        self.assertFalse(d["rear_zone_safety"]["person_identity_detected"])
        self.assertFalse(d["rear_zone_safety"]["danger_or_intent_detected"])
        self.assertFalse(d["rear_zone_safety"]["physical_safety_guaranteed"])

    def test_rear_zone_event_without_admitted_feature_rejected(self):
        p = self._consented_safety_profile()
        p["events"] = [event("rz1", "REAR_ZONE_MOTION_METADATA", "REAR_ZONE_ACTIVITY")]
        with self.assertRaisesRegex(ValueError, "REAR_ZONE_REQUIRES_ADMITTED_OPTION"):
            assess(p)

    def test_unknown_gesture_code_rejected(self):
        p = self._consented_safety_profile()
        p["events"] = [event("g1", "CAMERA_GESTURE_METADATA", "MOTION_DETECTED")]
        with self.assertRaisesRegex(ValueError, "GESTURE_REQUIRES_CONSENTED_CAMERA_METADATA"):
            assess(p)

    def test_no_raw_face_or_body_pose_bytes_in_event_schema(self):
        p = self._consented_safety_profile()
        e = event("g1", "CAMERA_GESTURE_METADATA", "GESTURE_LEAN_BACK")
        e["body_pose_vector"] = [1, 2, 3]
        p["events"] = [e]
        with self.assertRaisesRegex(ValueError, "METADATA_ONLY_EVENT_FIELDS"):
            assess(p)

    def test_invalid_schema_holds(self):
        p = packet()
        p["schema"] = "unknown"
        with self.assertRaisesRegex(ValueError, "INVALID_SCHEMA"):
            assess(p)


if __name__ == "__main__":
    unittest.main()
