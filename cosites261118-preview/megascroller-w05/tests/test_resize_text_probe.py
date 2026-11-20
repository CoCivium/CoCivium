"""Falsifiability test for resize_text_r0.cjs. Needs node + playwright-core + Chrome; skips otherwise.

Env: NODE_PATH (where playwright-core is installed), CHROME_PATH (browser executable).
"""
import json
import os
import shutil
import subprocess
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROBE = HERE.parent / "resize_text_r0.cjs"
FIX = HERE / "fixtures"


def run(*pairs, env_extra=None):
    env = dict(os.environ, RESIZE_PROBE_FAIL_ON="overflow", **(env_extra or {}))
    r = subprocess.run(["node", str(PROBE), *pairs], capture_output=True, text=True, env=env, timeout=180)
    return r.returncode, (json.loads(r.stdout) if r.stdout.strip() else None), r.stderr


@unittest.skipUnless(shutil.which("node"), "node not available")
class TestResizeProbe(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        code, cls.rep, err = run("bad", str(FIX / "resize_bad.html"), "good", str(FIX / "resize_good.html"))
        if code == 2:
            raise unittest.SkipTest("probe could not start browser: " + err[-200:])
        cls.code = code
        cls.sites = {s["label"]: s for s in cls.rep["sites"]}

    def test_bad_fixture_is_flagged(self):
        bad = self.sites["bad"]
        self.assertTrue(any("reflow320/browser" in f and "overflow" in f for f in bad["findings"]), bad["findings"])
        self.assertTrue(any("browser text-size setting did not double" in f for f in bad["findings"]))
        self.assertTrue(any(r["clipped_text_elements"] for r in bad["results"] if r["mode"] != "base"))

    def test_good_fixture_is_clean(self):
        self.assertEqual(self.sites["good"]["findings"], [])
        self.assertTrue(self.sites["good"]["text_scaled"])

    def test_exit_code_and_identity(self):
        self.assertEqual(self.code, 1)
        for s in self.rep["sites"]:
            self.assertRegex(s["git_blob_sha1"], r"^[0-9a-f]{40}$")
        self.assertEqual(sum(r["blocked_requests"] for s in self.rep["sites"] for r in s["results"]), 0)

    def test_remedy_injection_clears_bad_fixture(self):
        css = "body{font-size:100%;overflow-wrap:break-word;hyphens:auto} .box{height:auto;overflow:visible;width:auto;max-width:100%}"  # a fixed-width-only partial fix still fails (verified)
        code, rep, _ = run("bad", str(FIX / "resize_bad.html"), env_extra={"RESIZE_PROBE_INJECT_CSS": css})
        self.assertEqual(code, 0, rep["sites"][0]["findings"])
        self.assertEqual(rep["injected_remedy_css"], css)


if __name__ == "__main__":
    unittest.main(verbosity=2)
