#!/usr/bin/env python3
"""Stdlib-only static accessibility checks for CoCivium candidate pages.

Reusable on any static HTML page:

    python3 -I a11y_check.py page.html [page2.html ...]   # exit 1 if any problem

Checks (each is a pure function over a parsed page, so it can be self-tested):
  headings     one h1 first, no skipped levels (h1-h6 and role=heading/aria-level), none empty
  disclosures  every <details> starts with a non-empty <summary>; labels unique
  motion       no autoplay, marquee/blink, meta refresh, SVG SMIL, or animated image formats;
               CSS animation/transition/smooth-scroll only inside a no-preference guard,
               or neutralised by a real reduce block (also scans local SVG files)
  images       every <img> has alt; empty alt only with a decorative role or aria-hidden

What it cannot check: screen-reader output, real contrast in every theme, real devices,
reading comprehension. Passing means "no known static defect found", not "accessible".
"""
import html.parser
import re
import sys
from pathlib import Path

__all__ = ["parse", "heading_problems", "disclosure_problems", "motion_problems",
           "image_problems", "check_file"]

# --- CSS motion ---------------------------------------------------------------------------
MOTION_DECL = re.compile(
    r"(?<![\w-])(-(?:webkit|moz|o|ms)-)?"
    r"(animation(?:-name|-duration|-iteration-count)?|transition(?:-property|-duration)?|scroll-behavior)"
    r"\s*:\s*([^;}]+)", re.I)
# a guard block: (prefers-reduced-motion: no-preference) or not (prefers-reduced-motion: reduce)
NO_PREF = re.compile(
    r"@media[^{]*(?:prefers-reduced-motion\s*:\s*no-preference|\bnot\b[^{]*prefers-reduced-motion\s*:\s*reduce)[^{]*\{",
    re.I)
REDUCE = re.compile(r"@media(?![^{]*\bnot\b)[^{]*prefers-reduced-motion\s*:\s*reduce[^{]*\{", re.I)
INERT = re.compile(r"^(none|auto|0m?s|initial|unset|inherit|revert)(\s*!important)?$", re.I)
ANIMATED_EXT = re.compile(r"\.(gif|apng|webp|avif)(?:[?#]|$)", re.I)
SMIL_TAGS = {"animate", "animatetransform", "animatemotion", "set"}


def _family(prop):
    p = prop.lower()
    return "animation" if p.startswith("animation") else "transition" if p.startswith("transition") else "scroll"


def _strip_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def _blocks(css, opener):
    """Return (outside_text, [inside_texts]) for every block whose header matches opener."""
    out, inside, i = [], [], 0
    while True:
        m = opener.search(css, i)
        if not m:
            out.append(css[i:])
            return "".join(out), inside
        out.append(css[i:m.start()])
        depth, j = 1, m.end()
        while j < len(css) and depth:
            depth += {"{": 1, "}": -1}.get(css[j], 0)
            j += 1
        inside.append(css[m.end():j - 1])
        i = j


def css_motion_problems(css, where="css"):
    css = _strip_comments(css)
    rest, _guarded = _blocks(css, NO_PREF)
    rest, reduce_blocks = _blocks(rest, REDUCE)
    neutralised = set()
    for blk in reduce_blocks:
        for _pre, prop, val in MOTION_DECL.findall(blk):
            if INERT.match(val.strip()) or re.match(r"^0m?s\b", val.strip()):
                neutralised.add(_family(prop))
    probs = []
    for pre, prop, val in MOTION_DECL.findall(rest):
        v = val.strip()
        if INERT.match(v):
            continue
        if _family(prop) in neutralised:
            continue
        probs.append(f"{where}: unguarded {pre}{prop}: {v}")
    return probs


# --- HTML parsing --------------------------------------------------------------------------
class Page(html.parser.HTMLParser):
    VOID = {"img", "meta", "link", "br", "hr", "input", "source", "track", "wbr", "area",
            "base", "col", "embed", "param"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.headings, self.details, self.images, self.media = [], [], [], []
        self.scripts, self.styles, self.inline_styles, self.quotes = 0, [], [], []
        self.smil, self.meta_refresh, self.handlers = [], False, []
        self.lang = self.viewport = None
        self._stack, self._heading, self._summary, self._style, self._quote = [], None, None, None, None

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v if v is not None else "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "meta":
            if a.get("name", "").lower() == "viewport":
                self.viewport = a.get("content", "")
            if a.get("http-equiv", "").lower() == "refresh":
                self.meta_refresh = True
        self.handlers += [k for k in a if k.startswith("on")]
        if a.get("style"):
            self.inline_styles.append(a["style"])
        if self._stack and self._stack[-1][0] == "details" and self._stack[-1][1]["first_child"] is None:
            self._stack[-1][1]["first_child"] = tag
        level = None
        if re.fullmatch(r"h[1-6]", tag):
            level = int(tag[1])
        elif a.get("role") == "heading":
            level = int(a["aria-level"]) if a.get("aria-level", "").isdigit() else 2
        if level is not None and self._heading is None:
            self._heading = [level, "", tag]
        if tag in SMIL_TAGS:
            self.smil.append(tag)
        if tag == "img":
            self.images.append(a)
            if self._heading is not None:
                self._heading[1] += a.get("alt", "")
            if self._summary is not None:
                self._summary["summary_text"] += a.get("alt", "")
        if tag in ("audio", "video", "marquee", "blink"):
            self.media.append((tag, a))
        if tag == "script":
            self.scripts += 1
        if tag == "style":
            self._style = []
        if tag in ("blockquote", "pre") and "data-src" in a:
            self._quote = [a["data-src"], ""]
        if tag == "details":
            d = {"first_child": None, "summary_text": ""}
            self.details.append(d)
            self._stack.append(("details", d))
            return
        if tag == "summary" and self._stack and self._stack[-1][0] == "details":
            self._summary = self._stack[-1][1]
        if tag not in self.VOID:
            self._stack.append((tag, None))

    def handle_endtag(self, tag):
        if self._heading and tag == self._heading[2]:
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


# --- checks --------------------------------------------------------------------------------
def heading_problems(p):
    if not p.headings:
        return ["no headings"]
    probs, prev = [], 0
    if p.headings[0][0] != 1:
        probs.append(f"first heading is level {p.headings[0][0]}, expected 1")
    if sum(1 for lvl, _ in p.headings if lvl == 1) != 1:
        probs.append("expected exactly one level-1 heading")
    for lvl, text in p.headings:
        if prev and lvl > prev + 1:
            probs.append(f"skip h{prev} -> h{lvl} at {text[:40]!r}")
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
    labels = [" ".join(d["summary_text"].split()) for d in p.details if d["summary_text"].strip()]
    dupes = sorted({x for x in labels if labels.count(x) > 1})
    probs += [f"duplicate summary label {x!r}" for x in dupes]
    return probs


def _animated_local(path):
    try:
        head = path.read_bytes()[:4096]
    except OSError:
        return None
    suf = path.suffix.lower()
    if suf == ".webp":
        return b"ANIM" in head
    if suf == ".avif":
        return b"avis" in head[:64]
    if suf == ".gif":
        return path.read_bytes().count(b"\x21\xf9\x04") > 1  # >1 graphic control ext = frames
    if suf == ".png":
        return b"acTL" in head
    return False


def motion_problems(p, base=None):
    probs = []
    for tag, a in p.media:
        if tag in ("marquee", "blink"):
            probs.append(f"<{tag}> is always animated")
        if "autoplay" in a:
            probs.append(f"<{tag}> has autoplay")
    if p.meta_refresh:
        probs.append("meta refresh moves content without user action")
    probs += [f"SVG SMIL <{t}> runs regardless of reduced-motion" for t in p.smil]
    for img in p.images:
        src = img.get("src", "")
        local = base / src if base and src and not re.match(r"^[a-z]+:", src, re.I) else None
        if local and local.suffix.lower() == ".svg" and local.exists():
            svg = local.read_text(encoding="utf-8", errors="replace")
            sp = parse(svg)
            probs += [f"{src}: SVG SMIL <{t}>" for t in sp.smil]
            probs += css_motion_problems("\n".join(sp.styles) + "\n" + ";".join(sp.inline_styles), src)
        elif local and local.exists():
            if _animated_local(local):
                probs.append(f"animated image without guard: {src}")
        elif ANIMATED_EXT.search(src):
            probs.append(f"possibly animated image (cannot inspect): {src}")
    probs += css_motion_problems("\n".join(p.styles), "style")
    for s in p.inline_styles:
        probs += css_motion_problems(s, "style attribute")
    return probs


def image_problems(p):
    probs = []
    for img in p.images:
        decorative = img.get("role") in ("presentation", "none") or img.get("aria-hidden") == "true"
        if "alt" not in img:
            probs.append(f"img without alt: {img.get('src')}")
        elif not img["alt"].strip() and not decorative:
            probs.append(f"img with empty alt but not marked decorative: {img.get('src')}")
    return probs


def check_file(path):
    path = Path(path)
    p = parse(path.read_text(encoding="utf-8"))
    return {
        "headings": heading_problems(p),
        "disclosures": disclosure_problems(p),
        "motion": motion_problems(p, base=path.parent),
        "images": image_problems(p),
    }


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    bad = 0
    for f in argv:
        res = check_file(f)
        n = sum(len(v) for v in res.values())
        bad += n
        print(f"{f}: {'PASS' if not n else f'{n} problem(s)'}")
        for k, v in res.items():
            for msg in v:
                print(f"  [{k}] {msg}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
