#!/usr/bin/env python3
"""W10 J3 tests: CoLanding R0 envelope validator + envelope fan-in."""
import copy
import os
import random
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import envelope as E  # noqa: E402
import fanin  # noqa: E402
import fixture_repo  # noqa: E402

C1 = "44fc442cecef66699fa16b789a869733a978c60e"
C2 = "fcc430573e71c96ee9bd404693d56801dea2b39b"
REV = "aba8021ba22307dd9f79829eab30d21551152fed8ca29bc65fc9e649ac3dc6c1"
R = "fixture://w10"


def env(**kw):
    base = {
        "schema_version": E.SCHEMA_VERSION, "worker_id": "W03",
        "session_instance_id": "s-w03-a", "cycle_id": "c1", "job_id": "j2",
        "attempt_id": "a1", "object_id": "obj-review-md", "kind": "work",
        "input_refs": [{"uri": "%s@%s:src/input.md" % (R, C2), "sha256_or_commit": C2}],
        "output_refs": [{"uri": "%s@%s:out/review.md" % (R, C2), "sha256_or_commit": REV}],
        "dependency_ids": [], "produced_utc": "2026-11-18T18:00:00Z",
        "claimed_actor": "W03", "evidence": [], "tests": ["unit:ok"],
        "disposition": "ACCEPT", "authority_ref_or_null": None, "reviewer_ids": [],
        "collision_scope": "copolitic/reading-room", "successor_job_ids": ["j3"],
        "hold_reason_or_null": None, "privacy_class": "internal",
    }
    base.update(kw)
    return E.seal(base)


def review(actor, session, evidence_uri, **kw):
    wid = actor if E.WORKER_ID.match(actor) else "W09"
    return env(worker_id=wid, claimed_actor=actor, session_instance_id=session,
               kind="review", object_id="rev-%s-%s" % (actor, session),
               evidence=[{"type": "readback", "uri": evidence_uri, "hash": REV}], **kw)


class EnvelopeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="w10env_")
        cls.repo = os.path.join(cls.tmp, "repo")
        fixture_repo.build(cls.repo)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def res(self):
        return fanin.Resolver({R: self.repo}, cache_dir=os.path.join(self.tmp, "c"),
                              offline=True)

    def v(self, e, reader="W10"):
        return E.validate(e, self.res(), reader)

    def fan(self, envs):
        return E.envelope_fanin([("e#%d" % i, x) for i, x in enumerate(envs)], self.res())

    # --- validator -------------------------------------------------------
    def test_valid_sealed_envelope_is_hash_verified_by_reader(self):
        rep = self.v(env())
        self.assertTrue(rep["valid"], rep["errors"])
        self.assertEqual(rep["supported_state"], "HASH_VERIFIED")

    def test_tamper_after_seal_detected(self):
        e = env()
        e["disposition"] = "INTEGRATED"
        rep = self.v(e)
        self.assertIn("ENVELOPE_SHA256_MISMATCH", rep["errors"])

    def test_missing_fields_and_bad_worker(self):
        e = env(worker_id="W11")
        del e["privacy_class"]
        rep = self.v(e)
        self.assertFalse(rep["valid"])
        self.assertIn("WORKER_ID_NOT_W01_W10", rep["errors"])
        self.assertTrue(any(x.startswith("MISSING_FIELDS:privacy_class") for x in rep["errors"]))

    def test_self_asserted_landing_is_prepared_at_most(self):
        e = env(disposition="LANDED",
                output_refs=[{"uri": "https://github.com/CoCivium/CoCivium@%s:out/x.md" % C2,
                              "sha256_or_commit": REV}])
        rep = self.v(e)  # offline: remote not read back
        self.assertEqual(rep["supported_state"], "PREPARED")
        self.assertIn("OVERCLAIM:LANDED>PREPARED", rep["flags"])

    def test_receiver_readback_never_granted_from_text(self):
        e = env(disposition="RECEIVER_READBACK",
                evidence=[{"type": "receiver_readback", "uri": "vault://x", "hash": REV}])
        rep = self.v(e)
        self.assertEqual(rep["supported_state"], "HASH_VERIFIED")
        self.assertIn("OVERCLAIM:RECEIVER_READBACK>HASH_VERIFIED", rep["flags"])

    def test_commit_only_ref_is_source_visible(self):
        e = env(output_refs=[{"uri": "%s@%s:out/review.md" % (R, C2), "sha256_or_commit": C2}])
        self.assertEqual(self.v(e)["supported_state"], "SOURCE_VISIBLE")
        bad = env(output_refs=[{"uri": "%s@%s:out/review.md" % (R, C2), "sha256_or_commit": C1}])
        self.assertEqual(self.v(bad)["supported_state"], "PREPARED")

    def test_reader_cannot_verify_own_output(self):
        rep = self.v(env(worker_id="W10", claimed_actor="W10"), reader="W10")
        self.assertEqual(rep["supported_state"], "PREPARED")
        self.assertIn("READER_IS_PRODUCER_NOT_INDEPENDENT", rep["flags"])

    def test_secrets_rejected_in_any_class(self):
        for secret in ("ghp_" + "A" * 36, "sk-ant-api03-" + "x" * 20,
                       "-----BEGIN OPENSSH PRIVATE KEY-----", "Bearer " + "z" * 30,
                       "https://user:hunter2@example.org/repo"):
            rep = self.v(env(evidence=[{"type": "log", "uri": "x", "hash": secret}]))
            self.assertIn("PRIVACY_REJECT", rep["errors"], secret)

    def test_personal_identifiers_only_rejected_when_public(self):
        e = dict(evidence=[{"type": "note", "uri": "x", "hash": "mail rick@example.org"}])
        self.assertIn("PRIVACY_REJECT", self.v(env(privacy_class="public", **e))["errors"])
        self.assertTrue(self.v(env(privacy_class="internal", **e))["valid"])
        # ISO dates and hashes are not phone numbers
        self.assertTrue(self.v(env(privacy_class="public"))["valid"])

    def test_signed_gated_action_without_authority_holds(self):
        e = env(kind="merge-to-main", signature="sig:abc")
        e = E.seal(e)
        rep = self.v(e)
        self.assertIn("GATED_KIND_WITHOUT_AUTHORITY_SIGNED_STILL_HOLD", rep["holds"])
        self.assertIn("SIGNATURE_UNVERIFIED_NO_KEY_REGISTRY", rep["flags"])
        L = self.fan([e])["ledger"]
        self.assertEqual(L["entries"][0]["positions"][0]["disposition"], "HOLD")

    def test_signature_excluded_from_coshat(self):
        e = env()
        e2 = dict(e, signature="anything")
        self.assertEqual(E.coshat(e), E.coshat(e2))

    def test_garbage_does_not_crash(self):
        out = E.envelope_fanin([("g#0", "x"), ("g#1", {}), ("g#2", {"output_refs": 5})],
                               self.res())
        self.assertEqual(len(out["rejected_envelopes"]), 3)

    # --- fan-in ------------------------------------------------------------
    def test_work_envelope_reviewer_ids_are_claims_not_validations(self):
        e = env(reviewer_ids=["W04", "W05", "W06", "W03"])
        rep = self.v(e)
        self.assertIn("REVIEWER_IDS_ARE_CLAIMS_ONLY", rep["flags"])
        self.assertIn("SELF_REVIEW_EXCLUDED", rep["flags"])
        entry = self.fan([e])["ledger"]["entries"][0]
        self.assertEqual(entry["independent_validations"], 0)

    def test_three_independent_review_envelopes_meet_gate(self):
        envs = [env()] + [review(a, "s-" + a, "readback://%s/log" % a)
                          for a in ("W04", "W05", "W06")]
        entry = self.fan(envs)["ledger"]["entries"][0]
        self.assertEqual(entry["independent_validations"], 3)
        self.assertEqual(entry["disposition"], "ACCEPT")

    def test_reviews_on_one_evidence_object_count_once(self):
        envs = [env()] + [review(a, "s-" + a, "readback://shared/log")
                          for a in ("W04", "W05", "W06")]
        entry = self.fan(envs)["ledger"]["entries"][0]
        self.assertEqual(entry["independent_validations"], 1)

    def test_reviews_from_one_lineage_count_once(self):
        envs = [env()] + [review(a, "s-" + a, "readback://%s" % a,
                                 reviewer_lineage="anthropic/claude-opus")
                          for a in ("W04", "W05", "W06")]
        self.assertEqual(self.fan(envs)["ledger"]["entries"][0]["independent_validations"], 1)

    def test_self_review_envelope_does_not_count(self):
        envs = [env(), review("W03", "s-w03-a", "readback://w03")]
        envs[1] = E.seal(dict(envs[1], worker_id="W03"))
        self.assertEqual(self.fan(envs)["ledger"]["entries"][0]["independent_validations"], 0)

    def test_review_with_mismatched_actor_not_counted(self):
        envs = [env()] + [review(a, "s-" + a, "readback://%s" % a) for a in ("W04", "W05")]
        envs.append(review("W06-impostor", "s-x", "readback://x"))  # worker_id W09
        rep = self.v(envs[-1])
        self.assertIn("REVIEW_ACTOR_WORKER_MISMATCH_NOT_COUNTED", rep["flags"])
        entry = self.fan(envs)["ledger"]["entries"][0]
        self.assertEqual(entry["independent_validations"], 2)
        self.assertEqual(entry["disposition"], "HOLD_INSUFFICIENT_VALIDATION")

    def test_minority_objection_review_kept(self):
        envs = [env()] + [review(a, "s-" + a, "readback://%s" % a)
                          for a in ("W04", "W05", "W06")]
        envs.append(review("W07", "s-W07", "readback://w07", disposition="OBJECT"))
        entry = self.fan(envs)["ledger"]["entries"][0]
        self.assertEqual(entry["disposition"], "CONFLICT_HELD")
        self.assertIn("MINORITY_OBJECTION_RETAINED", entry["flags"])

    def test_same_worker_different_sessions_not_conflated(self):
        a = env(session_instance_id="s-1", object_id="o1")
        b = env(session_instance_id="s-2", object_id="o2", produced_utc="2026-11-18T19:00:00Z")
        out = self.fan([a, b])
        flags = [r["flags"] for r in out["envelope_reports"]]
        self.assertTrue(all("PARALLEL_SESSIONS_SAME_JOB" in f for f in flags))
        self.assertFalse(any("OBSOLETE_SUPERSEDED_ATTEMPT" in f for f in flags))
        sessions = {r["receipt"]["session_instance_id"]
                    for e in out["ledger"]["entries"] for r in e["receipts"]}
        self.assertEqual(sessions, {"s-1", "s-2"})

    def test_superseded_attempt_retained_as_obsolete(self):
        a1 = env(attempt_id="a1", output_refs=[{"uri": "%s@%s:out/job.md" % (R, C2),
                 "sha256_or_commit": "8004ee6bf8ea1c0bd97e35c263ff788808e080fc8f8a50864d823291f7f88676"}])
        a2 = env(attempt_id="a2", produced_utc="2026-11-18T18:30:00Z")
        out = self.fan([a1, a2])
        rep = {r["identity"][4]: r for r in out["envelope_reports"]}
        self.assertIn("OBSOLETE_SUPERSEDED_ATTEMPT", rep["a1"]["flags"])
        self.assertNotIn("OBSOLETE_SUPERSEDED_ATTEMPT", rep["a2"]["flags"])
        self.assertEqual(len(out["ledger"]["entries"]), 1)  # a1 kept in reports only

    def test_same_bytes_different_actors_keep_authorship(self):
        a = env(worker_id="W01", claimed_actor="W01", collision_scope="cocivium/home")
        b = env(worker_id="W02", claimed_actor="W02", collision_scope="inseed/home")
        entries = self.fan([a, b])["ledger"]["entries"]
        self.assertEqual(sorted(e["receipts"][0]["receipt"]["worker_id"] for e in entries),
                         ["W01", "W02"])

    def test_envelope_fanin_deterministic(self):
        envs = [env()] + [review(a, "s-" + a, "readback://%s" % a) for a in ("W04", "W05")]
        items = [("e#%d" % i, x) for i, x in enumerate(envs)]
        a = E.envelope_fanin(items, self.res())
        shuffled = list(items)
        random.Random(3).shuffle(shuffled)
        b = E.envelope_fanin(shuffled, self.res())
        self.assertEqual(a["ledger"]["ledger_sha256"], b["ledger"]["ledger_sha256"])
        self.assertEqual(a["output_sha256"], b["output_sha256"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
