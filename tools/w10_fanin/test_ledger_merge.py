#!/usr/bin/env python3
"""W10 J10 tests: replay-safe ledger union."""
import copy
import json
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fanin  # noqa: E402
import fixture_repo  # noqa: E402
import ledger_merge as LM  # noqa: E402

RCPT = os.path.join(HERE, "fixtures", "receipts")


def items(*names):
    return fanin.load_inputs([os.path.join(RCPT, n + ".json") for n in names])


class LedgerMergeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="w10lm_")
        cls.repo = os.path.join(cls.tmp, "repo")
        fixture_repo.build(cls.repo)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def res(self):
        return fanin.Resolver({"fixture://w10": self.repo},
                              cache_dir=os.path.join(self.tmp, "c"), offline=True)

    def ledger(self, *names):
        return fanin.merge(items(*names), self.res())

    def union(self, *named):
        return LM.merge_ledgers(list(named), self.res())

    def setUp(self):
        self.A = self.ledger("duplicate_job", "stale_write")
        self.B = self.ledger("same_reviewer", "minority_objection")
        self.C = self.ledger("false_receipt", "minority_objection")  # overlaps B

    def test_union_equals_direct_merge(self):
        u, rep = self.union(("a", self.A), ("b", self.B), ("c", self.C))
        direct = fanin.merge(items("duplicate_job", "stale_write", "same_reviewer",
                                   "minority_objection", "false_receipt"), self.res())
        self.assertEqual(LM.decisions(u), LM.decisions(direct))
        self.assertEqual(rep["rejected"], [])

    def test_commutative_and_name_independent(self):
        u1, _ = self.union(("a", self.A), ("b", self.B))
        u2, _ = self.union(("zz", self.B), ("aa", self.A))
        self.assertEqual(u1, u2)

    def test_associative_on_decisions(self):
        ab, _ = self.union(("a", self.A), ("b", self.B))
        bc, _ = self.union(("b", self.B), ("c", self.C))
        left, _ = self.union(("ab", ab), ("c", self.C))
        right, _ = self.union(("a", self.A), ("bc", bc))
        self.assertEqual(LM.decisions(left), LM.decisions(right))

    def test_idempotent_replay(self):
        once, _ = self.union(("a", self.A))
        twice, _ = self.union(("a", self.A), ("a-again", self.A))
        again, _ = self.union(("once", once), ("a", self.A))
        self.assertEqual(LM.decisions(once), LM.decisions(self.A))
        self.assertEqual(LM.decisions(twice), LM.decisions(self.A))
        self.assertEqual(LM.decisions(again), LM.decisions(self.A))
        self.assertEqual(once["unique_receipts"], self.A["unique_receipts"])

    def test_tampered_ledger_rejected_whole(self):
        bad = copy.deepcopy(self.B)
        bad["entries"][0]["disposition"] = "TAMPERED"  # no hash recompute
        u, rep = self.union(("a", self.A), ("bad", bad))
        self.assertEqual(rep["rejected"], [{"input": "bad", "reason": "LEDGER_SHA256_MISMATCH"}])
        self.assertEqual(LM.decisions(u), LM.decisions(self.A))

    def test_forged_verification_is_reverified(self):
        """A rehashed ledger is intact but untrusted: its verdicts are recomputed."""
        forged = copy.deepcopy(self.C)
        for e in forged["entries"]:
            e["disposition"] = "ACCEPT"
            e["flags"] = []
            for r in e["receipts"]:
                r["verification"] = {"status": "VERIFIED"}
        forged.pop("ledger_sha256")
        forged["ledger_sha256"] = fanin.sha256_hex(fanin.canon(forged))
        u, rep = self.union(("forged", forged))
        self.assertEqual(rep["rejected"], [])
        self.assertEqual(LM.decisions(u), LM.decisions(self.C))
        self.assertEqual(u["disposition_counts"].get("FALSE_RECEIPT"), 4)

    def test_minority_split_across_readers_is_not_lost(self):
        rs = items("minority_objection")
        accepts = [it for it in rs if it[1]["disposition"] == "ACCEPT"]
        objects = [it for it in rs if it[1]["disposition"] == "OBJECT"]
        LA = fanin.merge(accepts, self.res())
        LB = fanin.merge(objects, self.res())
        self.assertEqual(LA["entries"][0]["disposition"], "ACCEPT")
        u, _ = self.union(("readerA", LA), ("readerB", LB))
        self.assertEqual(u["entries"][0]["disposition"], "CONFLICT_HELD")
        self.assertIn("MINORITY_OBJECTION_RETAINED", u["entries"][0]["flags"])

    def test_contract_gaps_survive_round_trip(self):
        raw = dict(items("duplicate_job")[0][1])
        del raw["tests"]
        L = fanin.merge([("x#0", raw)], self.res())
        self.assertEqual(L["entries"][0]["receipts"][0]["contract_gaps"], ["tests"])
        u, _ = self.union(("x", L), ("x2", L))
        self.assertEqual(u["entries"][0]["receipts"][0]["contract_gaps"], ["tests"])

    def test_garbage_and_wrong_schema_rejected(self):
        u, rep = self.union(("none", None), ("list", []), ("other", {"schema": "x"}),
                            ("a", self.A))
        self.assertEqual(sorted(r["reason"] for r in rep["rejected"]),
                         ["NOT_AN_OBJECT", "NOT_AN_OBJECT", "SCHEMA_MISMATCH"])
        self.assertEqual(LM.decisions(u), LM.decisions(self.A))

    def test_cli(self):
        pa, pb = os.path.join(self.tmp, "a.json"), os.path.join(self.tmp, "b.json")
        for p, L in ((pa, self.A), (pb, self.B)):
            with open(p, "w", encoding="utf-8") as fh:
                json.dump(L, fh)
        out = os.path.join(self.tmp, "u.json")
        rc = LM.main([pa, pb, "--offline", "--repo-map", "fixture://w10=" + self.repo,
                      "--cache-dir", os.path.join(self.tmp, "c3"), "--out", out])
        self.assertEqual(rc, 0)
        with open(out, encoding="utf-8") as fh:
            self.assertIsNone(LM.ledger_integrity(json.load(fh)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
