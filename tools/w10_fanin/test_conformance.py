#!/usr/bin/env python3
"""W10 J12: conformance checks borrowed from a parallel fan-in candidate.

Source of the invariants (read-only inspection, not copied code):
CoCivium/CoCivium@2dab4f443221934f050ee070f1accf5acf0a09d9
  ai/coordination/coall-fanout-r0b/test_session_fanin_r0.py
  (branch candidate/coall-session-fanin-negative-r0-20261109)
Invariants applied to W10 tools: inputs are never mutated; rejected private
content is never echoed; coverage is never claimed global; results are
order-independent (already covered elsewhere).
"""
import copy
import json
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import directory as D  # noqa: E402
import envelope as E  # noqa: E402
import fanin  # noqa: E402
import fixture_repo  # noqa: E402
import ledger_merge as LM  # noqa: E402
import snapshot_diff as SD  # noqa: E402
from test_directory import add_branch  # noqa: E402
from test_envelope import R, env, review  # noqa: E402

RCPT = os.path.join(HERE, "fixtures", "receipts")
SECRET = "ghp_" + "Q7" * 18
PII = "rick.private@example.org"


class Conformance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="w10conf_")
        cls.repo = os.path.join(cls.tmp, "repo")
        fixture_repo.build(cls.repo)
        leak = env(worker_id="W02", claimed_actor="W02", session_instance_id="s-w02",
                   privacy_class="public",
                   evidence=[{"type": "log", "uri": "x", "hash": "%s %s" % (SECRET, PII)}])
        add_branch(cls.repo, "claude/w02-leak", {"receipts/leak.envelope.json": leak})

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def res(self, sub="c"):
        return fanin.Resolver({R: self.repo}, cache_dir=os.path.join(self.tmp, sub),
                              offline=True)

    def test_fanin_does_not_mutate_inputs(self):
        items = fanin.load_inputs([RCPT])
        before = copy.deepcopy(items)
        fanin.merge(items, self.res())
        self.assertEqual(items, before)

    def test_envelope_fanin_does_not_mutate_inputs(self):
        envs = [("e#0", env()), ("e#1", review("W04", "s4", "rb://4")),
                ("e#2", env(attempt_id="a0", produced_utc="2026-11-18T17:00:00Z"))]
        before = copy.deepcopy(envs)
        E.envelope_fanin(envs, self.res())
        self.assertEqual(envs, before)

    def test_ledger_merge_does_not_mutate_inputs(self):
        L = fanin.merge(fanin.load_inputs([RCPT]), self.res())
        before = copy.deepcopy(L)
        LM.merge_ledgers([("a", L), ("b", L)], self.res())
        self.assertEqual(L, before)

    def test_snapshot_diff_does_not_mutate_inputs(self):
        s = D.index([R], self.res("s"), scan_utc="2026-11-19T00:00:00Z")
        before = copy.deepcopy(s)
        SD.diff(s, s)
        self.assertEqual(s, before)

    def test_rejected_secret_and_pii_never_echoed(self):
        idx = D.index([R], self.res("s2"), scan_utc="2026-11-19T00:00:00Z")
        text = json.dumps(idx)
        self.assertNotIn(SECRET, text)
        self.assertNotIn(PII, text)
        rep = [r for r in idx["fanin"]["envelope_reports"] if "leak" in r["input"]][0]
        self.assertIn("PRIVACY_REJECT", rep["errors"])
        self.assertEqual(idx["workers"]["W02"]["state"], "UNKNOWN_UNOBSERVED")
        # findings name the location and class only
        self.assertTrue(all(set(f) == {"path", "class"} for f in rep["privacy_findings"]))

    def test_validate_report_never_echoes_secret(self):
        e = env(evidence=[{"type": "log", "uri": "x", "hash": SECRET}])
        self.assertNotIn(SECRET, json.dumps(E.validate(e, self.res())))

    def test_coverage_never_global(self):
        idx = D.index([R], self.res("s3"), scan_utc="2026-11-19T00:00:00Z")
        self.assertEqual(idx["global_completeness"], "UNKNOWN")
        self.assertEqual(idx["coverage"]["repos_scanned"], 1)
        empty = D.index([], self.res("s4"), scan_utc="x")
        self.assertEqual(empty["global_completeness"], "UNKNOWN")


if __name__ == "__main__":
    unittest.main(verbosity=2)
