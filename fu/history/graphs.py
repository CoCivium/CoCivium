"""Line graphs, one question each.   python graphs.py FONTS_FOLDER OUT_FOLDER   (needs Playwright)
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

# 5. Civ2 starts on 1 January 2027. One thought = what one brain does in one blink, so N brains awake make N thoughts per blink
import everybody as E
PEOPLE = 8.25e9 * 2 / 3; i27 = [i for i, t in enumerate(A.T) if 2027 <= t <= 2050]
def mid(M): return [(float(A.T[i]), float(np.median(np.log10(M[i] / A.brain)))) for i in i27]
ai, sl, pp = mid(A.rate(False)), mid(A.rate(True)), lg(PEOPLE)
home = [(float(A.T[i]), float(np.median(np.log10(E.home * E.lent * E.g ** (A.T[i] - 2027) / A.brain)))) for i in i27]
X, Y = scale(2027, 2050, L, R), scale(6, 16, BOT, TOP)
b = axes(X, Y, [(y, y) for y in (2030, 2040, 2050)], [(6, "1 million"), (9, "1 billion"), (12, "1 trillion"), (15, "1,000 trillion")], "Year") + line(X, Y, home, GREY) + line(X, Y, sl, GREY) + line(X, Y, [(2027, pp), (2050, pp)], RED) + line(X, Y, ai, BLUE)
x0 = next(a for a, v in ai if v >= pp)
b += f'<text x="{X(2049.8)}" y="{Y(pp + .2):.0f}" text-anchor="end" class="n">All people</text><text x="{X(2040.3)}" y="{Y(14.3):.0f}" text-anchor="end" class="n">AI chips, like now</text><text x="{X(2049.8)}" y="{Y(11.25):.0f}" text-anchor="end" class="n">If growth slows</text><text x="{X(2049.8)}" y="{Y(7.6):.0f}" text-anchor="end" class="n">Home devices only</text>' + dot(X, Y, x0, pp, BLUE, str(int(x0)), -18, -16, "end")
at = lambda c, y: 10 ** next(v for a, v in c if a == y)
print("thoughts per blink:", {n: {y: f"{at(c, y):.2g}" for y in (2027, 2028, 2030, 2035, 2040, 2050)} for n, c in (("like now", ai), ("slows", sl), ("homes", home))}, "people", f"{PEOPLE:.2g}", "crosses", x0)
civ2 = frame(("Thoughts per blink:", "people, and machines"), ["One thought is what one brain does in one blink.", "Civ1 ended with 2026. These are forecasts for Civ2."], "Made on 1 January 2027, to check each year. Steps, not wisdom.", b)
# 6. what does all that thinking bring? ideas get harder to find, so the gain is far smaller than the work (Bloom and others: power 1/3.1)
add = np.cumsum((A.rate(False) / A.brain + PEOPLE) * A.dt, 0) / (A.life_years * 2 / 3); k0 = i27[0]
S = [(float(A.T[i]), float(np.median(np.log10(1 + add[i] - add[k0])))) for i in i27]; I = [(a, v / 3.1) for a, v in S]
X, Y = scale(2027, 2050, L, R), scale(0, 4, BOT, TOP)
b = axes(X, Y, [(y, y) for y in (2030, 2040, 2050)], [(0, "as in 2026"), (1, "10 times"), (2, "100 times"), (3, "1,000 times"), (4, "10,000 times")], "Year") + line(X, Y, S, BLUE) + line(X, Y, I, RED)
b += f'<text x="{X(2045)}" y="{Y(2.75):.0f}" text-anchor="end" class="n">Thinking, added up</text><text x="{X(2049.8)}" y="{Y(.22):.0f}" text-anchor="end" class="n">New ideas</text><text x="{X(2027.8)}" y="{Y(1.75):.0f}" class="n">Wisdom?</text><text x="{X(2027.8)}" y="{Y(1.75) + 36:.0f}" class="a">Nobody has a</text><text x="{X(2027.8)}" y="{Y(1.75) + 70:.0f}" class="a">ruler for it yet.</text>'
print("by 2050, thinking and ideas, times 2026:", f"{10 ** S[-1][1]:.3g} {10 ** I[-1][1]:.3g}", " by 2040:", f"{10 ** S[52][1]:.3g} {10 ** I[52][1]:.3g}")
gain = frame(("A lot more thinking.", "How much more wisdom?"), ["If AI chips grow like now, and ideas get harder to", "find, as they have for decades."], "A rough model, for one speed of ‘harder’. It could well be wrong.", b)

# 7. outthinking all of history within a few years: what has to be true
import few_years as K
i40 = [i for i, t in enumerate(A.T) if 2027 <= t <= 2040]; cv = [[(float(A.T[i]), float(np.median(np.log10(K.civ1(Q)[i])))) for i in i40] for _, Q in K.kind]
X, Y = scale(2027, 2040, L, R), scale(-4, 8, BOT, TOP)
b = axes(X, Y, [(y, y) for y in (2028, 2032, 2036, 2040)], [(-3, "1/1,000"), (0, "1 Civ1"), (3, "1,000"), (6, "a million")], "Year")
for c, col in zip(cv, (GREY, BLUE, RED)): b += line(X, Y, [q_ for q_ in c if -4 <= q_[1] <= 8], col)
for c, col, d_ in zip(cv[1:], (BLUE, RED), ((14, 34, "start"), (-18, -14, "end"))): a0 = float(np.interp(0, [v for _, v in c], [a for a, _ in c])); b += dot(X, Y, a0, 0, col, str(round(a0)), *d_)
b += "".join(f'<text x="{L + 8}" y="{Y(5.55) + 36 * k_:.0f}" class="n">{w_}</text>' for k_, w_ in enumerate(("3. Recipes", "that improve", "themselves"))) + f'<text x="{X(2036.5)}" y="{Y(1.75):.0f}" class="n">2. Better</text><text x="{X(2036.5)}" y="{Y(1.75) + 36:.0f}" class="n">recipes</text><text x="{X(2039.9)}" y="{Y(-3.75):.0f}" text-anchor="end" class="n">1. More chips only</text>'
few = frame(("Could we outthink all", "of history in a few years?"), ["All human thinking so far is one Civ1. How many", "more could AI add? Each line needs the one before."], "2 has held for some ten years. 3 hasn’t been seen to last.", b)
print([next((a for a, v in c if v >= 0), None) for c in cv])

# 8. FU's school: does wisdom compound?
d = json.load(open(HERE + "/../wisdom/school_2027-01-01.json", encoding="utf-8"))["models"]; X, Y = scale(0, 5, L, R), scale(16, 36, BOT, TOP)
b = axes(X, Y, [(i, i) for i in range(6)], [(18, "a coin toss"), (24, "24"), (30, "30"), (36, "all 36 right")], "Rounds of lessons")
for m, col, lab, yy in (("gemma3:12b", BLUE, "Gemma 3", 30.3), ("phi4:14b", GREY, "Phi-4", 21.3)): b += line(X, Y, [(r_["round"], r_["right"]) for r_ in d[m]["rounds"]], col) + f'<text x="{X(4.9)}" y="{Y(yy):.0f}" text-anchor="end" class="n">{lab}</text>'
school = frame(("We sent two AIs to school.", "Did they get wiser?"), ["After each round they wrote their own lessons. Then they", "judged 36 new cases of harm, doubt and being pushed."], "One evening, two small AIs. A few points up or down is chance.", b)

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(); g = br.new_page(viewport=dict(width=W, height=HT))
    for n, h in (("when", when), ("race", race), ("relay", relay), ("built", built), ("civ2", civ2), ("gain", gain), ("few", few), ("school", school)):
        f = f"{OUT}/.{n}.html"; open(f, "w", encoding="utf-8").write(h); g.goto("file://" + f); g.wait_for_timeout(400); g.screenshot(path=f"{OUT}/{n}.png"); os.remove(f)
    br.close()
