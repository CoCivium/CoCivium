#!/usr/bin/env python3
"""W10 J5 tests: CoSessionDirectory read-only indexer."""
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
from test_envelope import C2, R, env, review  # noqa: E402


def add_branch(repo, name, files, date="2026-11-18T12:00:00+00:00"):
    fixture_repo._git(repo, "checkout", "-q", "-b", name, C2)
    for rel, content in files.items():
        full = os.path.join(repo, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content if isinstance(content, str) else json.dumps(content))
    fixture_repo._git(repo, "add", "-A")
    fixture_repo._git(repo, "commit", "-q", "--no-gpg-sign", "-m", name, date=date)
    fixture_repo._git(repo, "checkout", "-q", "main")


class DirectoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="w10dir_")
        cls.repo = os.path.join(cls.tmp, "repo")
        fixture_repo.build(cls.repo)
        add_branch(cls.repo, "claude/w03-copolitic",
                   {"receipts/W03-j2.envelope.json": env()})
        add_branch(cls.repo, "claude/w04-review",
                   {"receipts/W04.envelope.json": review("W04", "s-W04", "readback://w04")})
        bad = env(worker_id="W05", claimed_actor="W05", session_instance_id="s-w05")
        bad["disposition"] = "INTEGRATED"  # tampered after seal
        add_branch(cls.repo, "claude/w05-bad",
                   {"receipts/broken.envelope.json": "{not json",
                    "receipts/tampered.envelope.json": bad})
        add_branch(cls.repo, "feature/unrelated",
                   {"receipts/W06.envelope.json": env(worker_id="W06", claimed_actor="W06")})

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def run_index(self, **kw):
        res = fanin.Resolver({R: self.repo}, cache_dir=os.path.join(self.tmp, "c"),
                             offline=True)
        return D.index([R], res, scan_utc="2026-11-18T20:00:00Z", **kw)

    def test_only_matching_branches_scanned(self):
        idx = self.run_index()
        names = [b["branch"] for b in idx["repos"][0]["branches"]]
        self.assertEqual(names, ["claude/w03-copolitic", "claude/w04-review", "claude/w05-bad"])
        self.assertEqual(idx["repos"][0]["heads_total"], 5)

    def test_workers_observed_or_unknown(self):
        w = self.run_index()["workers"]
        self.assertEqual(w["W03"]["state"], "OBSERVED")
        self.assertEqual(w["W04"]["state"], "OBSERVED")
        self.assertEqual(w["W05"]["state"], "UNKNOWN_UNOBSERVED")  # only invalid envelopes
        self.assertEqual(w["W06"]["state"], "UNKNOWN_UNOBSERVED")  # branch not matched
        self.assertEqual(w["W10"]["state"], "UNKNOWN_UNOBSERVED")
        self.assertEqual(w["W03"]["identities"][0]["supported_state"], "HASH_VERIFIED")

    def test_invalid_envelopes_reported_not_counted(self):
        idx = self.run_index()
        b = [b for b in idx["repos"][0]["branches"] if b["branch"] == "claude/w05-bad"][0]
        self.assertTrue(any(e.get("parse_error") for e in b["envelopes"]))
        reps = [r for r in idx["fanin"]["envelope_reports"] if "tampered" in r["input"]]
        self.assertIn("ENVELOPE_SHA256_MISMATCH", reps[0]["errors"])

    def test_envelopes_pinned_to_exact_tip(self):
        idx = self.run_index()
        for b in idx["repos"][0]["branches"]:
            for e in b["envelopes"]:
                self.assertTrue(e["pinned_uri"].startswith("%s@%s:" % (R, b["tip"])))

    def test_fanin_links_work_and_review(self):
        entries = self.run_index()["fanin"]["ledger"]["entries"]
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["independent_validations"], 1)
        self.assertEqual(entries[0]["disposition"], "HOLD_INSUFFICIENT_VALIDATION")

    def test_deterministic(self):
        self.assertEqual(self.run_index()["index_sha256"], self.run_index()["index_sha256"])

    def test_unsafe_or_offline_repo_reported(self):
        res = fanin.Resolver({}, cache_dir=os.path.join(self.tmp, "c2"), offline=True)
        idx = D.index(["--upload-pack=x", "https://github.com/CoCivium/CoCivium"], res,
                      scan_utc="x")
        errs = {r["repo"]: r["error"] for r in idx["repos"]}
        self.assertEqual(errs["--upload-pack=x"], "REPO_URI_REJECTED")
        self.assertEqual(errs["https://github.com/CoCivium/CoCivium"], "OFFLINE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
