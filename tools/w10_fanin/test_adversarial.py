#!/usr/bin/env python3
"""W10 J3 falsification tests: attacks on fanin.py found after R0."""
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

C2 = "fcc430573e71c96ee9bd404693d56801dea2b39b"
REV = "aba8021ba22307dd9f79829eab30d21551152fed8ca29bc65fc9e649ac3dc6c1"


def receipt(**kw):
    base = dict(worker_id="W01", scope="adv", source_uri="fixture://w10@%s:src/input.md" % C2,
                source_hash_or_unknown=C2, output_uri="fixture://w10@%s:out/review.md" % C2,
                output_sha256=REV, tests="adv", reviewer_identity="r1",
                authority="candidate-only", collisions="none", disposition="ACCEPT",
                next_gate="none", utc="2026-11-18T18:00:00Z")
    base.update(kw)
    return base


class Adversarial(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="w10adv_")
        cls.repo = os.path.join(cls.tmp, "repo")
        fixture_repo.build(cls.repo)
        cls.canary = os.path.join(cls.tmp, "pwned")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def merge(self, rs, offline=True, **kw):
        res = fanin.Resolver({"fixture://w10": self.repo},
                             cache_dir=os.path.join(self.tmp, "cache"), offline=offline, **kw)
        return fanin.merge([("a#%d" % i, r) for i, r in enumerate(rs)], res)

    def test_git_option_injection_does_not_execute(self):
        evil = ["--upload-pack=touch %s;true @%s:x" % (self.canary, "a" * 40),
                "-c core.sshCommand=touch %s @%s:x" % (self.canary, "a" * 40),
                "ext::sh -c touch%% %s@%s:x" % (self.canary, "a" * 40),
                "file:///etc@%s:passwd" % ("a" * 40)]
        # offline=False so the resolver would really contact the "remote"
        L = self.merge([receipt(scope="adv/%d" % i, output_uri=u, output_sha256="%064x" % i)
                        for i, u in enumerate(evil)], offline=False)
        self.assertFalse(os.path.exists(self.canary))
        for e in L["entries"]:
            self.assertEqual(e["disposition"], "FALSE_RECEIPT")
            self.assertEqual(e["receipts"][0]["verification"]["reason"], "REPO_URI_REJECTED")

    def test_local_paths_not_read_by_default(self):
        u = "%s@%s:out/review.md" % (self.repo, C2)
        L = self.merge([receipt(output_uri=u)])
        v = L["entries"][0]["receipts"][0]["verification"]
        self.assertEqual((v["status"], v["reason"]), ("UNVERIFIED", "LOCAL_PATH_NOT_ALLOWED"))
        L = self.merge([receipt(output_uri=u)], allow_local_paths=True)
        self.assertEqual(L["entries"][0]["receipts"][0]["verification"]["status"], "VERIFIED")

    def test_same_provider_lineage_counts_once(self):
        rs = [receipt(worker_id="W0%d" % i, reviewer_identity="r%d" % i,
                      source_uri="src%d" % i, reviewer_lineage="anthropic/claude")
              for i in range(3)]
        self.assertEqual(self.merge(rs)["entries"][0]["independent_validations"], 1)

    def test_same_session_instance_counts_once(self):
        rs = [receipt(worker_id="W0%d" % i, reviewer_identity="r%d" % i,
                      source_uri="src%d" % i, session_instance_id="sess-1") for i in range(3)]
        self.assertEqual(self.merge(rs)["entries"][0]["independent_validations"], 1)

    def test_same_bytes_different_actors_keep_authorship(self):
        rs = [receipt(worker_id="W01", scope="adv/a"), receipt(worker_id="W02", scope="adv/b")]
        L = self.merge(rs)
        self.assertEqual(len(L["entries"]), 2)
        self.assertEqual(sorted(e["receipts"][0]["receipt"]["worker_id"] for e in L["entries"]),
                         ["W01", "W02"])

    def test_rerun_is_idempotent(self):
        rs = [receipt(), receipt(reviewer_identity="r2", source_uri="s2")]
        a, b = self.merge(rs), self.merge(rs + rs)
        # Re-running with every receipt submitted twice must not change any decision;
        # it may only add the DUPLICATE_RECEIPT_COLLAPSED flag.
        core = lambda L: [(e["entry_id"], e["disposition"], e["gate"],
                           e["independent_validations"], e["validation_groups"],
                           sorted(f for f in e["flags"] if f != "DUPLICATE_RECEIPT_COLLAPSED"),
                           [r["receipt_id"] for r in e["receipts"]]) for e in L["entries"]]
        self.assertEqual(core(a), core(b))
        self.assertEqual(a, self.merge(rs))
        self.assertEqual(b["unique_receipts"], a["unique_receipts"])
        self.assertTrue(all("DUPLICATE_RECEIPT_COLLAPSED" in e["flags"] for e in b["entries"]))

    def test_false_receipt_cannot_validate_or_stale_a_true_one(self):
        good = receipt(reviewer_identity="r1")
        fakes = [receipt(reviewer_identity="f%d" % i, source_uri="fs%d" % i,
                         output_uri="fixture://w10@%s:out/review.md" % ("b" * 40))
                 for i in range(3)]
        L = self.merge([good] + fakes)
        e = L["entries"][0]
        self.assertEqual(e["independent_validations"], 1)
        self.assertEqual(e["disposition"], "HOLD_INSUFFICIENT_VALIDATION")
        self.assertIn("FALSE_RECEIPT_PRESENT", e["flags"])

    def test_non_dict_and_garbage_inputs_do_not_crash(self):
        res = fanin.Resolver({}, offline=True, cache_dir=os.path.join(self.tmp, "c3"))
        L = fanin.merge([("x#0", "string"), ("x#1", 5), ("x#2", {}),
                         ("x#3", {"disposition": ["A"], "utc": 3})], res)
        self.assertEqual(L["disposition_counts"], {"FALSE_RECEIPT": 1})
        self.assertTrue(L["entries"][0]["receipts"][0]["contract_gaps"])
        self.assertEqual(L["rejected_inputs"], ["x#0", "x#1"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
