"""W01 front-door checks (stdlib unittest only).

Run: python3 cosites261118-preview/cocivium-home-w01/test_w01.py

Every external href must be a commit-pinned GitHub blob URL whose
(repo, commit, path) appears in VERIFIED below. Each entry was checked
with `git cat-file -e <commit>:<path>` on 2026-11-18. If the environment
variable W01_GIT_DIRS is set (e.g. "CoCivium=/x/CoCivium/.git,CoAcademy=/x/CoAcademy.git"),
the test re-runs `git cat-file -e` live for every repo listed there.
"""
import os
import re
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path

PAGE = Path(__file__).with_name("index.html")

COCIVIUM = "090c532627cd014e6c41355ddd70b90a56cc03ff"  # main; same blobs as candidate a07f154
COACADEMY = "615b0e99ad4fb9ad2f126d71be0d57da82f98937"
COPOLITIC = "0fb29d921fb95b1d2aad055dbac792d0139086a1"
INSEED = "1d0964637c68b49ef4274c5e48d034e148f1897a"

VERIFIED = {
    ("CoCivium", COCIVIUM, "README.md"),
    ("CoCivium", COCIVIUM, "START_HERE.md"),
    ("CoCivium", COCIVIUM, "docs/Onramp/COCIVIA_FIRST_USE_R0.md"),
    ("CoCivium", COCIVIUM, "examples/coprecursor/README.md"),
    ("CoCivium", COCIVIUM, "examples/coprecursor/index.html"),
    ("CoCivium", COCIVIUM, "CONTRIBUTING.md"),
    ("CoCivium", COCIVIUM, "SECURITY.md"),
    ("CoAcademy", COACADEMY, "docs/relay/README.md"),
    ("CoAcademy", COACADEMY, "docs/relay/index.html"),
    ("CoAcademy", COACADEMY, "docs/civic-integrity/index.html"),
    ("CoAcademy", COACADEMY, "docs/civic-integrity/BRIEF_FOR_REVIEWERS_R0.md"),
    ("CoAcademy", COACADEMY, "docs/civic-integrity/POST_ELECTION_CONTINUITY_R0.md"),
    ("CoPolitic-site", COPOLITIC, "README.md"),
    ("InSeed", INSEED, "README.md"),
}

BLOB = re.compile(r"^https://github\.com/CoCivium/([A-Za-z0-9_.-]+)/blob/([0-9a-f]{40})/(.+)$")


class _Scan(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs, self.ids, self.tags, self.links = [], set(), [], []
        self._a = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append(tag)
        if a.get("id"):
            self.ids.add(a["id"])
        if "href" in a and tag == "a":
            self.hrefs.append(a["href"])
            self._a = [a["href"], ""]
        elif "href" in a:
            self.hrefs.append(a["href"])

    def handle_data(self, data):
        if self._a is not None:
            self._a[1] += data

    def handle_endtag(self, tag):
        if tag == "a" and self._a is not None:
            self.links.append(tuple(self._a))
            self._a = None


def scan():
    s = _Scan()
    s.feed(PAGE.read_text(encoding="utf-8"))
    return s


class W01FrontDoor(unittest.TestCase):
    def setUp(self):
        self.s = scan()
        self.html = PAGE.read_text(encoding="utf-8")

    def test_has_links(self):
        self.assertGreaterEqual(len(self.s.hrefs), 10)

    def test_every_href_resolves(self):
        for href in self.s.hrefs:
            with self.subTest(href=href):
                if href.startswith("#"):
                    self.assertIn(href[1:], self.s.ids, "in-page anchor target missing")
                    continue
                m = BLOB.match(href)
                self.assertIsNotNone(m, "not a commit-pinned CoCivium blob URL")
                self.assertIn(m.groups(), VERIFIED, "path not in verified set")

    def test_explore_the_idea_is_a_link(self):
        texts = {t.strip(): h for h, t in self.s.links}
        self.assertIn("Explore the idea", texts)
        self.assertEqual(texts["Explore the idea"], "#explore")

    def test_reaches_each_required_source(self):
        repos = {BLOB.match(h).group(1) for h in self.s.hrefs if BLOB.match(h)}
        self.assertTrue({"CoCivium", "CoAcademy", "CoPolitic-site", "InSeed"} <= repos)
        paths = {BLOB.match(h).group(3) for h in self.s.hrefs if BLOB.match(h)}
        self.assertTrue(any(p.startswith("docs/relay/") for p in paths))
        self.assertTrue(any(p.startswith("docs/civic-integrity/") for p in paths))

    def test_no_script_form_or_analytics(self):
        low = self.html.lower()
        self.assertNotIn("script", self.s.tags)
        self.assertNotIn("<script", low)
        self.assertNotIn("form", self.s.tags)
        self.assertNotIn("iframe", self.s.tags)
        self.assertNotRegex(low, r"\bon[a-z]+\s*=")
        # Markers are checked in markup only (tags and attributes), not visible prose:
        # C4-J6 found "plausible" (the analytics vendor) as an ordinary English word in R2 text.
        markup = " ".join(re.findall(r"<[^>]+>", low))
        for marker in ("google-analytics", "googletagmanager", "gtag(", "plausible.io", "matomo", "javascript:"):
            self.assertNotIn(marker, markup)

    def test_exactly_one_h1(self):
        self.assertEqual(self.s.tags.count("h1"), 1)

    def test_status_note_present(self):
        self.assertIn("NOT PUBLICLY DEPLOYED", self.html)
        self.assertIn("status", self.s.ids)
        self.assertIn("noindex", self.html)

    def test_link_text_is_meaningful_and_unique(self):
        seen = {}
        for href, text in self.s.links:
            t = " ".join(text.split())
            with self.subTest(text=t):
                self.assertTrue(t, "empty link text")
                self.assertNotIn(t.lower(), {"here", "click here", "link", "more", "page source", "read more"})
                if t in seen:
                    self.assertEqual(seen[t], href, "same text, different destinations")
                seen[t] = href

    def test_nav_labels_match_headings(self):
        # Each in-page nav link should carry the heading text of its target section.
        html = self.html
        for target, label in re.findall(r'<li><a href="#([a-z-]+)">([^<]+)</a></li>', html):
            with self.subTest(target=target):
                m = re.search(r'<section id="%s">\s*<h2>([^<]+)</h2>' % re.escape(target), html)
                self.assertIsNotNone(m)
                self.assertEqual(m.group(1).strip(), label.strip())

    def test_document_basics(self):
        self.assertRegex(self.html, r'<html lang="en">')
        self.assertIn('name="viewport"', self.html)
        self.assertIn("<title>", self.html)

    def test_text_contrast_wcag_aa(self):
        def lum(h):
            c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
            return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

        def ratio(a, b):
            x, y = sorted((lum(a), lum(b)), reverse=True)
            return (x + 0.05) / (y + 0.05)

        bg, aside = "#101b2b", "#1d3044"
        for fg, back in (("#f0f5fb", bg), ("#9cdeef", bg), ("#c1d0dc", bg), ("#f0f5fb", aside), ("#e6c06e", bg)):
            with self.subTest(fg=fg, bg=back):
                self.assertIn(fg, self.html)
                self.assertGreaterEqual(ratio(fg, back), 4.5)

    def test_link_target_size_css(self):
        # Falsifier C3-J1 (2026-11-18): at 375px, 17 links rendered under 24px tall (WCAG 2.5.8).
        # Rendered check lives in test_w01_render.py; this guards the CSS fix with stdlib only.
        self.assertIn("main a:not(.cta){padding:3px 0}", self.html)
        self.assertIn("nav a{display:inline-block;min-height:24px;min-width:24px}", self.html)

    def test_pins_on_default_branch_when_available(self):
        # Falsifier found 2026-11-18: commit a07f154 exists only on a candidate branch,
        # so links pinned to it would break if that branch were deleted. Pins must be
        # reachable from the repository's default branch.
        spec = os.environ.get("W01_GIT_DIRS", "")
        dirs = dict(p.split("=", 1) for p in spec.split(",") if "=" in p)
        defaults = dict(p.split("=", 1) for p in os.environ.get("W01_DEFAULT_REFS", "").split(",") if "=" in p)
        if not (dirs and defaults):
            self.skipTest("W01_GIT_DIRS / W01_DEFAULT_REFS not set")
        for repo, sha in sorted({(r, s) for r, s, _ in VERIFIED}):
            if repo in dirs and repo in defaults:
                with self.subTest(repo=repo):
                    r = subprocess.run(["git", "--git-dir", dirs[repo], "merge-base", "--is-ancestor", sha, defaults[repo]])
                    self.assertEqual(r.returncode, 0, f"{sha} not reachable from {defaults[repo]}")

    def test_live_cat_file_when_available(self):
        spec = os.environ.get("W01_GIT_DIRS", "")
        dirs = dict(p.split("=", 1) for p in spec.split(",") if "=" in p)
        if not dirs:
            self.skipTest("W01_GIT_DIRS not set; VERIFIED manifest used")
        for repo, sha, path in sorted(VERIFIED):
            if repo not in dirs:
                continue
            with self.subTest(repo=repo, path=path):
                r = subprocess.run(["git", "--git-dir", dirs[repo], "cat-file", "-e", f"{sha}:{path}"])
                self.assertEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
