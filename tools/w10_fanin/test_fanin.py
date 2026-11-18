#!/usr/bin/env python3
"""W10 FANIN R0 tests (stdlib unittest).  Run: python3 -m unittest -v test_fanin.py"""
import json
import os
import random
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fanin  # noqa: E402
import fixture_repo  # noqa: E402

FIX = os.path.join(HERE, "fixtures")
RCPT = os.path.join(FIX, "receipts")
C1 = "44fc442cecef66699fa16b789a869733a978c60e"
C2 = "fcc430573e71c96ee9bd404693d56801dea2b39b"
FIXTURES = ("duplicate_job", "stale_write", "false_receipt", "same_reviewer",
            "minority_objection")


def _load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


class FanInTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="w10fx_")
        cls.repo = os.path.join(cls.tmp, "repo")
        cls.shas = fixture_repo.build(cls.repo)
        with open(os.path.join(FIX, "expected.json"), encoding="utf-8") as fh:
            cls.expected = json.load(fh)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def resolver(self):
        return fanin.Resolver({"fixture://w10": self.repo},
                              cache_dir=os.path.join(self.tmp, "cache"), offline=True)

    def run_fixture(self, name):
        items = fanin.load_inputs([os.path.join(RCPT, name + ".json")])
        return fanin.merge(items, self.resolver())

    def test_fixture_repo_is_deterministic(self):
        self.assertEqual(self.shas, [C1, C2])

    def check(self, name):
        ledger = self.run_fixture(name)
        exp = self.expected[name]
        self.assertEqual(len(ledger["entries"]), exp["entries"])
        for k in ("unique_receipts", "input_occurrences"):
            if k in exp:
                self.assertEqual(ledger[k], exp[k], k)
        index = {"%s|%s" % (e["key"]["scope"], e["key"]["output_sha256"]): e
                 for e in ledger["entries"]}
        for key, want in exp["by_scope_output"].items():
            e = index[key]
            self.assertEqual(e["disposition"], want["disposition"], key)
            if "independent_validations" in want:
                self.assertEqual(e["independent_validations"],
                                 want["independent_validations"], key)
            for f in want.get("flags_include", []):
                self.assertIn(f, e["flags"], key)
            if "reason" in want:
                self.assertEqual(e["receipts"][0]["verification"]["reason"],
                                 want["reason"], key)
            if "positions" in want:
                got = {p["disposition"]: p["receipt_count"] for p in e["positions"]}
                self.assertEqual(got, want["positions"], key)
        for scope, basis in exp.get("scope_basis", {}).items():
            self.assertEqual(ledger["scopes"][scope]["basis"], basis)
        return ledger

    def test_duplicate_job(self):
        self.check("duplicate_job")

    def test_stale_write_uses_source_ancestry_not_receipt_time(self):
        ledger = self.check("stale_write")
        # the stale receipt was written LATER (12:30) than the current one (11:30)
        self.assertEqual(ledger["scopes"]["fx/stale"]["stale"], [C1])
        self.assertEqual(ledger["scopes"]["fx/stale"]["current"], [C2])

    def test_false_receipt(self):
        ledger = self.check("false_receipt")
        self.assertEqual(len(ledger["false_receipts"]), 4)

    def test_same_reviewer_or_source_counts_once(self):
        self.check("same_reviewer")

    def test_minority_objection_is_kept_not_outvoted(self):
        ledger = self.check("minority_objection")
        e = ledger["entries"][0]
        self.assertNotEqual(e["disposition"], "ACCEPT")
        obj = [p for p in e["positions"] if p["disposition"] == "OBJECT"][0]
        self.assertEqual(obj["receipts"][0]["reviewer_identity"], "reviewer-OBJ")
        kept = [r for r in e["receipts"] if r["receipt"]["disposition"] == "OBJECT"]
        self.assertEqual(kept[0]["receipt"]["collisions"],
                         "claims unverified premise in section 2")

    def test_deterministic_under_input_shuffle(self):
        items = fanin.load_inputs([RCPT])
        a = fanin.merge(list(items), self.resolver())
        shuffled = list(items)
        random.Random(7).shuffle(shuffled)
        b = fanin.merge(shuffled, self.resolver())
        self.assertEqual(fanin.canon(a), fanin.canon(b))
        self.assertEqual(a["ledger_sha256"], b["ledger_sha256"])

    def test_offline_remote_is_unverified_not_false(self):
        r = dict(_load(os.path.join(RCPT, "duplicate_job.json"))["receipts"][0])
        r["output_uri"] = "https://github.com/CoCivium/CoCivium@%s:out/job.md" % C2
        ledger = fanin.merge([("x#0", r)], self.resolver())
        self.assertEqual(ledger["entries"][0]["disposition"], "HOLD_UNVERIFIED")
        self.assertEqual(ledger["entries"][0]["receipts"][0]["verification"]["reason"],
                         "OFFLINE_REMOTE_NOT_CHECKED")

    def test_unknown_reviewer_never_counts(self):
        base = _load(os.path.join(RCPT, "same_reviewer.json"))["receipts"]
        rs = [dict(r, reviewer_identity="unknown") for r in base
              if r["scope"] == "fx/independent-control"]
        ledger = fanin.merge([("u#%d" % i, r) for i, r in enumerate(rs)], self.resolver())
        self.assertEqual(ledger["entries"][0]["independent_validations"], 0)

    def test_cli_writes_single_ledger(self):
        out = os.path.join(self.tmp, "ledger.json")
        rc = fanin.main([RCPT, "--offline", "--repo-map", "fixture://w10=" + self.repo,
                         "--cache-dir", os.path.join(self.tmp, "c2"), "--out", out])
        self.assertEqual(rc, 0)
        ledger = _load(out)
        self.assertEqual(ledger["schema"], fanin.SCHEMA)
        self.assertEqual(ledger["input_occurrences"], 22)


if __name__ == "__main__":
    unittest.main(verbosity=2)
