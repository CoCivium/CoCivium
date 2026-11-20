#!/usr/bin/env python3
"""Negative controls for independent_browser_check.cjs: every planted defect must be detected,
and WCAG 2.5.8's spacing exception must both fail crowded targets and pass an isolated one.
Run: CHROME=/usr/bin/google-chrome NODE_PATH=<dir with puppeteer-core> python3 -I -B test_independent_browser_check.py
Skips (does not pass) when Chrome or puppeteer-core is unavailable."""
import json
import os
import shutil
import subprocess
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium")


def run_neg():
    out = tempfile.mkdtemp(prefix="w08-neg-")
    p = subprocess.run(["node", os.path.join(HERE, "independent_browser_check.cjs"), CHROME, out,
                        "neg=%s:index.html" % os.path.join(HERE, "negative_control")],
                       capture_output=True, timeout=300, env=dict(os.environ))
    if p.returncode:
        raise RuntimeError(p.stderr.decode()[-400:])
    with open(os.path.join(out, "INDEPENDENT_BROWSER_CHECK_R0.json")) as fh:
        return json.load(fh)["sites"]["neg"]


@unittest.skipUnless(CHROME and shutil.which("node"), "Chrome/node unavailable: SKIP is not PASS")
class NegativeControl(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.site = run_neg()
        cls.a = cls.site["runs"]["390"]

    def test_document_structure_defects(self):
        a = self.a
        self.assertIsNone(a["lang"])
        self.assertEqual(a["h1"], 2)
        self.assertIn("h1->h4", a["headingSkips"])
        self.assertEqual(a["landmarks"]["main"], 0)
        self.assertFalse(a["skipLink"])

    def test_layout_and_contrast(self):
        self.assertGreater(self.a["scrollWidth"], self.a["innerWidth"])
        self.assertTrue(any("low contrast" in f["text"] for f in self.a["contrast"]["fails"]))

    def test_links_images_privacy(self):
        a, s = self.a, self.site
        self.assertEqual(sorted(a["brokenAnchors"]), ["#missing", "#x"])
        self.assertEqual(a["insecureLinks"], ["http://example.com/x"])
        self.assertEqual(a["relativeLinkStatus"].get("gone.html"), 404)
        self.assertIn("/nope.png", s["missingLocalResources"])
        self.assertEqual(len(a["imgNoAlt"]), 1)
        self.assertIn("tracker.example.net", a["blockedOffHostRequests"])
        self.assertTrue(s["sourceLeaks"])

    def test_focus_visibility(self):
        self.assertGreaterEqual(len(self.a["focus"]["invisibleFocus"]), 1)

    def test_target_size_spacing_exception_both_ways(self):
        by = {(t["text"]): t["sc258"] for t in self.a["smallTargets"]}
        self.assertEqual(by.get("x"), "FAIL")
        self.assertEqual(by.get("y"), "FAIL")
        self.assertEqual(by.get("z"), "PASS_SPACING_EXCEPTION")


if __name__ == "__main__":
    unittest.main(verbosity=1)
