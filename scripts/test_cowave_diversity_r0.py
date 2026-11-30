"""CoWave novelty is a bounded selector, not proof of autonomous sessions."""
from __future__ import annotations
from dataclasses import replace
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from CoWaveDiversityR0 import choose, distance, axes_for, digest, PROFILES

STAMP = '2026-11-09T21:23:40Z'

def fixture():
    return {"schema":"cocivium.frontier-index.r0", "fronts":[
        {"id":fid,"status":"proposed","next_gate":"Verify a source-bound useful receiver effect"}
        for fid in PROFILES]}

class Tests(unittest.TestCase):
    def test_four_waves_have_meaningfully_different_axes(self):
        plan=choose(fixture(), STAMP, limit=4)
        self.assertEqual(len(plan['proposals']),4)
        for a,b in zip(plan['proposals'],plan['proposals'][1:]):
            self.assertGreaterEqual(distance(a['axes'],b['axes']),3)
            self.assertNotEqual(a['front_id'],b['front_id'])
        self.assertEqual(plan['effects_performed'],0)
        self.assertEqual(plan['sessions_drained'],0)

    def test_all_known_fronts_never_silently_dropped(self):
        plan=choose(fixture(),STAMP,limit=len(PROFILES))
        self.assertEqual(set(PROFILES),set(plan['held_fronts'])|{p['front_id'] for p in plan['proposals']})
        self.assertEqual(len(plan['proposals'])+len(plan['held_fronts']),len(PROFILES))

    def test_replay_is_stable_not_falsely_novel(self):
        self.assertEqual(choose(fixture(),STAMP),choose(fixture(),STAMP))

    def test_source_change_moves_source_hash(self):
        obj=fixture();original=choose(obj,STAMP)
        obj['fronts'][0]['next_gate']='Changed recovery test'
        self.assertNotEqual(original['source_sha256'],choose(obj,STAMP)['source_sha256'])

    def test_new_front_preserved_without_profile_claim(self):
        obj=fixture();obj['fronts'].append({'id':'newly-observed-front','status':'proposed','next_gate':'Investigate'})
        plan=choose(obj,STAMP)
        self.assertIn('newly-observed-front',plan['unknown_profile_fronts'])
        self.assertIn('newly-observed-front',plan['held_fronts'])

    def test_new_public_front_profiles_remain_eligible(self):
        newer={'comap-megascroller','colue-outreach','colensmedia-lineage','cobrowser-cocarry'}
        self.assertTrue(newer.issubset(PROFILES))
        plan=choose(fixture(),STAMP,limit=len(PROFILES))
        self.assertTrue(newer.issubset({p['front_id'] for p in plan['proposals']}))

    def test_no_candidate_is_executed_just_by_election(self):
        for proposal in choose(fixture(),STAMP)['proposals']:
            self.assertIsNone(proposal['independent_readproof'])
            self.assertEqual(proposal['external_effect'],'NONE')

    def test_unverified_readproof_in_history_rejected(self):
        p=choose(fixture(),STAMP)['proposals'][0]
        with self.assertRaisesRegex(ValueError,'HOLD_EXTERNAL_READPROOF_UNSUPPORTED'):
            choose(fixture(),STAMP,prior=[{**p,'state':'RECEIVER_EFFECT_VERIFIED'}])

    def test_forged_readproof_string_is_not_accepted(self):
        p=choose(fixture(),STAMP)['proposals'][0]
        with self.assertRaisesRegex(ValueError,'HOLD_EXTERNAL_READPROOF_UNSUPPORTED'):
            choose(fixture(),STAMP,prior=[{**p,'state':'RECEIVER_EFFECT_VERIFIED',
                                        'independent_readproof':'fake:yes'}])

    def test_proposed_history_not_replayed(self):
        first=choose(fixture(),STAMP,limit=1)['proposals'][0]
        later=choose(fixture(),STAMP,limit=1,prior=[first])
        self.assertNotEqual(first['front_id'],later['proposals'][0]['front_id'])

    def test_bogus_axes_cannot_manufacture_difference(self):
        p=choose(fixture(),STAMP)['proposals'][0]
        with self.assertRaisesRegex(ValueError,'HOLD_UNBOUND_WAVE_AXES'):
            choose(fixture(),STAMP,prior=[{**p,'axes':{**p['axes'],'horizon':'invented'}}])

    def test_source_must_be_actual_frontier_schema(self):
        bad=fixture();bad['schema']='invented';
        with self.assertRaisesRegex(ValueError,'HOLD_SOURCE_FRONT_INDEX'):
            choose(bad,STAMP)

    def test_duplicate_front_or_missing_gate_rejected(self):
        bad=fixture();bad['fronts'].append(copy.deepcopy(bad['fronts'][0]));
        with self.assertRaisesRegex(ValueError,'HOLD_DUPLICATE_FRONT'):choose(bad,STAMP)
        bad=fixture();bad['fronts'][0]['next_gate']=''
        with self.assertRaisesRegex(ValueError,'HOLD_UNQUALIFIED_NEXT_GATE'):choose(bad,STAMP)

    def test_invalid_time_and_limit_rejected(self):
        for t in ('2026-11-09T21:23:40-05:00','2026-02-30T12:00:00Z','unknown'):
            with self.subTest(t=t),self.assertRaisesRegex(ValueError,'HOLD_OBSERVATION_TIME'):choose(fixture(),t)
        for n in (True,0,len(PROFILES)+1,-1):
            with self.subTest(n=n),self.assertRaisesRegex(ValueError,'HOLD_WAVE_LIMIT'):choose(fixture(),STAMP,limit=n)

    def test_empty_frontier_and_oversized_history_rejected(self):
        with self.assertRaisesRegex(ValueError,'HOLD_SOURCE_FRONT_SET'):choose({'schema':'cocivium.frontier-index.r0','fronts':[]},STAMP)
        with self.assertRaisesRegex(ValueError,'HOLD_PRIOR_WAVE_HISTORY'):choose(fixture(),STAMP,prior=[{}]*129)

    def test_all_previously_proposed_waves_quiesce(self):
        first=choose(fixture(),STAMP,limit=len(PROFILES))
        second=choose(fixture(),STAMP,limit=len(PROFILES),prior=first['proposals'])
        self.assertEqual(second['state'],'HOLD_NO_ADMISSIBLE_DISTINCT_WAVE')
        self.assertEqual(second['proposals'],[])
        self.assertEqual(len(second['held_fronts']),len(PROFILES))

    def test_read_only_cli_no_clobber(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);source=root/'index.json';out=root/'one.json'
            source.write_text(json.dumps(fixture()))
            call=[sys.executable,str(Path(__file__).with_name('CoWaveDiversityR0.py')),
                  '--index',str(source),'--as-of',STAMP,'--output',str(out)]
            one=subprocess.run(call,capture_output=True,text=True,timeout=8)
            self.assertEqual(one.returncode,0,one.stderr)
            old=out.read_bytes()
            two=subprocess.run(call,capture_output=True,text=True,timeout=8)
            self.assertNotEqual(two.returncode,0)
            self.assertEqual(out.read_bytes(),old)

    def test_method_fingerprints_refuse_equivalence_by_text_only(self):
        p=choose(fixture(),STAMP,limit=1)['proposals'][0]
        self.assertIn('semantic_fingerprint_sha256',p)
        self.assertGreaterEqual(len(p['semantic_fingerprint_sha256']),64)
        self.assertEqual(p['axes'],axes_for(p['front_id']))



class ReentryTests(unittest.TestCase):
    """Previously explored fronts are reconsidered only as explicit proposals."""

    def baseline(self):
        obj = fixture()
        first = choose(obj, STAMP, limit=len(PROFILES))
        self.assertEqual(len(first["proposals"]), len(PROFILES))
        return obj, first

    @staticmethod
    def front(obj, fid):
        return next(f for f in obj["fronts"] if f["id"] == fid)

    def request(self, before, after, fid, kind, *, evidence=None):
        old = next(p for p in before["proposals"] if p["front_id"] == fid)
        return {
            "front_id": fid,
            "prior_proposal_id": old["proposal_id"],
            "prior_source_sha256": before["source_sha256"],
            "current_source_sha256": digest(after),
            "change_kind": kind,
            "evidence_ref": evidence or "sha256:" + "b" * 64,
            "expected_information_gain": "Distinguish an actual changed state from noisy repetition.",
            "counterexample": "A neutral observer measures no improvement after the change.",
        }

    def test_qualified_status_transition_proposes_only(self):
        old, first = self.baseline()
        fid = first["proposals"][-1]["front_id"]  # diversity-near control is allowed
        updated = copy.deepcopy(old)
        self.front(updated, fid)["status"] = "source_committed"
        request = self.request(first, updated, fid, "STATUS_CHANGED")
        candidate = choose(updated, STAMP, limit=3, prior=first["proposals"],
                           reentry_requests=[request])
        self.assertEqual(len(candidate["proposals"]), 1)
        row = candidate["proposals"][0]
        self.assertEqual(row["front_id"], fid)
        self.assertEqual(row["reentry_from_proposal_id"], request["prior_proposal_id"])
        self.assertEqual(row["source_index_sha256"], digest(updated))
        self.assertEqual(row["external_effect"], "NONE")
        self.assertEqual(row["state"], "PROPOSED_ONLY")
        self.assertIsNone(row["independent_readproof"])
        self.assertEqual(candidate["receivers_acknowledged"], 0)
        self.assertEqual(candidate["sessions_drained"], 0)

    def test_changed_gate_needs_explicit_qualified_request(self):
        old, first = self.baseline()
        fid = first["proposals"][0]["front_id"]
        updated = copy.deepcopy(old)
        self.front(updated, fid)["next_gate"] = "Measure new verified receiver effect"
        silent = choose(updated, STAMP, limit=4, prior=first["proposals"])
        self.assertEqual(silent["state"], "HOLD_NO_ADMISSIBLE_DISTINCT_WAVE")
        request = self.request(first, updated, fid, "NEXT_GATE_CHANGED")
        allowed = choose(updated, STAMP, limit=4, prior=first["proposals"],
                         reentry_requests=[request])
        self.assertEqual([p["front_id"] for p in allowed["proposals"]], [fid])
        self.assertEqual(allowed["reentry_proposals"], [fid])

    def test_unchanged_source_never_reenters(self):
        old, first = self.baseline()
        fid = first["proposals"][0]["front_id"]
        req = self.request(first, old, fid, "STATUS_CHANGED")
        with self.assertRaisesRegex(ValueError, "HOLD_REENTRY_CURRENTNESS"):
            choose(old, STAMP, prior=first["proposals"], reentry_requests=[req])

    def test_other_front_change_cannot_fake_target_delta(self):
        old, first = self.baseline()
        fid = first["proposals"][0]["front_id"]
        other = first["proposals"][1]["front_id"]
        updated = copy.deepcopy(old)
        self.front(updated, other)["status"] = "source_committed"
        req = self.request(first, updated, fid, "STATUS_CHANGED")
        with self.assertRaisesRegex(ValueError, "HOLD_REENTRY_NO_MATERIAL_DELTA"):
            choose(updated, STAMP, prior=first["proposals"], reentry_requests=[req])

    def test_cosmetic_gate_rewording_is_not_new_work(self):
        old, first = self.baseline()
        fid = first["proposals"][0]["front_id"]
        updated = copy.deepcopy(old)
        self.front(updated, fid)["next_gate"] = "  VERIFY    A SOURCE-BOUND USEFUL RECEIVER EFFECT   "
        req = self.request(first, updated, fid, "NEXT_GATE_CHANGED")
        with self.assertRaisesRegex(ValueError, "HOLD_REENTRY_NO_MATERIAL_DELTA"):
            choose(updated, STAMP, prior=first["proposals"], reentry_requests=[req])

    def test_stale_source_identity_denied(self):
        old, first = self.baseline()
        fid = first["proposals"][0]["front_id"]
        updated = copy.deepcopy(old)
        self.front(updated, fid)["status"] = "source_committed"
        req = self.request(first, updated, fid, "STATUS_CHANGED")
        req["current_source_sha256"] = "a" * 64
        with self.assertRaisesRegex(ValueError, "HOLD_REENTRY_CURRENTNESS"):
            choose(updated, STAMP, prior=first["proposals"], reentry_requests=[req])

    def test_prior_proposal_id_is_binding_not_a_free_label(self):
        old, first = self.baseline()
        fid = first["proposals"][0]["front_id"]
        updated = copy.deepcopy(old)
        self.front(updated, fid)["status"] = "source_committed"
        req = self.request(first, updated, fid, "STATUS_CHANGED")
        req["prior_proposal_id"] = "fake-other-work"
        with self.assertRaisesRegex(ValueError, "HOLD_REENTRY_HISTORY_BINDING"):
            choose(updated, STAMP, prior=first["proposals"], reentry_requests=[req])

    def test_legacy_unbound_history_cannot_gain_new_authority(self):
        old, first = self.baseline()
        fid = first["proposals"][0]["front_id"]
        updated = copy.deepcopy(old)
        self.front(updated, fid)["status"] = "source_committed"
        req = self.request(first, updated, fid, "STATUS_CHANGED")
        legacy = [dict(p) for p in first["proposals"]]
        for row in legacy:
            row.pop("source_index_sha256", None)
        with self.assertRaisesRegex(ValueError, "HOLD_REENTRY_HISTORY_UNBOUND"):
            choose(updated, STAMP, prior=legacy, reentry_requests=[req])

    def test_source_blob_change_requires_exact_current_blob_pointer(self):
        old, first = self.baseline()
        fid = first["proposals"][0]["front_id"]
        self.front(old, fid)["wave_profile"] = {"source_blob_sha1": "a" * 40}
        base = choose(old, STAMP, limit=len(PROFILES))
        updated = copy.deepcopy(old)
        self.front(updated, fid)["wave_profile"]["source_blob_sha1"] = "b" * 40
        req = self.request(base, updated, fid, "SOURCE_PIN_CHANGED",
                           evidence="gitblob:" + "b" * 40)
        plan = choose(updated, STAMP, prior=base["proposals"],
                      reentry_requests=[req])
        self.assertEqual(plan["reentry_proposals"], [fid])
        req["evidence_ref"] = "gitblob:" + "c" * 40
        with self.assertRaisesRegex(ValueError, "HOLD_REENTRY_PIN_EVIDENCE_MISMATCH"):
            choose(updated, STAMP, prior=base["proposals"], reentry_requests=[req])

    def test_unknown_front_and_duplicate_request_hold(self):
        old, first = self.baseline()
        fid = first["proposals"][0]["front_id"]
        updated = copy.deepcopy(old)
        self.front(updated, fid)["status"] = "source_committed"
        req = self.request(first, updated, fid, "STATUS_CHANGED")
        with self.assertRaisesRegex(ValueError, "HOLD_DUPLICATE_REENTRY"):
            choose(updated, STAMP, prior=first["proposals"],
                   reentry_requests=[req, dict(req)])
        fake = dict(req, front_id="nonexistent-unknown-front")
        with self.assertRaisesRegex(ValueError, "HOLD_REENTRY_FRONT"):
            choose(updated, STAMP, prior=first["proposals"],
                   reentry_requests=[fake])

    def test_invalid_evidence_or_unfalsifiable_fitness_holds(self):
        old, first = self.baseline()
        fid = first["proposals"][0]["front_id"]
        updated = copy.deepcopy(old)
        self.front(updated, fid)["status"] = "source_committed"
        req = self.request(first, updated, fid, "STATUS_CHANGED")
        req["evidence_ref"] = "personal-claim"
        with self.assertRaisesRegex(ValueError, "HOLD_REENTRY_EVIDENCE_REF"):
            choose(updated, STAMP, prior=first["proposals"], reentry_requests=[req])
        req = self.request(first, updated, fid, "STATUS_CHANGED")
        req["counterexample"] = "none"
        with self.assertRaisesRegex(ValueError, "HOLD_REENTRY_FITNESS_CLAIM"):
            choose(updated, STAMP, prior=first["proposals"], reentry_requests=[req])

    def test_next_cycle_requires_another_real_change(self):
        old, first = self.baseline()
        fid = first["proposals"][0]["front_id"]
        updated = copy.deepcopy(old)
        self.front(updated, fid)["status"] = "source_committed"
        req = self.request(first, updated, fid, "STATUS_CHANGED")
        second = choose(updated, STAMP, limit=1, prior=first["proposals"],
                        reentry_requests=[req])
        history = first["proposals"] + second["proposals"]
        quiet = choose(updated, STAMP, limit=1, prior=history)
        self.assertEqual(quiet["state"], "HOLD_NO_ADMISSIBLE_DISTINCT_WAVE")
        improved = copy.deepcopy(updated)
        self.front(improved, fid)["next_gate"] = "Run independent receiver challenge after source change"
        third_req = self.request(second, improved, fid, "NEXT_GATE_CHANGED")
        third = choose(improved, STAMP, limit=1, prior=history,
                       reentry_requests=[third_req])
        self.assertEqual(third["reentry_proposals"], [fid])
        self.assertEqual(third["proposals"][0]["external_effect"], "NONE")

    def test_reentry_does_not_change_public_approval_scope(self):
        old, first = self.baseline()
        fid = first["proposals"][0]["front_id"]
        updated = copy.deepcopy(old)
        self.front(updated, fid)["status"] = "source_committed"
        req = self.request(first, updated, fid, "STATUS_CHANGED",
                           evidence="receipt:synthetic-public-source-only")
        plan = choose(updated, STAMP, prior=first["proposals"],
                      reentry_requests=[req])
        self.assertFalse(plan["single_actuator_elected"])
        self.assertEqual(plan["effects_performed"], 0)
        self.assertEqual(plan["receivers_acknowledged"], 0)
        self.assertIsNone(plan["proposals"][0]["independent_readproof"])
        self.assertEqual(plan["proposals"][0]["reentry_evidence_ref_asserted"],
                         "receipt:synthetic-public-source-only")


    def test_cli_reentry_is_bounded_read_only_and_no_clobber(self):
        old, first = self.baseline()
        fid = first["proposals"][0]["front_id"]
        updated = copy.deepcopy(old)
        self.front(updated, fid)["status"] = "source_committed"
        request = self.request(first, updated, fid, "STATUS_CHANGED")
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            source = folder/"index.json"
            history = folder/"previous.json"
            changes = folder/"reentries.json"
            output = folder/"plan.json"
            source.write_text(json.dumps(updated), encoding="utf-8")
            history.write_text(json.dumps(first), encoding="utf-8")
            changes.write_text(json.dumps([request]), encoding="utf-8")
            cmd = [sys.executable, str(Path(__file__).with_name("CoWaveDiversityR0.py")),
                   "--index", str(source), "--as-of", STAMP,
                   "--prior", str(history), "--reentry-requests", str(changes),
                   "--output", str(output)]
            first_run = subprocess.run(cmd, capture_output=True, text=True, timeout=8)
            self.assertEqual(first_run.returncode, 0, first_run.stderr)
            actual = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(actual["reentry_proposals"], [fid])
            self.assertEqual(actual["effects_performed"], 0)
            before = output.read_bytes()
            repeat = subprocess.run(cmd, capture_output=True, text=True, timeout=8)
            self.assertNotEqual(repeat.returncode, 0)
            self.assertEqual(output.read_bytes(), before)

    def test_cli_rejects_wrong_typed_prior(self):
        old, first = self.baseline()
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            source = folder/"index.json"
            prior = folder/"prior.json"
            output = folder/"candidate.json"
            source.write_text(json.dumps(old), encoding="utf-8")
            prior.write_text(json.dumps({"schema":"INVENTED",
                                         "proposals":first["proposals"]}),encoding="utf-8")
            cmd = [sys.executable,str(Path(__file__).with_name("CoWaveDiversityR0.py")),
                   "--index",str(source),"--as-of",STAMP,
                   "--prior",str(prior),"--output",str(output)]
            proc = subprocess.run(cmd,capture_output=True,text=True,timeout=8)
            self.assertNotEqual(proc.returncode,0)
            self.assertIn("HOLD_PRIOR_PLAN_SCHEMA",proc.stderr)
            self.assertFalse(output.exists())

    def test_old_source_identity_cannot_be_relabelled(self):
        old, first = self.baseline()
        prior = [dict(row) for row in first["proposals"]]
        prior[0]["source_index_sha256"] = "c"*64
        with self.assertRaisesRegex(ValueError, "HOLD_PRIOR_SOURCE_IDENTITY"):
            choose(old, STAMP, prior=prior)


if __name__=='__main__':unittest.main(verbosity=2)
