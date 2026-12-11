# SPDX-License-Identifier: GPL-3.0-only
"""Synthetic regression controls; no participant or operational work evidence."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import cold_reader as reader


def fixture(**changes):
    o = dict(reader.FIXED, work_id="fu-local-fixture01", name="Fixture",
             goal="New goal", context="", source="synthetic", next_deed="Review",
             created_utc="2026-01-01T00:00:00.000Z",
             updated_utc="2026-01-01T00:00:03.000Z")
    o.update(changes)
    return o


def encode(o, indent=None):
    return json.dumps(o, ensure_ascii=False, indent=indent).encode("utf-8")


class PriorBindingTests(unittest.TestCase):
    def setUp(self):
        self.new = fixture()
        self.raw = encode(self.new)
        self.prior = fixture(goal="Prior A", updated_utc="2026-01-01T00:00:01.000Z")

    def test_different_priors_bind_distinct_receipts(self):
        other = fixture(goal="Prior B", updated_utc="2026-01-01T00:00:02.000Z")
        a = reader.observe(self.raw, self.new, self.prior, prior_raw=encode(self.prior))
        b = reader.observe(self.raw, self.new, other, prior_raw=encode(other))
        self.assertEqual(a["comparison"], "NEWER_CLAIM_REVIEW_REQUIRED")
        self.assertEqual(a["comparison"], b["comparison"])
        self.assertNotEqual(a["prior_input"]["raw_sha256"], b["prior_input"]["raw_sha256"])
        self.assertNotEqual(a["prior_input"]["semantic_sha256"], b["prior_input"]["semantic_sha256"])
        self.assertNotEqual(a, b)

    def test_no_prior_is_explicit(self):
        obs = reader.observe(self.raw, self.new)
        self.assertIsNone(obs["comparison"])
        self.assertEqual(obs["prior_input"], dict(present=False, raw_sha256=None,
                         semantic_sha256=None, work_id=None, raw_binding="NO_PRIOR_SUPPLIED"))

    def test_legacy_object_only_api_never_invents_raw_hash(self):
        obs = reader.observe(self.raw, self.new, self.prior)
        self.assertTrue(obs["prior_input"]["present"])
        self.assertIsNone(obs["prior_input"]["raw_sha256"])
        self.assertEqual(obs["prior_input"]["raw_binding"], "OBJECT_ONLY_RAW_UNKNOWN")
        self.assertEqual(obs["prior_input"]["semantic_sha256"], reader.semantic(self.prior))

    def test_mismatched_or_orphan_raw_input_refused(self):
        with self.assertRaisesRegex(ValueError, "PRIOR_RAW_OBJECT_MISMATCH"):
            reader.observe(self.raw, self.new, self.prior, prior_raw=encode(fixture(goal="Other")))
        with self.assertRaisesRegex(ValueError, "PRIOR_RAW_WITHOUT_OBJECT"):
            reader.observe(self.raw, self.new, prior_raw=encode(self.prior))
        with self.assertRaisesRegex(ValueError, "PRIOR_RAW_TYPE"):
            reader.observe(self.raw, self.new, self.prior, prior_raw="not bytes")

    def test_prior_format_changes_raw_not_semantic_identity(self):
        compact, formatted = encode(self.prior), encode(self.prior, indent=2)
        a = reader.observe(self.raw, self.new, self.prior, prior_raw=compact)
        b = reader.observe(self.raw, self.new, self.prior, prior_raw=formatted)
        self.assertNotEqual(a["prior_input"]["raw_sha256"], b["prior_input"]["raw_sha256"])
        self.assertEqual(a["prior_input"]["semantic_sha256"], b["prior_input"]["semantic_sha256"])
        self.assertEqual(a["comparison"], b["comparison"])

    def test_classification_and_authority_stable_for_all_relations(self):
        cases = [(self.new, "EXACT_SEMANTIC_REPLAY"),
                 (self.prior, "NEWER_CLAIM_REVIEW_REQUIRED"),
                 (fixture(updated_utc="2026-01-01T00:00:04.000Z"), "HOLD_APPARENTLY_OLDER"),
                 (fixture(goal="Conflict"), "HOLD_SAME_TIME_CONFLICT"),
                 (fixture(work_id="fu-local-another"), "DIFFERENT_WORK_REVIEW"),
                 (fixture(created_utc="2025-01-01T00:00:00.000Z"), "HOLD_CREATION_CONFLICT")]
        original = copy.deepcopy(self.new)
        for prior, expected in cases:
            with self.subTest(expected=expected):
                obs = reader.observe(self.raw, self.new, prior, prior_raw=encode(prior))
                self.assertEqual(obs["comparison"], expected)
                self.assertEqual(obs["authority"], "NONE")
                for key in ("receiver_ack", "executed", "automatic_adoption", "source_truth_verified",
                            "independent_host_verified", "secure_deletion"):
                    self.assertIs(obs[key], False)
        self.assertEqual(self.new, original)

    def cli(self, *args):
        flags = ["-O"] if sys.flags.optimize else []
        return subprocess.run([sys.executable, *flags, "-B", str(Path(reader.__file__)), *map(str, args)],
                              text=True, capture_output=True, timeout=10)

    def test_cli_binds_exact_both_input_bytes_and_preserves_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            new_path, prior_path = root/"new.json", root/"prior.json"
            new_raw = encode(fixture(goal="研究 café"), indent=1)
            prior_raw = encode(self.prior, indent=3) + b"\n"
            new_path.write_bytes(new_raw); prior_path.write_bytes(prior_raw)
            result = self.cli(new_path, "--prior", prior_path)
            self.assertEqual(result.returncode, 0, result.stderr)
            obs = json.loads(result.stdout)
            self.assertEqual(obs["raw_sha256"], hashlib.sha256(new_raw).hexdigest())
            self.assertEqual(obs["semantic_sha256"], reader.semantic(reader.parse(new_raw)))
            self.assertEqual(obs["prior_input"]["raw_sha256"], hashlib.sha256(prior_raw).hexdigest())
            self.assertEqual(obs["prior_input"]["semantic_sha256"], reader.semantic(reader.parse(prior_raw)))
            self.assertEqual(obs["prior_input"]["work_id"], self.prior["work_id"])
            self.assertEqual(obs["prior_input"]["raw_binding"], "MATCHED_PARSED_PRIOR")
            self.assertEqual(new_path.read_bytes(), new_raw)
            self.assertEqual(prior_path.read_bytes(), prior_raw)
            self.assertEqual(set(root.iterdir()), {new_path, prior_path})

    def test_cli_no_prior_and_unreadable_prior(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory)/"new.json"; p.write_bytes(self.raw)
            result = self.cli(p)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(json.loads(result.stdout)["prior_input"]["raw_binding"], "NO_PRIOR_SUPPLIED")
            result = self.cli(p, "--prior", Path(directory)/"absent.json")
            self.assertEqual(result.returncode, 2)
            obs = json.loads(result.stdout)
            self.assertEqual(obs["state"], "HOLD_INVALID_OR_UNREADABLE")
            self.assertFalse(obs["receiver_ack"])
            self.assertNotIn(directory, result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
