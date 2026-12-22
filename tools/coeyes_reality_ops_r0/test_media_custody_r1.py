"""CoEyes synthetic-only local/commons privacy checks, no actual media."""
import unittest
from media_custody_r1 import policy, SCHEMA


def base():
    return {"schema": SCHEMA, "source_ref": "fictional_source",
        "custody": dict(storage="ENCRYPTED_LOCAL_ONLY", encrypted_at_rest=True,
            raw_ttl_seconds=600, auto_expiry=True, remote_sync=False,
            keyboard_mouse_untouched=True, raw_data_exported=False,
            raw_training_default_off=True, pin_lease_seconds=0,
            pin_explicitly_approved=False), "export": None}


def public(kind="AGGREGATED_STATISTICS_CANDIDATE"):
    p = base()
    p["export"] = dict(kind=kind, purpose="GENERAL_STATISTICS",
        separate_opt_in=True, third_party_rights_reviewed=True,
        original_source_digest="a"*64, derivative_digest="b"*64,
        lineage_reviewed=True, publication_preview_reviewed=True,
        independent_privacy_reviewed=True, publication_signoff_declared=True,
        destination_verified=True, raw_video_included=False,
        includes_faces=False, includes_voices=False,
        includes_identifiable_background=False, includes_screen_content=False,
        includes_precise_timestamp_or_geolocation=False, includes_unique_gait=False,
        cell_min_count=25, cell_suppression_reviewed=True,
        inferred_private_states=False, model_training_requested=False,
        separate_training_opt_in=False)
    if kind == "REDACTED_MEDIA_CANDIDATE":
        p["export"].update(purpose="PUBLIC_ILLUSTRATION", cell_min_count=None,
                           cell_suppression_reviewed=False)
    return p


class LocalCustody(unittest.TestCase):
    def test_default_local_is_not_activated_or_published(self):
        r = policy(base())
        self.assertEqual(r["state"], "PRIVATE_LOCAL_POLICY_CANDIDATE")
        self.assertFalse(r["commons_publication_authorized"])
        self.assertFalse(r["model_training_authorized"])
        self.assertFalse(r["raw_video_uploaded"])
        self.assertEqual(r["effect"], "NONE")

    def test_encryption_and_local_storage_required(self):
        p = base(); p["custody"]["encrypted_at_rest"] = False
        with self.assertRaisesRegex(ValueError, "PRIVATE_RAW_MUST_STAY_ENCRYPTED_LOCAL"): policy(p)

    def test_no_remote_sync_or_raw_export(self):
        for key in ("remote_sync", "raw_data_exported"):
            p = base(); p["custody"][key] = True
            with self.assertRaisesRegex(ValueError, "PRIVATE_RAW_NEVER_UPLOAD_OR_SYNC"): policy(p)

    def test_raw_expiry_and_keyboard_must_remain(self):
        p = base(); p["custody"]["raw_ttl_seconds"] = 3600
        with self.assertRaisesRegex(ValueError, "TEN_MINUTE_RAW_EXPIRY_REQUIRED"): policy(p)
        p = base(); p["custody"]["keyboard_mouse_untouched"] = False
        with self.assertRaisesRegex(ValueError, "INPUT_CONTROL_MUST_REMAIN_USABLE"): policy(p)

    def test_training_does_not_follow_camera_consent(self):
        p = base(); p["custody"]["raw_training_default_off"] = False
        with self.assertRaisesRegex(ValueError, "NO_IMPLICIT_MODEL_TRAINING"): policy(p)

    def test_pin_is_separately_approved_and_bounded(self):
        p = base(); p["custody"]["pin_lease_seconds"] = 1800
        with self.assertRaisesRegex(ValueError, "PIN_REQUIRES_SEPARATE_CONSENT"): policy(p)
        p["custody"]["pin_explicitly_approved"] = True
        self.assertEqual(policy(p)["effect"], "NONE")
        p["custody"]["pin_lease_seconds"] = 86401
        with self.assertRaisesRegex(ValueError, "BOUNDED_INCIDENT_PIN_REQUIRED"): policy(p)


class CommonsReview(unittest.TestCase):
    def test_perfect_aggregate_metadata_still_not_publication(self):
        r = policy(public())
        self.assertEqual(r["state"], "INDEPENDENT_RECEIVER_REVIEW_CANDIDATE_NO_PUBLICATION")
        self.assertEqual(r["effect"], "NONE")
        self.assertFalse(r["commons_publication_authorized"])
        self.assertFalse(r["participant_and_bystander_consent_independently_verified"])
        self.assertFalse(r["reidentification_risk_eliminated"])

    def test_opt_in_and_bystander_are_separate_gates(self):
        p = public(); p["export"].update(separate_opt_in=False, third_party_rights_reviewed=False)
        r = policy(p)
        self.assertIn("HOLD_NO_PER_EXPORT_PARTICIPANT_OPT_IN", r["holds"])
        self.assertIn("HOLD_BYSTANDER_AND_THIRD_PARTY_RIGHTS", r["holds"])

    def test_preview_privacy_review_and_public_authority(self):
        p = public()
        p["export"].update(publication_preview_reviewed=False,
            independent_privacy_reviewed=False, publication_signoff_declared=False)
        r = policy(p)
        self.assertIn("HOLD_PARTICIPANT_PUBLIC_PREVIEW", r["holds"])
        self.assertIn("HOLD_INDEPENDENT_REIDENTIFICATION_REVIEW", r["holds"])
        self.assertIn("HOLD_FINAL_EXPLICIT_PUBLICATION_AUTHORITY", r["holds"])

    def test_source_digests_not_an_authenticity_claim(self):
        p = public(); p["export"]["lineage_reviewed"] = False
        r = policy(p)
        self.assertIn("HOLD_SOURCE_DERIVATIVE_PROVENANCE", r["holds"])
        self.assertFalse(r["private_source_digest_independently_checked"])

    def test_raw_clip_never_accidentally_public(self):
        p = public(); p["export"]["raw_video_included"] = True
        self.assertIn("HOLD_RAW_FOOTAGE_NOT_COMMONS", policy(p)["holds"])

    def test_small_cell_is_not_anonymous(self):
        for cell in (0, 1, 19, True, None):
            p = public(); p["export"]["cell_min_count"] = cell
            self.assertIn("HOLD_SMALL_OR_UNQUALIFIED_AGGREGATE_CELL", policy(p)["holds"])

    def test_cell_suppression_review_required(self):
        p = public(); p["export"]["cell_suppression_reviewed"] = False
        self.assertIn("HOLD_AGGREGATE_CELL_SUPPRESSION_REVIEW", policy(p)["holds"])

    def test_faces_voice_room_screen_timing_and_gait_block_aggregate(self):
        for key in ("includes_faces", "includes_voices", "includes_identifiable_background",
                    "includes_screen_content", "includes_precise_timestamp_or_geolocation",
                    "includes_unique_gait"):
            p = public(); p["export"][key] = True
            self.assertIn("HOLD_PERSON_IDENTIFIERS_IN_STATISTICAL_EXPORT", policy(p)["holds"], key)

    def test_clip_blurring_not_sufficient_privacy(self):
        p = public("REDACTED_MEDIA_CANDIDATE")
        self.assertFalse(policy(p)["commons_publication_authorized"])
        p["export"]["includes_identifiable_background"] = True
        self.assertIn("HOLD_MEDIA_REIDENTIFICATION_EXPOSURE", policy(p)["holds"])

    def test_training_requires_separate_opt_in_and_never_auto_starts(self):
        p = public(); p["export"]["model_training_requested"] = True
        self.assertIn("HOLD_TRAINING_IS_SEPARATE_PERMISSION", policy(p)["holds"])
        p["export"]["separate_training_opt_in"] = True
        self.assertFalse(policy(p)["model_training_authorized"])

    def test_private_psychological_inference_not_statistical_consent(self):
        p = public(); p["export"]["inferred_private_states"] = True
        self.assertIn("HOLD_UNSUPPORTED_PSYCHOLOGICAL_OR_PRIVATE_STATE_INFERENCE", policy(p)["holds"])

    def test_unexpected_data_field_and_invalid_digest_fail(self):
        p = public(); p["export"]["video_bytes"] = "secret"
        with self.assertRaisesRegex(ValueError, "EXACT_EXPORT_POLICY_REQUIRED"): policy(p)
        p = public(); p["export"]["derivative_digest"] = "not_sha"
        with self.assertRaisesRegex(ValueError, "UNQUALIFIED_LINEAGE_HASH"): policy(p)

    def test_private_source_reference_not_exposed_publicly(self):
        p = public(); p["source_ref"] = "secret_room_123"
        r = policy(p)
        self.assertNotIn("secret_room_123", str(r))
        self.assertNotIn("a"*64, str(r))
        self.assertFalse(r["raw_video_uploaded"])


if __name__ == "__main__":
    unittest.main()
