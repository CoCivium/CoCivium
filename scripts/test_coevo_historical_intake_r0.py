"""Regression tests for exact historical CoEvo intake classification.

No provider, filesystem mutation, send, scheduler or runtime authority.
Historical source is byte-read only; absence/tampering must HOLD.
"""
from __future__ import annotations

import copy
import json
import unittest

from scripts import validate_coevo_convergence_r0 as v


class HistoricalSourceClassificationR0(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.intake = v.load(v.INTAKE)
        cls.legacy, errors = v.historical_classification_map(cls.intake)
        if errors:
            raise AssertionError(errors)
        cls.name = "ai/evolution-deltas/2026-10-25/coevo-standing-authorization-unblock-r2.json"
        cls.path = v.ROOT / cls.name
        cls.raw = cls.path.read_bytes()
        cls.obj = json.loads(cls.raw)
        cls.entry = cls.legacy[cls.name]
        cls.union = v.load(v.UNION)

    def check(self, raw=None, obj=None, entry=None, name=None):
        return v.validate_historical_source(
            name if name is not None else self.name,
            raw if raw is not None else self.raw,
            obj if obj is not None else self.obj,
            entry if entry is not None else self.entry,
        )

    def test_exact_historical_witness_is_qualified(self):
        self.assertEqual(self.check(), [])

    def test_original_bytes_match_pinned_git_blob(self):
        self.assertEqual(v.git_blob_sha1(self.raw), self.entry["git_blob_sha1"])
        self.assertEqual(v.git_blob_sha1(self.raw), "d6ecc3d8aef324c7777b5a41d6505eceaece87b7")

    def test_classification_not_upcast_to_coevo_delta(self):
        self.assertTrue(v.validate_instance(self.union, self.obj))
        self.assertEqual(self.entry["source_class"], v.HISTORICAL_SOURCE_CLASS)

    def test_newline_bytes_change_cannot_sneak_through(self):
        self.assertIn("LEGACY_SOURCE_BLOB_DRIFT", self.check(raw=self.raw + b"\n"))

    def test_semantic_change_without_pin_change_holds(self):
        modified = self.raw.replace(
            b"UNPROVEN_WITHOUT_RECEIVER_PATH", b"PROVEN_WITHOUT_RECEIVER_PATH"
        )
        self.assertNotEqual(modified, self.raw)
        self.assertIn("LEGACY_SOURCE_BLOB_DRIFT", self.check(raw=modified))

    def test_wrong_path_cannot_claim_witness(self):
        self.assertIn("LEGACY_SOURCE_PATH_MISMATCH", self.check(name=self.name + ".other"))

    def test_wrong_delta_identity_holds(self):
        obj = copy.deepcopy(self.obj)
        obj["delta_id"] = "impostor"
        self.assertIn("LEGACY_SOURCE_FIELD_MISMATCH:delta_id", self.check(obj=obj))

    def test_no_new_legacy_type_without_review(self):
        entry = dict(self.entry, source_class="UNBOUNDED_IGNORED_JSON")
        self.assertIn("LEGACY_SOURCE_CLASS_UNQUALIFIED", self.check(entry=entry))

    def test_cannot_weaken_legacy_authority_ceiling(self):
        entry = dict(self.entry, effect_ceiling="RUNTIME_AUTHORIZED")
        self.assertIn("LEGACY_CLASSIFICATION_AUTHORITY_DRIFT", self.check(entry=entry))

    def test_metadata_cannot_drop_nonclaims(self):
        entry = dict(self.entry, nonclaims=["ONLY_THAT_IT_IS_OLD"])
        self.assertIn("LEGACY_CLASSIFICATION_NONCLAIMS_MISSING", self.check(entry=entry))

    def test_extra_policy_keys_fail(self):
        entry = dict(self.entry, allow_anything=True)
        self.assertIn("LEGACY_METADATA_FIELDS_DRIFT", self.check(entry=entry))

    def test_duplicate_manifest_entry_is_rejected(self):
        policy = copy.deepcopy(self.intake)
        policy["historical_source_classifications"].append(copy.deepcopy(self.entry))
        _, errors = v.historical_classification_map(policy)
        self.assertTrue(any(e.startswith("HISTORICAL_CLASSIFICATION_DUPLICATE:") for e in errors))

    def test_traversal_path_in_manifest_is_rejected(self):
        policy = copy.deepcopy(self.intake)
        policy["historical_source_classifications"][0]["path"] = "ai/evolution-deltas/../creds.json"
        _, errors = v.historical_classification_map(policy)
        self.assertIn("HISTORICAL_CLASSIFICATION_UNSAFE_PATH", errors)

    def test_unlisted_untyped_object_remains_invalid(self):
        self.assertNotIn("ai/evolution-deltas/2026-10-25/unaudited.json", self.legacy)
        self.assertTrue(v.validate_instance(self.union, self.obj))

    def test_typed_intake_candidate_remains_strictly_validated(self):
        typed = v.load(v.ROOT / "ai/evolution-deltas/2026-11-30/coevo-metaselection-learns-from-workflow-r0.json")
        self.assertEqual(v.validate_instance(self.union, typed), [])
        broken = dict(typed)
        broken.pop("next_receiver")
        self.assertIn("REQUIRED:next_receiver", v.validate_instance(self.union, broken))

    def test_masquerading_as_typed_delta_is_rejected(self):
        obj = dict(self.obj, session_id="coerced", mutation_class="PROPOSE")
        self.assertIn("LEGACY_MASQUERADES_AS_TYPED_DELTA", self.check(obj=obj))


    def test_approved_witness_registry_has_one_exact_entry(self):
        self.assertEqual(
            set(v.QUALIFIED_HISTORICAL_WITNESSES),
            {self.name},
        )
        self.assertEqual(
            v.QUALIFIED_HISTORICAL_WITNESSES[self.name]["git_blob_sha1"],
            "d6ecc3d8aef324c7777b5a41d6505eceaece87b7",
        )

    def test_second_waiver_in_policy_cannot_extend_reviewed_allowlist(self):
        policy = copy.deepcopy(self.intake)
        new_entry = copy.deepcopy(self.entry)
        new_entry["path"] = "ai/evolution-deltas/2026-11-30/untyped-new-object.json"
        policy["historical_source_classifications"].append(new_entry)
        _, errors = v.historical_classification_map(policy)
        self.assertIn("HISTORICAL_CLASSIFICATION_APPROVED_SET_MISMATCH", errors)
        self.assertTrue(any(
            e.startswith("HISTORICAL_CLASSIFICATION_UNAPPROVED_SOURCE:")
            for e in errors
        ))

    def test_cannot_rename_legacy_path_even_with_same_pin(self):
        policy = copy.deepcopy(self.intake)
        policy["historical_source_classifications"][0]["path"] = (
            "ai/evolution-deltas/2026-10-25/untyped-renamed.json"
        )
        _, errors = v.historical_classification_map(policy)
        self.assertIn("HISTORICAL_CLASSIFICATION_APPROVED_SET_MISMATCH", errors)

    def test_repin_of_changed_source_cannot_qualify_itself(self):
        tampered = self.raw.replace(
            b"UNPROVEN_WITHOUT_RECEIVER_PATH", b"PROVEN_WITHOUT_RECEIVER_PATH"
        )
        self.assertNotEqual(tampered, self.raw)
        updated_entry = copy.deepcopy(self.entry)
        updated_entry["git_blob_sha1"] = v.git_blob_sha1(tampered)
        # A mutable manifest and its changed content cannot self-declare historical truth.
        self.assertIn(
            "LEGACY_SOURCE_FIXED_ANCHOR_DRIFT:git_blob_sha1",
            self.check(raw=tampered, entry=updated_entry),
        )

    def test_policy_repin_without_original_bytes_fails_mapping(self):
        policy = copy.deepcopy(self.intake)
        policy["historical_source_classifications"][0]["git_blob_sha1"] = "0" * 40
        _, errors = v.historical_classification_map(policy)
        self.assertTrue(any(
            e.endswith(":git_blob_sha1")
            for e in errors
        ))

    def test_removed_declaration_must_not_silently_drop_history(self):
        policy = copy.deepcopy(self.intake)
        policy["historical_source_classifications"] = []
        _, errors = v.historical_classification_map(policy)
        self.assertIn("HISTORICAL_CLASSIFICATION_APPROVED_SET_MISMATCH", errors)


if __name__ == "__main__":
    unittest.main(verbosity=2)
