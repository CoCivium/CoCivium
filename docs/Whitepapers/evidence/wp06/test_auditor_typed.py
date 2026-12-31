import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from auditor import audit, load_anchors

HERE = Path(__file__).resolve().parent
def sha(x):
    return hashlib.sha256(x.encode()).hexdigest()
def chain(n, label="original"):
    lines = []
    for i in range(n):
        lines.append(json.dumps({"i": i, "tag": label, "prev": sha(lines[-1] if lines else "")[:16]}))
    return lines
def anchor(lines, n):
    return n, sha("\n".join(lines[:n]))

class Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.log = self.root / "log.jsonl"
        self.manifest = self.root / "anchors.json"
        self.lines = chain(4)
        self.head = anchor(self.lines, 4)
        self.early = anchor(self.lines, 2)

    def write(self, lines, sep="\n", final=True):
        self.log.write_bytes((sep.join(lines) + (sep if final and lines else "")).encode())
    def result(self, lines, anchors=None, expected=None, **kw):
        self.write(lines, **kw)
        if anchors is None:
            self.manifest.unlink(missing_ok=True)
        else:
            self.manifest.write_text(json.dumps(anchors))
        a, state = load_anchors(self.manifest)
        return audit(self.log, a, state, expected)

    def test_full_without_freshness(self):
        r = self.result(self.lines, [self.head])
        self.assertEqual((r["status"], r["verified_length"], r["freshness"]), ("ANCHOR_COVERED_FRESHNESS_UNKNOWN", 4, "UNKNOWN"))
    def test_full_expected(self):
        r = self.result(self.lines, [self.early, self.head], self.head)
        self.assertEqual((r["status"], r["verified_length"], r["unverified_tail_length"]), ("MATCHES_EXPECTED_HEAD", 4, 0))
    def test_fabricated_suffix(self):
        tail = json.dumps({"i": 99, "prev": sha(self.lines[-1])[:16]})
        r = self.result(self.lines + [tail], [self.head], self.head)
        self.assertEqual((r["status"], r["verified_length"], r["linked_prefix_length"], r["unverified_tail_length"]), ("UNVERIFIED_TAIL", 4, 5, 1))
    def test_tail_unknown_freshness(self):
        r = self.result(self.lines, [self.early])
        self.assertEqual((r["status"], r["verified_length"], r["unverified_tail_length"]), ("UNVERIFIED_TAIL", 2, 2))
    def test_stale_rollback(self):
        r = self.result(self.lines[:2], [self.early], self.head)
        self.assertEqual((r["status"], r["verified_length"], r["matching_anchor_length"]), ("STALE_ANCHOR", 0, 2))
    def test_stale_full_log(self):
        r = self.result(self.lines, [self.early], self.head)
        self.assertEqual((r["status"], r["verified_length"]), ("STALE_ANCHOR", 0))
    def test_substituted_anchor(self):
        fake = chain(4, "fake")
        r = self.result(fake, [anchor(fake, 4)], self.head)
        self.assertEqual((r["status"], r["verified_length"]), ("EXPECTED_HEAD_MISMATCH", 0))
    def test_newer_untrusted_anchor(self):
        extra = chain(5)
        r = self.result(extra, [anchor(extra, 5)], self.head)
        self.assertEqual((r["status"], r["verified_length"]), ("EXPECTED_HEAD_MISMATCH", 0))
    def test_substitution_and_malformed(self):
        fake = chain(4, "fake")
        r = self.result(fake + ["{"], [anchor(fake, 4)], self.head)
        self.assertEqual((r["status"], r["verified_length"]), ("MALFORMED_LOG", 0))
    def test_malformed_tail_keeps_head(self):
        r = self.result(self.lines + ["{"], [self.head], self.head)
        self.assertEqual((r["status"], r["verified_length"], r["unverified_tail_length"]), ("MALFORMED_LOG", 4, 1))
    def test_missing_empty(self):
        r = self.result([], None)
        self.assertEqual((r["status"], r["observed_length"], r["verified_length"], r["anchor_state"]), ("MISSING_ANCHOR", 0, 0, "MISSING_ANCHORS_FILE"))
    def test_empty_anchors(self):
        r = self.result(self.lines, [])
        self.assertEqual((r["status"], r["verified_length"], r["legacy_pilot_match"]), ("MISSING_ANCHOR", 0, True))
    def test_missing_expected(self):
        r = self.result(self.lines, [], self.head)
        self.assertEqual((r["status"], r["freshness"]), ("MISSING_ANCHOR", "EXPECTED_HEAD_NOT_SUPPLIED"))
    def test_crlf(self):
        a = self.result(self.lines, [self.head], self.head)
        b = self.result(self.lines, [self.head], self.head, sep="\r\n")
        self.assertEqual(a["status"], b["status"])
        self.assertNotEqual(a["raw_sha256"], b["raw_sha256"])
        self.assertEqual(b["anchor_hash_domain"], "UTF8_SPLITLINES_JOIN_LF_V0")
    def test_truncated(self):
        r = self.result(self.lines[:2], [self.early, self.head], self.head)
        self.assertEqual((r["status"], r["verified_length"]), ("TRUNCATED_BEFORE_ANCHOR", 0))
    def test_wrong_anchor(self):
        r = self.result(chain(4, "edited"), [self.head])
        self.assertEqual((r["status"], r["verified_length"]), ("ANCHOR_MISMATCH", 0))
    def test_broken_link(self):
        r = self.result(self.lines[:2] + [self.lines[3]], [self.early])
        self.assertEqual((r["status"], r["verified_length"], r["first_error_line"]), ("BROKEN_LINK", 2, 3))
    def test_invalid_anchors(self):
        for bad in ({"a": 1}, [[0, "a"*64]], [[True, "a"*64]], [[4, "bad"]], [self.head, self.head], [[4, 1]]):
            with self.subTest(bad=bad):
                r = self.result(self.lines, bad)
                self.assertEqual((r["status"], r["verified_length"]), ("INVALID_ANCHORS", 0))
    def test_bad_json_manifest(self):
        self.write(self.lines); self.manifest.write_text("{")
        r = audit(self.log, *load_anchors(self.manifest))
        self.assertEqual(r["status"], "INVALID_ANCHORS")
    def test_bad_row(self):
        for bad in ("[]", "null", "1", "{}", '{"prev":"x","prev":"y"}', "NaN"):
            with self.subTest(bad=bad):
                r = self.result([bad], [])
                self.assertIn(r["status"], ("MALFORMED_LOG", "BROKEN_LINK"))
                self.assertEqual(r["verified_length"], 0)
    def test_invalid_utf8(self):
        self.log.write_bytes(b"\xff")
        r = audit(self.log, [], "EMPTY_ANCHORS")
        self.assertEqual(r["status"], "UNREADABLE_LOG")
    def test_batch_isolation(self):
        self.write(self.lines); self.manifest.write_text(json.dumps([self.head]))
        (self.root/"bad.jsonl").write_text("{")
        out = subprocess.check_output([sys.executable, str(HERE/"auditor.py"), str(self.root)], text=True)
        r = json.loads(out)
        self.assertEqual(r["log.jsonl"]["verified_length"], 4)
        self.assertEqual(r["bad.jsonl"]["status"], "MALFORMED_LOG")
    def test_cli_legacy(self):
        self.write(self.lines); self.manifest.write_text(json.dumps([self.early]))
        out = subprocess.check_output([sys.executable, str(HERE/"auditor.py"), str(self.root), "--legacy-pilot"], text=True)
        self.assertEqual(json.loads(out), {"log.jsonl": True})
    def test_independent_manifest(self):
        self.write(self.lines)
        p = self.root / "outside.json"
        p.write_text(json.dumps([self.head]))
        self.manifest.write_text("[]")
        out = subprocess.check_output([sys.executable, str(HERE/"auditor.py"), str(self.root), "--anchors", str(p), "--expected-head", str(self.head[0]), self.head[1]], text=True)
        self.assertEqual(json.loads(out)["log.jsonl"]["status"], "MATCHES_EXPECTED_HEAD")

if __name__ == "__main__":
    unittest.main(verbosity=2)
