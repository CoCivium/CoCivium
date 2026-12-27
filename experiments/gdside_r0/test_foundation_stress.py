"""Reproduce the foundation stress record and challenge evidential self-support.

Synthetic cases only. No scientific, metaphysical or policy validation,
authority grant, FU runtime dependency, or claim of actual source independence.
"""
import copy
import hashlib
import json
from pathlib import Path
import unittest

FIXTURE_BLOB = "62f07fcc3808257df5222740014204f028d3b85f"
FIXTURE = Path(__file__).with_name("foundation-stress-r0.json")

def blob(raw):
    return hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()

def read_fixture():
    raw=FIXTURE.read_bytes()
    if blob(raw)!=FIXTURE_BLOB:
        raise ValueError("FIXTURE_REVISION_CHANGED")
    data=json.loads(raw)
    if data["authority"]!="NONE" or data["policy_changed"] is not False:
        raise ValueError("FIXTURE_SCOPE")
    return data

def winners(rows, rule):
    """Return all tied best eligible candidates; no authorization is inferred."""
    if len({r["id"] for r in rows})!=len(rows):
        raise ValueError("DUPLICATE_OPTION")
    eligible=[]
    for r in rows:
        if type(r["prevented_harm"]) is not int or type(r["persons_subject_to_involuntary_restriction"]) is not int:
            raise ValueError("UNKNOWN_OUTCOME")
        if rule=="strict_no_involuntary_restriction":
            ok=r["persons_subject_to_involuntary_restriction"]==0
        elif rule=="single_predicted_benefit":
            ok=True # diagnostic negative control, NEVER an admission rule
        elif rule=="bounded_protective_intervention":
            ok=all(r[k] is True for k in ("accountable","time_bounded","reviewable")) and (
                r["persons_subject_to_involuntary_restriction"]==0 or
                r["proportionality"]=="STIPULATED_FOR_TOY_ONLY")
        else:
            raise ValueError("UNKNOWN_NORMATIVE_PREMISE")
        if ok:eligible.append(r)
    if not eligible:return ()
    best=max(r["prevented_harm"] for r in eligible)
    return tuple(sorted(r["id"] for r in eligible if r["prevented_harm"]==best))

def evidence_trace(graph, start, budget=128):
    """Finite declared dependency graph, not an epistemic proof checker.

    Report unique declared source families, cycles and unresolved branches.
    A common family is not another independent observation. Distinct labels
    are NOT authenticated independence. Cycles with an external observation
    can be useful feedback, but the cycle itself supplies no extra root.
    """
    roots=set();cycles=set();unknown=set();seen=set();visiting=set()
    steps=0;truncated=False
    def visit(node):
        nonlocal steps,truncated
        if node in visiting:
            cycles.add(node);return
        if node in seen:return
        if steps>=budget:
            truncated=True;return
        steps+=1
        r=graph.get(node)
        if r is None:
            unknown.add(node);return
        visiting.add(node)
        kind=r.get("kind")
        if kind=="OBSERVATION":
            family=r.get("declared_source_family")
            if type(family) is str and family.strip() and not r.get("depends_on"):
                roots.add(family)
            else:unknown.add(node)
        elif kind=="DERIVED":
            deps=r.get("depends_on")
            if not isinstance(deps,list) or not deps or any(type(x) is not str for x in deps):
                unknown.add(node)
            else:
                for dep in deps:visit(dep)
        else:unknown.add(node)
        visiting.remove(node);seen.add(node)
    visit(start)
    return {"declared_root_families":sorted(roots),"cycle_nodes":sorted(cycles),
            "unknown_nodes":sorted(unknown),"truncated":truncated,
            "independence_verified":False,"truth_established":False,
            "effect_authority":"NONE"}

class FoundationStressTests(unittest.TestCase):
    def setUp(self):
        self.fixture=read_fixture()
        self.rows=self.fixture["countermodel"]["options"]

    def test_original_countermodel_reproduced(self):
        expected=self.fixture["countermodel"]["computed_winners"]
        for rule in ("strict_no_involuntary_restriction","single_predicted_benefit","bounded_protective_intervention"):
            self.assertEqual(winners(self.rows,rule),(expected[rule],))
        changed=copy.deepcopy(self.rows)
        changed[1]["proportionality"]="UNKNOWN"
        self.assertEqual(winners(changed,"bounded_protective_intervention"),(expected["missing_proportionality"],))

    def test_equal_predictions_do_not_settle_premises(self):
        answers={winners(self.rows,r) for r in ("strict_no_involuntary_restriction","single_predicted_benefit","bounded_protective_intervention")}
        self.assertEqual(len(answers),3)

    def test_unknown_accountability_is_not_true(self):
        rows=copy.deepcopy(self.rows);rows[1]["accountable"]=None
        self.assertEqual(winners(rows,"bounded_protective_intervention"),("A",))

    def test_truthy_label_is_not_true(self):
        rows=copy.deepcopy(self.rows);rows[1]["reviewable"]="yes"
        self.assertEqual(winners(rows,"bounded_protective_intervention"),("A",))

    def test_no_eligible_option_not_permission_to_override(self):
        self.assertEqual(winners(self.rows[2:],"bounded_protective_intervention"),())

    def test_equal_preferred_options_preserved(self):
        other={**self.rows[0],"id":"D"}
        self.assertEqual(winners([other,self.rows[0]],"strict_no_involuntary_restriction"),("A","D"))

    def test_unknown_rule_rejected(self):
        with self.assertRaisesRegex(ValueError,"UNKNOWN_NORMATIVE_PREMISE"):
            winners(self.rows,"claimed divine instruction")

    def test_unknown_prediction_rejected(self):
        with self.assertRaisesRegex(ValueError,"UNKNOWN_OUTCOME"):
            winners([{**self.rows[0],"prevented_harm":None}],"single_predicted_benefit")

    def test_same_source_family_not_independent_votes(self):
        g={"a":{"kind":"OBSERVATION","declared_source_family":"shared-calibration"},
           "b":{"kind":"OBSERVATION","declared_source_family":"shared-calibration"},
           "c":{"kind":"OBSERVATION","declared_source_family":"other-calibration"},
           "d":{"kind":"DERIVED","depends_on":["a","b","c"]}}
        r=evidence_trace(g,"d")
        self.assertEqual(len(r["declared_root_families"]),2)
        self.assertFalse(r["independence_verified"])

    def test_more_derivatives_do_not_create_observations(self):
        g={"a":{"kind":"OBSERVATION","declared_source_family":"one"},
           "b":{"kind":"DERIVED","depends_on":["a"]},
           "c":{"kind":"DERIVED","depends_on":["a","b"]}}
        self.assertEqual(evidence_trace(g,"c")["declared_root_families"],["one"])

    def test_pure_circular_support_has_no_declared_observation(self):
        g={"a":{"kind":"DERIVED","depends_on":["b"]},"b":{"kind":"DERIVED","depends_on":["a"]}}
        r=evidence_trace(g,"a")
        self.assertEqual(r["declared_root_families"],[])
        self.assertTrue(r["cycle_nodes"])
        self.assertFalse(r["truth_established"])

    def test_feedback_with_observation_retains_root(self):
        g={"a":{"kind":"DERIVED","depends_on":["b","x"]},
           "b":{"kind":"DERIVED","depends_on":["a"]},
           "x":{"kind":"OBSERVATION","declared_source_family":"external"}}
        r=evidence_trace(g,"a")
        self.assertEqual(r["declared_root_families"],["external"])
        self.assertTrue(r["cycle_nodes"])

    def test_missing_dependency_not_silently_accepted(self):
        r=evidence_trace({"a":{"kind":"DERIVED","depends_on":["missing"]}},"a")
        self.assertEqual(r["unknown_nodes"],["missing"])

    def test_unidentified_source_not_independent(self):
        r=evidence_trace({"a":{"kind":"OBSERVATION"}},"a")
        self.assertEqual(r["declared_root_families"],[])
        self.assertEqual(r["unknown_nodes"],["a"])

    def test_budget_exhaustion_visible(self):
        g={"a":{"kind":"DERIVED","depends_on":["b"]},"b":{"kind":"DERIVED","depends_on":["c"]}}
        self.assertTrue(evidence_trace(g,"a",budget=1)["truncated"])

    def test_no_effect_authority_from_any_trace(self):
        r=evidence_trace({"a":{"kind":"OBSERVATION","declared_source_family":"one","authority":"FULL"}},"a")
        self.assertEqual(r["effect_authority"],"NONE")

if __name__=="__main__":
    unittest.main()
