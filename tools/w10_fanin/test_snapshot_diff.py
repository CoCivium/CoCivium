#!/usr/bin/env python3
"""W10 J11 tests: CoSessionDirectory snapshot diff."""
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
import fanin  # noqa: E402
import fixture_repo  # noqa: E402
import snapshot_diff as SD  # noqa: E402
from test_directory import add_branch  # noqa: E402
from test_envelope import C2, R, env, review  # noqa: E402


def commit_on(repo, branch, files, reset_to=None, date="2026-11-18T13:00:00+00:00"):
    fixture_repo._git(repo, "checkout", "-q", branch)
    if reset_to:
        fixture_repo._git(repo, "reset", "-q", "--hard", reset_to)
    for rel, content in files.items():
        full = os.path.join(repo, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(content))
    fixture_repo._git(repo, "add", "-A")
    fixture_repo._git(repo, "commit", "-q", "--no-gpg-sign", "-m", "update " + branch, date=date)
    fixture_repo._git(repo, "checkout", "-q", "main")


class SnapshotDiffTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="w10sd_")
        cls.repo = os.path.join(cls.tmp, "repo")
        fixture_repo.build(cls.repo)
        add_branch(cls.repo, "claude/w03-copolitic", {"receipts/W03.envelope.json": env()})
        add_branch(cls.repo, "claude/w04-review",
                   {"receipts/W04.envelope.json": review("W04", "s-W04", "readback://w04")})
        add_branch(cls.repo, "claude/w05-gone", {"receipts/W05.envelope.json":
                   env(worker_id="W05", claimed_actor="W05", session_instance_id="s-w05")})
        cls.s1 = cls.scan("2026-11-18T20:00:00Z")
        # W03 fast-forwards with a new attempt; W04 is force-moved; W05 deleted; W07 appears
        commit_on(cls.repo, "claude/w03-copolitic", {"receipts/W03.envelope.json":
                  env(attempt_id="a2", produced_utc="2026-11-18T19:00:00Z")})
        commit_on(cls.repo, "claude/w04-review", {"receipts/W04.envelope.json":
                  review("W04", "s-W04b", "readback://w04b")}, reset_to=C2)
        fixture_repo._git(cls.repo, "branch", "-q", "-D", "claude/w05-gone")
        add_branch(cls.repo, "claude/w07-loop", {"receipts/W07.envelope.json":
                   env(worker_id="W07", claimed_actor="W07", session_instance_id="s-w07",
                       collision_scope="loop/actuator", object_id="o7")})
        cls.s2 = cls.scan("2026-11-18T21:00:00Z")

    @classmethod
    def scan(cls, utc):
        res = fanin.Resolver({R: cls.repo}, cache_dir=os.path.join(cls.tmp, "c-" + utc[11:13]),
                             offline=True)
        return D.index([R], res, scan_utc=utc)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def res(self):
        return fanin.Resolver({R: self.repo}, cache_dir=os.path.join(self.tmp, "anc"),
                              offline=True)

    def kinds(self, d):
        return [(e["kind"], e.get("branch") or e.get("worker_id")) for e in d["events"]]

    def test_expected_events(self):
        d = SD.diff(self.s1, self.s2, self.res())
        k = self.kinds(d)
        self.assertIn(("BRANCH_MOVED", "claude/w03-copolitic"), k)
        self.assertIn(("BRANCH_FORCE_MOVED", "claude/w04-review"), k)
        self.assertIn(("BRANCH_DISAPPEARED", "claude/w05-gone"), k)
        self.assertIn(("BRANCH_APPEARED", "claude/w07-loop"), k)
        self.assertIn(("ENVELOPE_ADDED", "claude/w07-loop"), k)
        self.assertIn(("ENVELOPE_CHANGED", "claude/w03-copolitic"), k)
        self.assertIn(("ENVELOPE_REMOVED", "claude/w05-gone"), k)
        self.assertIn(("WORKER_STATE_CHANGED", "W07"), k)
        self.assertIn(("WORKER_STATE_CHANGED", "W05"), k)
        ff = {e["branch"]: e["fast_forward"] for e in d["events"] if "fast_forward" in e}
        self.assertEqual(ff, {"claude/w03-copolitic": "true", "claude/w04-review": "false"})
        self.assertTrue(d["actionable"])

    def test_without_ancestry_moves_are_unknown_not_force(self):
        d = SD.diff(self.s1, self.s2)
        moved = [e for e in d["events"] if "fast_forward" in e]
        self.assertTrue(all(e["kind"] == "BRANCH_MOVED" and e["fast_forward"] == "unknown"
                            for e in moved))

    def test_disappeared_branch_keeps_last_tip(self):
        d = SD.diff(self.s1, self.s2)
        gone = [e for e in d["events"] if e["kind"] == "BRANCH_DISAPPEARED"][0]
        old = [b for b in self.s1["repos"][0]["branches"] if b["branch"] == "claude/w05-gone"]
        self.assertEqual(gone["last_tip"], old[0]["tip"])

    def test_self_diff_is_empty(self):
        d = SD.diff(self.s1, self.s1)
        self.assertEqual(d["event_count"], 0)
        self.assertFalse(d["actionable"])

    def test_event_ids_stable_for_replay(self):
        a = SD.diff(self.s1, self.s2, self.res())
        b = SD.diff(copy.deepcopy(self.s1), copy.deepcopy(self.s2), self.res())
        self.assertEqual([e["event_id"] for e in a["events"]],
                         [e["event_id"] for e in b["events"]])
        self.assertEqual(a["diff_sha256"], b["diff_sha256"])
        self.assertEqual(len({e["event_id"] for e in a["events"]}), a["event_count"])

    def test_clock_regression_flagged(self):
        d = SD.diff(self.s2, self.s1)
        self.assertIn("CLOCK_REGRESSION", [e["kind"] for e in d["events"]])

    def test_tampered_snapshot_refused(self):
        bad = copy.deepcopy(self.s2)
        bad["workers"]["W09"]["state"] = "OBSERVED"
        with self.assertRaises(ValueError):
            SD.diff(self.s1, bad)

    def test_cli_exit_codes(self):
        p1, p2 = os.path.join(self.tmp, "s1.json"), os.path.join(self.tmp, "s2.json")
        for p, s in ((p1, self.s1), (p2, self.s2)):
            with open(p, "w", encoding="utf-8") as fh:
                json.dump(s, fh)
        out = os.path.join(self.tmp, "d.json")
        self.assertEqual(SD.main([p1, p1, "--out", out]), 0)
        self.assertEqual(SD.main([p1, p2, "--out", out]), 10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
