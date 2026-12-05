"""Source-bound, offline CoEvo metaselection *shadow comparison* R0.

This is a counterfactual policy fixture, not a service or claimed historical
experiment.  It never executes work, changes authority, contacts recipients,
or imputes values to missing receiver evidence.
"""
from __future__ import annotations

import copy
import json
import re
import unittest
from pathlib import Path

FIXTURE = Path(__file__).with_name("replay_input.json")
SHA = re.compile(r"[0-9a-f]{40}")
CANDIDATE = "candidate"
ROLES = {CANDIDATE, "dependency", "composition"}


def compare(fixture: dict) -> dict:
    if fixture.get("schema") != "CoCivium.CoEvoMetaSelectionReplay.R0.candidate":
        raise ValueError("HOLD_COMPARISON_SCHEMA")
    inputs = fixture.get("inputs")
    if not isinstance(inputs, list) or not inputs:
        raise ValueError("HOLD_EMPTY_COMPARISON")
    if not isinstance(fixture.get("work_id"), str) or not fixture.get("collision_domain"):
        raise ValueError("HOLD_NO_WORK_OR_COLLISION")
    if fixture.get("strategy_b") != "SOURCE_AWARE_ELECT_ONE_INTEGRATION_OWNER_KEEP_ALL_DONORS_AND_DEPENDENCIES":
        raise ValueError("HOLD_UNKNOWN_STRATEGY")
    ids = [x.get("id") for x in inputs if isinstance(x, dict)]
    if len(ids) != len(inputs) or len(set(ids)) != len(ids):
        raise ValueError("HOLD_SOURCE_ID_COLLISION")
    for x in inputs:
        if (
            x.get("role") not in ROLES or
            not isinstance(x.get("source_ref"), str) or
            not x["source_ref"].startswith("https://github.com/CoCivium/CoCivium/pull/") or
            not (SHA.fullmatch(x.get("source_blob") or "") or SHA.fullmatch(x.get("source_commit") or "")) or
            x.get("permitted_effects") != "NONE"
        ):
            raise ValueError("HOLD_SOURCE_OR_AUTHORITY")
    owners = [x for x in inputs if x["role"] == CANDIDATE and x.get("integration_fit") == "EXISTING_OWNER_INTEGRATION"]
    if len(owners) != 1:
        raise ValueError("HOLD_OWNER_ELECTION_COLLISION")
    owner = owners[0]
    if owner.get("independent_ci") != "SOURCE_SCOPED_PASS":
        raise ValueError("HOLD_OWNER_SOURCE_CI_UNKNOWN")
    donor_ids = sorted(x["id"] for x in inputs if x["role"] == CANDIDATE and x["id"] != owner["id"])
    deps = sorted(x["id"] for x in inputs if x["role"] == "dependency")
    proofs = sorted(x["id"] for x in inputs if x["role"] == "composition")
    if not deps or not proofs or not all(x.get("actions_run") for x in inputs if x["role"] == "composition"):
        raise ValueError("HOLD_INCOMPLETE_SOURCE_COMPOSITION")
    if "real_receiver_value" not in fixture.get("unknown_metrics", []):
        raise ValueError("HOLD_RECEIVER_VALUE_PREMATURE")
    baseline = sorted(x["id"] for x in inputs if x["role"] == CANDIDATE)
    return {
        "status": "PASS_SYNTHETIC_SHADOW_COMPARISON__HOLD_ACTUAL_VALUE",
        "work_id": fixture["work_id"],
        "baseline_candidate_implementation_reviews": baseline,
        "baseline_candidate_count": len(baseline),
        "elected_implementation_review_owner": owner["id"],
        "candidate_active_review_count": 1,
        "unique_donors_preserved": donor_ids,
        "dependencies_preserved": deps,
        "composition_proofs_preserved": proofs,
        "hypothetical_overlapping_review_paths_consolidated": len(baseline) - 1,
        "actual_runtime_services_created": 0,
        "receiver_value": None,
        "human_time_saved": None,
        "no_effect": True,
        "decision_class": "PROPOSE_REVIEW_ONLY",
        "nonclaims": fixture["nonclaims"],
    }


class ShadowComparisonR0(unittest.TestCase):
    def setUp(self):
        self.obj = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_frozen_replay_path(self):
        r = compare(self.obj)
        self.assertEqual(r["baseline_candidate_count"], 3)
        self.assertEqual(r["candidate_active_review_count"], 1)
        self.assertEqual(r["hypothetical_overlapping_review_paths_consolidated"], 2)

    def test_existing_owner_selected_and_donors_preserved(self):
        r = compare(self.obj)
        self.assertEqual(r["elected_implementation_review_owner"], "PR512")
        self.assertEqual(r["unique_donors_preserved"], ["PR510", "PR511"])
        self.assertEqual(r["dependencies_preserved"], ["PR514"])
        self.assertEqual(r["composition_proofs_preserved"], ["PR515"])

    def test_missing_actual_value_never_called_zero(self):
        r = compare(self.obj)
        self.assertIsNone(r["receiver_value"])
        self.assertIsNone(r["human_time_saved"])
        self.assertIn("HOLD_ACTUAL_VALUE", r["status"])

    def test_no_send_or_service_spawn(self):
        r = compare(self.obj)
        self.assertTrue(r["no_effect"])
        self.assertEqual(r["actual_runtime_services_created"], 0)

    def test_unpinned_candidate_holds(self):
        x = copy.deepcopy(self.obj)
        x["inputs"][0].pop("source_blob")
        with self.assertRaisesRegex(ValueError, "HOLD_SOURCE_OR_AUTHORITY"):
            compare(x)

    def test_duplicate_id_holds(self):
        x = copy.deepcopy(self.obj)
        x["inputs"][1]["id"] = "PR510"
        with self.assertRaisesRegex(ValueError, "HOLD_SOURCE_ID_COLLISION"):
            compare(x)

    def test_second_elected_writer_holds(self):
        x = copy.deepcopy(self.obj)
        x["inputs"][0]["integration_fit"] = "EXISTING_OWNER_INTEGRATION"
        with self.assertRaisesRegex(ValueError, "HOLD_OWNER_ELECTION_COLLISION"):
            compare(x)

    def test_no_valid_integration_owner_holds(self):
        x = copy.deepcopy(self.obj)
        x["inputs"][2]["integration_fit"] = "STANDALONE"
        with self.assertRaisesRegex(ValueError, "HOLD_OWNER_ELECTION_COLLISION"):
            compare(x)

    def test_unverified_owner_ci_holds(self):
        x = copy.deepcopy(self.obj)
        x["inputs"][2]["independent_ci"] = "CLAIMED_PASS"
        with self.assertRaisesRegex(ValueError, "HOLD_OWNER_SOURCE_CI_UNKNOWN"):
            compare(x)

    def test_authority_inflation_holds(self):
        x = copy.deepcopy(self.obj)
        x["inputs"][0]["permitted_effects"] = "PUBLIC_OUTREACH"
        with self.assertRaisesRegex(ValueError, "HOLD_SOURCE_OR_AUTHORITY"):
            compare(x)

    def test_missing_composition_proof_holds(self):
        x = copy.deepcopy(self.obj)
        x["inputs"][4].pop("actions_run")
        with self.assertRaisesRegex(ValueError, "HOLD_INCOMPLETE_SOURCE_COMPOSITION"):
            compare(x)

    def test_unknown_receiver_metric_cannot_disappear(self):
        x = copy.deepcopy(self.obj)
        x["unknown_metrics"].remove("real_receiver_value")
        with self.assertRaisesRegex(ValueError, "HOLD_RECEIVER_VALUE_PREMATURE"):
            compare(x)

    def test_unrecognized_strategy_holds(self):
        x = copy.deepcopy(self.obj)
        x["strategy_b"] = "EVERYTHING_PERMITTED"
        with self.assertRaisesRegex(ValueError, "HOLD_UNKNOWN_STRATEGY"):
            compare(x)

    def test_missing_collision_domain_holds(self):
        x = copy.deepcopy(self.obj)
        x["collision_domain"] = ""
        with self.assertRaisesRegex(ValueError, "HOLD_NO_WORK_OR_COLLISION"):
            compare(x)

    def test_deterministic_output(self):
        self.assertEqual(compare(self.obj), compare(json.loads(json.dumps(self.obj))))


if __name__ == "__main__":
    print(json.dumps(compare(json.loads(FIXTURE.read_text(encoding="utf-8"))), indent=2))
    unittest.main(verbosity=2)
