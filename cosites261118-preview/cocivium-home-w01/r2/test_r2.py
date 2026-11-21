"""R2 checks: reuse every W01 stdlib check against r2/index.html (stdlib unittest only).

Run: python3 cosites261118-preview/cocivium-home-w01/r2/test_r2.py
Same env vars as ../test_w01.py (W01_GIT_DIRS, W01_DEFAULT_REFS) enable live git checks.
"""
import importlib.util
import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("test_w01", HERE.parent / "test_w01.py")
w01 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w01)
w01.PAGE = HERE / "index.html"


class R2(w01.W01FrontDoor):
    # W01-specific CSS guard does not apply verbatim; R2's own guard is below.
    def test_nav_labels_match_headings(self):
        # Deliberate divergence from W01: R2 keeps R1's short header labels (Start, Method, ...).
        # Guard instead: every nav label is non-empty and its target section has an h2.
        for target, label in re.findall(r'<li><a href="#([a-z-]+)">([^<]+)</a></li>', self.html):
            with self.subTest(target=target):
                self.assertTrue(label.strip())
                self.assertRegex(self.html, r'<section id="%s">\s*<h2>[^<]+</h2>' % re.escape(target))

    def test_link_target_size_css(self):
        self.assertIn("nav a{display:inline-block;min-height:24px", self.html)
        self.assertIn("main a:not(.action),footer a{padding:3px 0}", self.html)

    def test_text_contrast_wcag_aa(self):
        # R2 uses R1's palette, not W01's; same >= 4.5:1 rule.
        def lum(h):
            c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
            return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

        def r(a, b):
            x, y = sorted((lum(a), lum(b)), reverse=True)
            return (x + 0.05) / (y + 0.05)

        pairs = [(fg, bg) for bg in ("#101b2b", "#1c3044") for fg in ("#f0f5fb", "#a9e6f2", "#c0cfdb", "#eacb83", "#f0cf7c")]
        for fg, bg in pairs:
            with self.subTest(fg=fg, bg=bg):
                self.assertIn(fg, self.html)
                self.assertGreaterEqual(r(fg, bg), 4.5)

    def test_r1_structure_preserved(self):
        for needle in ('aria-label="Primary navigation"', 'role="note"', "<ol>", "What remains unproven?"):
            with self.subTest(needle=needle):
                self.assertIn(needle, self.html)

    def test_header_nav_targets_cover_every_section(self):
        s = w01.scan()
        sections = set(re.findall(r'<section id="([^"]+)"', self.html))
        nav = {h[1:] for h in s.hrefs if h.startswith("#")}
        self.assertTrue(sections <= nav, sections - nav)

    def test_attribution_present(self):
        self.assertIn("946d766", self.html)


if __name__ == "__main__":
    unittest.main(verbosity=2, argv=[sys.argv[0]])
