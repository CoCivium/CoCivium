"""Four line graphs, one question each.   python graphs.py FONTS_FOLDER OUT_FOLDER   (needs Playwright)
Rules: one question, few lines, each named where it ends, words on the axis and not powers of ten."""
import json, math, os, sys
import numpy as np
import all_of_history as A
import universe as U
F, OUT = map(os.path.abspath, sys.argv[1:3]); HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, BLUE, RED, GREY = "#16202e", "#5a6473", "#dfe3e8", "#2a78d6", "#d9480f", "#8a93a0"
W, HT, L, R, TOP, BOT = 800, 960, 196, 745, 270, 800
CSS = f"""<style>@font-face{{font-family:Atk;src:url(file://{F}/atkinson.woff2);font-weight:200 800}}body{{margin:0}}svg{{display:block}}text{{font-family:Atk;fill:{INK};font-size:27px}}.t{{font-size:46px;font-weight:800}}.s{{font-size:28px;fill:{SOFT}}}.a{{fill:{SOFT}}}.n{{font-size:30px;font-weight:700}}</style>"""


def frame(title, sub, foot, body):
    return CSS + f'<svg width="{W}" height="{HT}" viewBox="0 0 {W} {HT}"><rect width="{W}" height="{HT}" fill="#fff"/><text x="36" y="66" class="t">{title[0]}</text><text x="36" y="118" class="t">{title[1]}</text>' + "".join(f'<text x="36" y="{168 + 36 * i}" class="s">{x}</text>' for i, x in enumerate(sub)) + body + f'<text x="36" y="912" style="font-size:22px" class="a">{foot}</text><text x="36" y="941" style="font-size:22px" class="a">CoCivium, 1 January 2027</text></svg>'


def axes(X, Y, xt, yt, xname):
    s = "".join(f'<line x1="{L}" x2="{R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{GRID}" stroke-width="2"/><text x="{L - 18}" y="{Y(v) + 9:.1f}" text-anchor="end" class="a">{n}</text>' for v, n in yt)
    return s + "".join(f'<text x="{X(v):.1f}" y="{BOT + 42}" text-anchor="middle" class="a">{n}</text>' for v, n in xt) + f'<text x="{(L + R) / 2}" y="{BOT + 78}" text-anchor="middle" class="a">{xname}</text>'


def line(X, Y, pts, c, w=6): return f'<polyline fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" points="' + " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts) + '"/>'
def dot(X, Y, a, b, c, t="", dx=16, dy=-14, end="start"): return f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="10" fill="{c}" stroke="#fff" stroke-width="3"/>' + (f'<text x="{X(a) + dx:.1f}" y="{Y(b) + dy:.1f}" text-anchor="{end}" class="n">{t}</text>' if t else "")
def scale(a, b, c, d): return lambda v: c + (v - a) / (b - a) * (d - c)


YR = A.YEAR; lg = math.log10
# 1. how long would it take?
go, slow = ([(float(t), float(np.log10(m))) for t, m in zip(A.T, np.median(A.history / A.rate(s), axis=1)) if 2027 <= t <= 2070] for s in (False, True))
X, Y = scale(2027, 2070, L, R), scale(-.6, 13, BOT, TOP)
yt = [(lg(1e5 * YR), "100,000 yrs"), (lg(1000 * YR), "1,000 years"), (lg(YR), "a year"), (lg(86400), "a day"), (lg(60), "a minute"), (lg(1 / 3), "a blink")]
go = [p for p in go if p[1] >= lg(1 / 3) - .05]
def cross(v): return next(a for a, b in go if b <= v)
b = axes(X, Y, [(y, y) for y in (2030, 2040, 2050, 2060, 2070)], yt, "Year") + line(X, Y, slow, GREY) + line(X, Y, go, BLUE)
for v in (YR, 86400, 60, 1 / 3): b += dot(X, Y, cross(lg(v) + .02), lg(v), BLUE, str(int(cross(lg(v) + .02))), *((16, -14, "start") if v > 1 else (18, -14, "start")))
b += f'<text x="{X(2048)}" y="{Y(9.85):.0f}" class="n">If growth slows</text><text x="{X(2027.6)}" y="{Y(4.0):.0f}" class="n">If AI chips keep</text><text x="{X(2027.6)}" y="{Y(4.0) + 36:.0f}" class="n">growing like now</text>'
when = frame(("How long would AI need, to", "think as much as all of history?"), ["All the world’s AI chips, against everybody who lived", "up to the end of 2026 (Civ1). Lower is faster."], "A rough guess. The blue dates could be 7 years out, either way.", b)
# 2. what your speed does next
P = U.PLANETS; q = 2 ** (1 / 1.2 - 1); X, Y = scale(0, 72, L, R), scale(0, lg(P), BOT, TOP); ts = [1 + k / 4 for k in range(285)]
yt = [(0, "1 Civ1"), (3, "a thousand"), (6.19, "all creatures"), (9, "a billion"), (12, "a trillion"), (15, ""), (18, ""), (lg(P), "the universe")]
cur = [("Steady", [(t, lg(t)) for t in ts], GREY), ("Speeding up", [(t, 2 * lg(t)) for t in ts], GREY), ("Jerk", [(t, 3 * lg(t)) for t in ts], GREY), ("dbl", [(t, (t - 1) * lg(2)) for t in ts if (t - 1) * lg(2) <= lg(P) + .05], BLUE), ("run", [(1 + (1 - q ** k) / (1 - q), k * lg(2)) for k in np.arange(0, math.log2(P), .25)], RED)]
b = axes(X, Y, [(t, t) for t in (10, 30, 50, 70)], yt, "Blinks (three to a second)") + "".join(line(X, Y, p, c) for _, p, c in cur)
b += f'<text x="{X(71)}" y="{Y(2.35):.0f}" text-anchor="end" class="n">Steady speed</text><text x="{X(71)}" y="{Y(4.2):.0f}" text-anchor="end" class="n">Speeding up</text><text x="{X(71)}" y="{Y(6.05):.0f}" text-anchor="end" class="n">Jerk</text><text x="{X(53)}" y="{Y(13.3):.0f}" class="n">Doubling</text><text x="{X(12)}" y="{Y(18.3):.0f}" class="n">Doubling,</text><text x="{X(12)}" y="{Y(18.3) + 36:.0f}" class="n">quicker each time</text>'
race = frame(("Race to think for", "a whole universe"), ["One Civ1 is all human thinking, up to the end of 2026.", "All start with one. What does your speed do next?"], "All creatures: every animal ever, mostly tiny worms. Only sums.", b)
# 3. crowd or relay
d = json.load(open(HERE + "/relay_2027-01-01.json", encoding="utf-8")); got = {k: [(0, 0)] + [(3 * (i + 1), sum(sum(o[k + "_new"][:i + 1]) for o in d)) for i in range(30)] for k in ("crowd", "relay")}
X, Y = scale(0, 90, L, R), scale(0, 90, BOT, TOP)
b = axes(X, Y, [(t, t) for t in range(0, 91, 30)], [(v, v) for v in range(0, 91, 30)], "Times we asked") + line(X, Y, got["crowd"], GREY) + line(X, Y, got["relay"], BLUE)
b += dot(X, Y, 90, got["relay"][-1][1], BLUE, str(got["relay"][-1][1]), 14, 10) + dot(X, Y, 90, got["crowd"][-1][1], GREY, str(got["crowd"][-1][1]), 14, 10) + f'<text x="{X(50)}" y="{Y(64):.0f}" text-anchor="end" class="n">Each hears the rest</text><text x="{X(88)}" y="{Y(20):.0f}" text-anchor="end" class="n">Nobody hears the others</text><text x="36" y="{TOP - 28}" class="a">Different ideas</text>'
relay = frame(("Pass it on, and the", "ideas keep coming"), ["One small AI, asked for an idea 90 times, in two ways."], "Three questions, 30 times each. Different isn’t always good.", b)

# 4. how Civ1 was built: people alive, times years, times the two thirds that we're awake
import as_much_again as M
c = (3.0e12 - M.PEOPLE.sum() + np.cumsum(M.PEOPLE)) * 2 / 3 / 1e12; X, Y = scale(-10000, 2026, L, R), scale(0, 2, BOT, TOP)
b = axes(X, Y, [(-10000, "10,000 BC"), (-5000, "5000 BC"), (0, "year 1"), (2026, "2026")], [(0, "0"), (.5, "0.5 trillion"), (1, "1 trillion"), (1.5, "1.5 trillion"), (2, "2 trillion")], "Year") + line(X, Y, [(int(y), float(v)) for y, v in zip(M.Y[::50], c[::50])] + [(2026, float(c[-1]))], BLUE)
i = int(np.searchsorted(c, 1)); b += dot(X, Y, int(M.Y[i]), 1, BLUE, "Half of it by 2400 BC", -18, -20, "end") + dot(X, Y, 2026, 2, BLUE, "1 Civ1", -26, 38, "end") + f'<text x="36" y="{TOP - 32}" class="a">Years of thinking, added up</text>'
print("half by", M.Y[i], " by year 1:", round(float(c[10000]), 2), " last century:", round(float(c[-1] - c[-101]), 2), round(float(c[-1]), 2))
built = frame(("All human thinking,", "up to the end of 2026"), ["People alive, times the years, times the two", "thirds that we’re awake. We call it one Civ1."], "Rough: historians’ guesses of how many people were alive.", b)

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(); g = br.new_page(viewport=dict(width=W, height=HT))
    for n, h in (("when", when), ("race", race), ("relay", relay), ("built", built)):
        f = f"{OUT}/.{n}.html"; open(f, "w", encoding="utf-8").write(h); g.goto("file://" + f); g.wait_for_timeout(400); g.screenshot(path=f"{OUT}/{n}.png"); os.remove(f)
    br.close()
