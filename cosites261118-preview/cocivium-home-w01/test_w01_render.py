"""W01 rendered-page checks (C3-J1). Optional: skips unless Playwright and Chrome are present.

Run: python3 cosites261118-preview/cocivium-home-w01/test_w01_render.py
     W01_PAGE=/path/other.html python3 ...   # falsify another candidate with the same checks

Renders the page offline (network aborted, file:// only) at 1200px and 375px and checks:
no horizontal overflow; every in-page anchor has a target; every link has a name;
keyboard Tab reaches every link with a visible focus outline; heading levels never skip;
text contrast >= WCAG AA; every link box >= 24px tall at 375px (stricter than WCAG 2.5.8, which allows
spacing/inline exceptions; axe target-size is the conformance check, see c4j5/);
external links are commit-pinned (40-hex), never mutable branch refs.
"""
import os
import re
import shutil
import unittest
from pathlib import Path

PAGE = Path(os.environ.get("W01_PAGE", Path(__file__).with_name("index.html"))).resolve()
CHROME = os.environ.get("W01_CHROME") or shutil.which("google-chrome") or shutil.which("chromium")

try:
    from playwright.sync_api import sync_playwright
except ImportError:  # pragma: no cover
    sync_playwright = None

PROBE = """() => {
 const hex=s=>'#'+s.match(/\\d+/g).slice(0,3).map(x=>(+x).toString(16).padStart(2,'0')).join('');
 const bg=e=>{while(e){const b=getComputedStyle(e).backgroundColor;if(b&&!b.startsWith('rgba(0, 0, 0, 0)')&&b!=='transparent')return hex(b);e=e.parentElement}return '#ffffff'};
 const vis=e=>e.getClientRects().length>0;
 const texts=[...document.querySelectorAll('p,li,a,small,h1,h2,h3,strong,span')].filter(vis)
   .filter(e=>!e.classList.contains('skip'))
   .map(e=>({fg:hex(getComputedStyle(e).color),bg:bg(e),size:parseFloat(getComputedStyle(e).fontSize),txt:e.textContent.trim().slice(0,30)}));
 const links=[...document.querySelectorAll('a')].map(a=>{const r=a.getBoundingClientRect();
   return {href:a.getAttribute('href'),name:a.textContent.trim(),h:r.height,skip:a.classList.contains('skip')}});
 return {texts,links,heads:[...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h=>+h.tagName[1]),
   ids:[...document.querySelectorAll('[id]')].map(e=>e.id),
   overflow:document.documentElement.scrollWidth-document.documentElement.clientWidth};
}"""


def _lum(c):
    v = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    v = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


def _ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


@unittest.skipIf(sync_playwright is None or not CHROME, "Playwright or Chrome not available")
class W01Rendered(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data, cls.focus = {}, {}
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
            for name, (w, h) in (("desktop", (1200, 900)), ("mobile", (375, 740))):
                pg = b.new_page(viewport={"width": w, "height": h})
                pg.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort())
                pg.goto(PAGE.as_uri())
                d = pg.evaluate(PROBE)
                seen = []
                for _ in range(len(d["links"]) + 2):
                    pg.keyboard.press("Tab")
                    seen.append(pg.evaluate("() => { const a=document.activeElement, s=getComputedStyle(a);"
                                            " return {tag:a.tagName, href:a.getAttribute('href'), name:a.textContent.trim(),"
                                            " outline:s.outlineStyle, w:parseFloat(s.outlineWidth)} }"))
                cls.data[name], cls.focus[name] = d, seen
                pg.close()
            b.close()

    def each(self):
        return self.data.items()

    def test_no_horizontal_overflow(self):
        for vp, d in self.each():
            with self.subTest(vp=vp):
                self.assertLessEqual(d["overflow"], 0)

    def test_anchors_and_names(self):
        for vp, d in self.each():
            for l in d["links"]:
                with self.subTest(vp=vp, href=l["href"]):
                    self.assertTrue(l["name"])
                    if l["href"].startswith("#"):
                        self.assertIn(l["href"][1:], d["ids"])

    def test_keyboard_reaches_every_link_with_visible_focus(self):
        for vp, d in self.each():
            names = [l["name"] for l in d["links"]]
            got = [f["name"] for f in self.focus[vp] if f["tag"] == "A"]
            with self.subTest(vp=vp):
                self.assertEqual(got[:len(names)], names)
                for f in self.focus[vp]:
                    if f["tag"] == "A":
                        self.assertNotEqual(f["outline"], "none", f["name"])
                        self.assertGreaterEqual(f["w"], 2, f["name"])

    def test_heading_levels_do_not_skip(self):
        for vp, d in self.each():
            with self.subTest(vp=vp):
                self.assertEqual(d["heads"].count(1), 1)
                self.assertTrue(all(b - a <= 1 for a, b in zip(d["heads"], d["heads"][1:])), d["heads"])

    def test_rendered_contrast_aa(self):
        for vp, d in self.each():
            for t in d["texts"]:
                need = 3.0 if t["size"] >= 24 else 4.5
                with self.subTest(vp=vp, txt=t["txt"]):
                    self.assertGreaterEqual(_ratio(t["fg"], t["bg"]), need)

    def test_mobile_link_targets_at_least_24px(self):
        for l in self.data["mobile"]["links"]:
            if l["skip"]:
                continue
            with self.subTest(name=l["name"]):
                self.assertGreaterEqual(l["h"], 24)

    def test_external_links_commit_pinned(self):
        for l in self.data["desktop"]["links"]:
            if l["href"].startswith("#"):
                continue
            with self.subTest(href=l["href"]):
                self.assertRegex(l["href"], r"^https://github\.com/CoCivium/[^/]+/blob/[0-9a-f]{40}/")


if __name__ == "__main__":
    unittest.main(verbosity=2)
