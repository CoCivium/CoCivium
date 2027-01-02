"""Two pictures from count.py.   python draw.py REPO OUT_FOLDER   (needs Playwright)
1. a line graph: is our work as finished as it looks?   2. the line that bends: the same numbers, drawn as a CoMap line could be."""
import os, sys
from datetime import date
from playwright.sync_api import sync_playwright
import count
REPO, OUT = map(os.path.abspath, sys.argv[1:3]); INK, SOFT, GRID, BLUE, RED, GREY = "#16202e", "#5a6473", "#dfe3e8", "#2a78d6", "#d9480f", "#8a93a0"
CSS = f"<style>@font-face{{font-family:Atk;src:url(file://{REPO}/fu/wall/fonts/atkinson.woff2);font-weight:200 800}}body{{margin:0}}svg{{display:block}}text{{font-family:Atk;fill:{INK};font-size:27px}}.t{{font-size:44px;font-weight:800}}.s{{font-size:28px;fill:{SOFT}}}.a{{fill:{SOFT}}}.n{{font-size:29px;font-weight:700}}</style>"
D = [d for d in count.days(count.history(REPO)) if d[0] <= "2027-01-01"]; name = lambda d: f"{date.fromisoformat(d).day} {date.fromisoformat(d):%b}"; short = lambda i, d: name(d) if i in (0, 5) else str(date.fromisoformat(d).day); FIRST = "2026-12-30"          # we only began to mark things done on this day


def frame(h, title, sub, foot, body): return CSS + f'<svg width="800" height="{h}"><rect width="800" height="{h}" fill="#fff"/><text x="36" y="64" class="t">{title}</text>' + "".join(f'<text x="36" y="{112 + 36 * i}" class="s">{x}</text>' for i, x in enumerate(sub)) + body + f'<text x="36" y="{h - 24}" style="font-size:22px" class="a">{foot}</text></svg>'


X = lambda i: 110 + i * 82; Y = lambda v: 760 - v * 1.35
b = "".join(f'<line x1="110" x2="{X(5)}" y1="{Y(v)}" y2="{Y(v)}" stroke="{GRID}" stroke-width="2"/><text x="92" y="{Y(v) + 9}" text-anchor="end" class="a">{v}</text>' for v in (0, 100, 200, 300)) + "".join(f'<text x="{X(i)}" y="802" text-anchor="middle" class="a">{short(i, d[0])}</text>' for i, d in enumerate(D))
for k, c, words in ((1, GREY, "asked for"), (2, RED, "look done"), (3, BLUE, "nothing left")):
    at = [(X(i), Y(d[k])) for i, d in enumerate(D) if k == 1 or d[0] >= FIRST]; b += f'<polyline fill="none" stroke="{c}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" points="' + " ".join(f"{x},{y:.1f}" for x, y in at) + f'"/><circle cx="{at[-1][0]}" cy="{at[-1][1]:.1f}" r="9" fill="{c}"/><text x="{at[-1][0] + 20}" y="{at[-1][1] + 9:.1f}" class="n">{D[-1][k]} {words}</text>'
graph = frame(870, "Is our work as finished as it looks?", ["Things on our master list, at the end of each day"], "Counted from every saved version. Marking began on 30 December.", b)

L, R = 150, 560; b = ""
for i, (d, s, f, r) in enumerate(D):
    y = 300 + i * 112; g = (f - r) / s; known = d >= FIRST; bend = 2 * g * (R - L)          # the curve's middle then stands off by the gap times its length
    b += f'<text x="36" y="{y + 9}" class="a">{name(d)}</text>' + (f'<line x1="{L}" x2="{R}" y1="{y}" y2="{y}" stroke="{GRID}" stroke-width="3"/><path d="M{L} {y}Q{(L + R) / 2} {y - bend:.1f} {R} {y}" fill="none" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>' if known else f'<line x1="{L}" x2="{R}" y1="{y}" y2="{y}" stroke="{GREY}" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>')
    b += f'<circle cx="{L}" cy="{y}" r="11" fill="{INK}"/><circle cx="{R}" cy="{y}" r="11" fill="{INK}"/><text x="{R + 28}" y="{y + 9}" class="n">{f"gap {100 * g:.0f}%" if known else "not known"}</text>'
b += f'<text x="{L}" y="232" text-anchor="middle" class="n">asked</text><text x="{R}" y="232" text-anchor="middle" class="n">done</text>'
bent = frame(960, "A line that bends by what it knows", ["Straight: as done as it looks. The bulge is the gap", "between “marked done” and “nothing left”."], "Dots: we weren’t marking yet, so the line may not pretend to know.", b)
with sync_playwright() as p:
    br = p.chromium.launch()
    for n, svg, h in (("as_finished_as_it_looks", graph, 870), ("line_that_bends", bent, 960)):
        f = os.path.join(OUT, n + ".html"); open(f, "w", encoding="utf-8").write(svg); q = br.new_page(viewport={"width": 800, "height": h}, device_scale_factor=2); q.goto("file://" + f); q.evaluate("document.fonts.ready"); q.wait_for_timeout(300); q.screenshot(path=os.path.join(OUT, n + ".png")); os.remove(f)
    br.close()
