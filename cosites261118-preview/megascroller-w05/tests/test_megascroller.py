"""Stdlib-only accessibility checks for the W05 MegaScroller prototype.

Run from anywhere:  python3 -m unittest -v path/to/test_megascroller.py
"""
import html.parser
import os
import re
import subprocess
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE_DIR = HERE.parent
PAGE = PAGE_DIR / "index.html"
REPO_ROOT = PAGE_DIR.parent.parent

SOURCE_BLOBS = {
    "golden-braid": "3c57cf584df3d3046f5d44956d035df225d58444",
    "release-rail": "484963e0833578f910cc9c07f95f9caf002d04ca",
}

MOTION_PROPS = re.compile(
    r"(?<![\w-])(animation(?:-name)?|transition(?:-property)?|scroll-behavior)\s*:\s*([^;}]+)",
    re.I,
)
NO_PREF = re.compile(r"@media[^{]*prefers-reduced-motion\s*:\s*no-preference[^{]*\{", re.I)
REDUCE = re.compile(r"@media[^{]*prefers-reduced-motion\s*:\s*reduce[^{]*\{", re.I)
INERT_VALUES = {"none", "auto", "0s", "0ms", "initial", "unset"}


class Page(html.parser.HTMLParser):
    """Collects the facts the checks need in one pass."""

    VOID = {"img", "meta", "link", "br", "hr", "input", "source", "track", "wbr", "area", "base", "col", "embed"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.headings = []          # (level, text)
        self.details = []           # dicts: first_child, summary_text
        self.images = []            # attrs dicts for <img>
        self.media = []             # (tag, attrs) for audio/video/marquee
        self.scripts = 0
        self.styles = []            # CSS text from <style>
        self.inline_styles = []     # style="" attribute values
        self.quotes = []            # (src_key, text)
        self.lang = None
        self.viewport = None
        self._stack = []
        self._heading = None
        self._summary = None
        self._style = None
        self._quote = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "meta" and a.get("name") == "viewport":
            self.viewport = a.get("content", "")
        if "style" in a and a["style"]:
            self.inline_styles.append(a["style"])
        # first element child of an open <details>
        if self._stack and self._stack[-1][0] == "details" and self._stack[-1][1]["first_child"] is None:
            self._stack[-1][1]["first_child"] = tag
        if re.fullmatch(r"h[1-6]", tag):
            self._heading = [int(tag[1]), ""]
        if tag == "details":
            d = {"first_child": None, "summary_text": ""}
            self.details.append(d)
            self._stack.append(("details", d))
            return
        if tag == "summary" and self._stack and self._stack[-1][0] == "details":
            self._summary = self._stack[-1][1]
        if tag == "img":
            self.images.append(a)
        if tag in ("audio", "video", "marquee", "blink"):
            self.media.append((tag, a))
        if tag == "script":
            self.scripts += 1
        if tag == "style":
            self._style = []
        if tag in ("blockquote", "pre") and "data-src" in a:
            self._quote = [a["data-src"], ""]
        if tag not in self.VOID:
            self._stack.append((tag, None))

    def handle_endtag(self, tag):
        if self._heading and tag == f"h{self._heading[0]}":
            self.headings.append((self._heading[0], self._heading[1].strip()))
            self._heading = None
        if tag == "summary":
            self._summary = None
        if tag == "style" and self._style is not None:
            self.styles.append("".join(self._style))
            self._style = None
        if tag in ("blockquote", "pre") and self._quote:
            self.quotes.append((self._quote[0], " ".join(self._quote[1].split())))
            self._quote = None
        while self._stack:
            t, _ = self._stack.pop()
            if t == tag:
                break

    def handle_data(self, data):
        if self._heading is not None:
            self._heading[1] += data
        if self._summary is not None:
            self._summary["summary_text"] += data
        if self._style is not None:
            self._style.append(data)
        if self._quote is not None:
            self._quote[1] += data


def parse(text):
    p = Page()
    p.feed(text)
    p.close()
    return p


def strip_blocks(css, opener):
    """Remove every block whose header matches `opener`, using brace matching."""
    out, i = [], 0
    while True:
        m = opener.search(css, i)
        if not m:
            out.append(css[i:])
            return "".join(out)
        out.append(css[i:m.start()])
        depth, j = 1, m.end()
        while j < len(css) and depth:
            depth += {"{": 1, "}": -1}.get(css[j], 0)
            j += 1
        i = j


def strip_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


# ---- the four required checks, as pure functions so they can be self-tested ----

def heading_problems(p):
    probs, prev = [], 0
    if not p.headings:
        return ["no headings"]
    if p.headings[0][0] != 1:
        probs.append(f"first heading is h{p.headings[0][0]}, expected h1")
    if sum(1 for lvl, _ in p.headings if lvl == 1) != 1:
        probs.append("expected exactly one h1")
    for lvl, text in p.headings:
        if prev and lvl > prev + 1:
            probs.append(f"skip h{prev} -> h{lvl} at {text!r}")
        if not text:
            probs.append(f"empty h{lvl}")
        prev = lvl
    return probs


def disclosure_problems(p):
    probs = []
    for n, d in enumerate(p.details, 1):
        if d["first_child"] != "summary":
            probs.append(f"details #{n}: first child is {d['first_child']!r}, not summary")
        elif not d["summary_text"].strip():
            probs.append(f"details #{n}: empty summary label")
    return probs


def motion_problems(p):
    probs = []
    for tag, a in p.media:
        if tag in ("marquee", "blink"):
            probs.append(f"<{tag}> is always animated")
        if "autoplay" in a:
            probs.append(f"<{tag}> has autoplay")
    for img in p.images:
        if re.search(r"\.(gif|apng)(\?|#|$)", img.get("src", ""), re.I):
            probs.append(f"animated image format without guard: {img.get('src')}")
    css_all = strip_comments("\n".join(p.styles))
    has_reduce_guard = bool(REDUCE.search(css_all))
    unguarded = strip_blocks(strip_blocks(css_all, NO_PREF), REDUCE)
    for prop, value in MOTION_PROPS.findall(unguarded + "\n" + ";".join(p.inline_styles)):
        v = value.strip().lower()
        if v in INERT_VALUES or v.startswith("none"):
            continue
        if not has_reduce_guard:
            probs.append(f"unguarded {prop}: {value.strip()}")
    return probs


def image_problems(p):
    probs = []
    for img in p.images:
        if "alt" not in img:
            probs.append(f"img without alt: {img.get('src')}")
        elif not img["alt"].strip() and img.get("role") not in ("presentation", "none"):
            probs.append(f"img with empty alt but not marked decorative: {img.get('src')}")
    return probs


class TestPrototype(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = PAGE.read_text(encoding="utf-8")
        cls.p = parse(cls.text)

    def test_heading_order_has_no_skipped_levels(self):
        self.assertEqual(heading_problems(self.p), [])

    def test_every_disclosure_has_summary_label(self):
        self.assertGreater(len(self.p.details), 0)
        self.assertEqual(disclosure_problems(self.p), [])

    def test_disclosure_labels_are_unique(self):
        labels = [" ".join(d["summary_text"].split()) for d in self.p.details]
        self.assertEqual(len(labels), len(set(labels)), "screen-reader users rely on distinct labels")

    def test_no_motion_without_reduced_motion_guard(self):
        self.assertEqual(motion_problems(self.p), [])

    def test_every_image_has_alt(self):
        self.assertEqual(image_problems(self.p), [])

    def test_svg_images_carry_title(self):
        for img in self.p.images:
            src = img.get("src", "")
            if src.endswith(".svg") and not src.startswith(("http:", "https:", "data:")):
                svg = (PAGE_DIR / src).read_text(encoding="utf-8")
                self.assertRegex(svg, r"<title[^>]*>\s*\S")

    def test_works_without_javascript(self):
        self.assertEqual(self.p.scripts, 0)
        self.assertNotRegex(self.text, r"\son[a-z]+\s*=", "inline event handlers imply JS")

    def test_small_screen_basics(self):
        self.assertEqual(self.p.lang, "en")
        self.assertIn("width=device-width", self.p.viewport or "")
        css = "\n".join(self.p.styles)
        # no fixed pixel widths wider than 320px outside of SVG intrinsic attributes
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
            norm = " ".join(sources[key].split())
            self.assertIn(quote, norm, f"{key}: not a verbatim quote")


class TestCheckersCatchFailures(unittest.TestCase):
    """The checks must fail on known-bad markup, or a green run means nothing."""

    def test_skipped_heading_detected(self):
        self.assertTrue(heading_problems(parse("<h1>a</h1><h3>b</h3>")))

    def test_missing_h1_detected(self):
        self.assertTrue(heading_problems(parse("<h2>a</h2>")))

    def test_details_without_summary_detected(self):
        self.assertTrue(disclosure_problems(parse("<details><p>x</p></details>")))

    def test_empty_summary_detected(self):
        self.assertTrue(disclosure_problems(parse("<details><summary> </summary><p>x</p></details>")))

    def test_autoplay_detected(self):
        self.assertTrue(motion_problems(parse('<video src="a.mp4" autoplay></video>')))

    def test_unguarded_animation_detected(self):
        self.assertTrue(motion_problems(parse("<style>.a{animation:spin 1s infinite}</style>")))

    def test_unguarded_smooth_scroll_detected(self):
        self.assertTrue(motion_problems(parse("<style>html{scroll-behavior:smooth}</style>")))

    def test_guarded_transition_passes(self):
        css = "<style>@media (prefers-reduced-motion: no-preference){.a{transition:transform 1s}}</style>"
        self.assertEqual(motion_problems(parse(css)), [])

    def test_missing_alt_detected(self):
        self.assertTrue(image_problems(parse('<img src="x.png">')))

    def test_empty_alt_without_decorative_role_detected(self):
        self.assertTrue(image_problems(parse('<img src="x.png" alt="">')))


if __name__ == "__main__":
    unittest.main(verbosity=2)
