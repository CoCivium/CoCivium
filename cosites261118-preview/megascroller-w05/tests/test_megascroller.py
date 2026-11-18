"""Stdlib-only tests for the W05 MegaScroller prototype and its reusable checker.

Run:  python3 -I cosites261118-preview/megascroller-w05/tests/test_megascroller.py
"""
import re
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE_DIR = HERE.parent
PAGE = PAGE_DIR / "index.html"
REPO_ROOT = PAGE_DIR.parent.parent
sys.path.insert(0, str(PAGE_DIR))

import a11y_check as ac  # noqa: E402

SOURCE_BLOBS = {
    "golden-braid": "3c57cf584df3d3046f5d44956d035df225d58444",
    "release-rail": "484963e0833578f910cc9c07f95f9caf002d04ca",
}


class TestPrototype(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = PAGE.read_text(encoding="utf-8")
        cls.p = ac.parse(cls.text)

    def test_heading_order_has_no_skipped_levels(self):
        self.assertEqual(ac.heading_problems(self.p), [])

    def test_every_disclosure_has_unique_summary_label(self):
        self.assertGreater(len(self.p.details), 0)
        self.assertEqual(ac.disclosure_problems(self.p), [])

    def test_no_motion_without_reduced_motion_guard(self):
        self.assertEqual(ac.motion_problems(self.p, base=PAGE_DIR), [])

    def test_every_image_has_alt(self):
        self.assertEqual(ac.image_problems(self.p), [])

    def test_svg_images_carry_title(self):
        for img in self.p.images:
            src = img.get("src", "")
            if src.endswith(".svg") and not re.match(r"^[a-z]+:", src):
                self.assertRegex((PAGE_DIR / src).read_text(encoding="utf-8"), r"<title[^>]*>\s*\S")

    def test_three_depths_per_section(self):
        sections = re.findall(r'<section aria-labelledby="([^"]+)">(.*?)</section>', self.text, re.S)
        self.assertGreaterEqual(len(sections), 3)
        for sid, body in sections:
            if sid == "sources":
                continue
            self.assertIn('class="summary"', body, sid)
            self.assertRegex(body, r'<details class="explain"', sid)
            self.assertRegex(body, r'<details class="evidence"', sid)

    def test_works_without_javascript(self):
        self.assertEqual(self.p.scripts, 0)
        self.assertEqual(self.p.handlers, [], "inline event handlers imply JS")

    def test_small_screen_basics(self):
        self.assertEqual(self.p.lang, "en")
        self.assertIn("width=device-width", self.p.viewport or "")
        css = "\n".join(self.p.styles)
        for m in re.finditer(r"(?<![\w-])(?:min-)?width\s*:\s*(\d+)px", css):
            self.assertLessEqual(int(m.group(1)), 320, m.group(0))
        self.assertIn("overflow-wrap", css)

    def test_noindex_for_unreleased_candidate(self):
        self.assertRegex(self.text, r'<meta name="robots" content="noindex')

    def test_quotes_match_pinned_sources(self):
        try:
            sources = {
                k: subprocess.run(["git", "-C", str(REPO_ROOT), "cat-file", "-p", b],
                                  capture_output=True, text=True, check=True).stdout
                for k, b in SOURCE_BLOBS.items()
            }
        except (OSError, subprocess.CalledProcessError):
            self.skipTest("source blobs not available in this checkout")
        self.assertGreater(len(self.p.quotes), 0)
        for key, quote in self.p.quotes:
            self.assertIn(quote, " ".join(sources[key].split()), f"{key}: not a verbatim quote")

    def test_cli_exit_code(self):
        r = subprocess.run([sys.executable, "-I", str(PAGE_DIR / "a11y_check.py"), str(PAGE)],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


def problems(snippet):
    p = ac.parse(snippet)
    return (ac.heading_problems(p) if re.search(r"<h\d|role=\"heading", snippet) else []) + \
        ac.disclosure_problems(p) + ac.motion_problems(p) + ac.image_problems(p)


# Each must be flagged. Cycle 3 falsification found the first nine slipped past the cycle 1 checker.
MUST_FAIL = {
    "reduce block that neutralises nothing":
        "<style>@media (prefers-reduced-motion: reduce){.x{color:red}} .a{animation:spin 1s infinite}</style>",
    "vendor-prefixed animation": "<style>.a{-webkit-animation:spin 1s infinite}</style>",
    "transition-duration longhand": "<style>.a{transition-duration:2s}</style>",
    "animation-duration longhand": "<style>.a{animation-duration:2s}</style>",
    "SVG SMIL animate": '<svg><circle><animate attributeName="r" dur="1s"/></circle></svg>',
    "remote webp may animate": '<img src="https://x.test/a.webp" alt="x">',
    "role=heading skip": '<h1>a</h1><div role="heading" aria-level="4">b</div>',
    "meta refresh": '<meta http-equiv="refresh" content="5">',
    "duplicate summary labels": "<details><summary>More</summary>a</details><details><summary>More</summary>b</details>",
    "skipped heading": "<h1>a</h1><h3>b</h3>",
    "missing h1": "<h2>a</h2>",
    "details without summary": "<details><p>x</p></details>",
    "empty summary": "<details><summary> </summary><p>x</p></details>",
    "summary not first child": "<details><div><summary>x</summary></div></details>",
    "autoplay": '<video src="a.mp4" AUTOPLAY></video>',
    "unguarded animation": "<style>.a{animation:spin 1s infinite}</style>",
    "unguarded smooth scroll": "<style>html{scroll-behavior:smooth}</style>",
    "comment-hidden guard": "<style>/* @media (prefers-reduced-motion: no-preference){ */ .a{animation:spin 1s}</style>",
    "inline style animation": '<p style="animation: spin 1s infinite">x</p>',
    "missing alt": '<img src="x.png">',
    "empty alt not decorative": '<img src="x.png" alt="">',
    "marquee": "<marquee>x</marquee>",
}

MUST_PASS = {
    "no-preference guard":
        "<style>@media (prefers-reduced-motion: no-preference){.a{transition:transform 1s}}</style>",
    "not-reduce guard is equivalent":
        "<style>@media not (prefers-reduced-motion: reduce){.a{animation:spin 1s}}</style>",
    "real reduce neutraliser":
        "<style>.a{transition:opacity .2s}@media (prefers-reduced-motion: reduce){*{transition:none!important}}</style>",
    "decorative image": '<img src="x.png" alt="" role="presentation">',
    "aria-hidden decorative image": '<img src="x.png" alt="" aria-hidden="true">',
    "heading text from img alt": '<h1><img src="l.png" alt="CoCivium"></h1>',
    "transition: none": "<style>.a{transition:none}</style>",
}


class TestCheckerIsFalsifiable(unittest.TestCase):
    def test_known_bad_markup_is_flagged(self):
        for name, snippet in MUST_FAIL.items():
            with self.subTest(name):
                self.assertTrue(problems(snippet), f"checker missed: {name}")

    def test_known_good_markup_is_not_flagged(self):
        for name, snippet in MUST_PASS.items():
            with self.subTest(name):
                self.assertEqual(problems(snippet), [], name)

    def test_page_mutations_are_caught(self):
        """Break the real page in specific ways; each mutant must fail."""
        text = PAGE.read_text(encoding="utf-8")
        mutants = {
            "skip h2->h4": text.replace('<h2 id="operators">', '<h4 id="operators">', 1)
                               .replace("3. Relational operators</h2>", "3. Relational operators</h4>", 1),
            "drop alt": re.sub(r'\salt="[^"]*"', "", text, count=1),
            "unguard transition": text.replace("@media (prefers-reduced-motion: no-preference) {", "@media all {", 1),
            "empty a summary": text.replace("<summary>Explanation: the central hypothesis</summary>", "<summary></summary>", 1),
        }
        for name, m in mutants.items():
            with self.subTest(name):
                self.assertNotEqual(m, text, f"mutation did not apply: {name}")
                p = ac.parse(m)
                found = (ac.heading_problems(p) + ac.disclosure_problems(p)
                         + ac.motion_problems(p, base=PAGE_DIR) + ac.image_problems(p))
                self.assertTrue(found, f"mutant survived: {name}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
