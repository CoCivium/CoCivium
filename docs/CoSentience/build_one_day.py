"""Draws one_day_20261230.svg: one real day of work as a branching tree. Every box is something that happened and has a receipt in this repository."""
from pathlib import Path
W, H = 1000, 560; o = []
def line(x1, y1, x2, y2, dash=False): o.append(f'<path d="M{x1},{y1} C{(x1+x2)/2},{y1} {(x1+x2)/2},{y2} {x2},{y2}" fill="none" stroke="{"#8a8f98" if dash else "#2f6f73"}" stroke-width="{2 if dash else 4}"{" stroke-dasharray=\"6 6\"" if dash else ""}/>')
def dot(x, y, kind): o.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{ {"live":"#2f6f73","dead":"#fff","you":"#c4622d"}[kind] }" stroke="{ {"live":"#2f6f73","dead":"#a33a3a","you":"#c4622d"}[kind] }" stroke-width="3"/>')
def text(x, y, lines, a="middle", c="#22303a", s=15):
    for i, l in enumerate(lines): o.append(f'<text x="{x}" y="{y+i*18}" text-anchor="{a}" font-size="{s}" fill="{c}">{l}</text>')
M = 250
line(40, M, 860, M); line(860, M, 960, M, True)
line(110, M, 215, 130); line(215, 130, 330, 130); line(330, 130, 420, M)
line(300, M, 390, 390); line(390, 390, 500, 390); line(500, 390, 600, M)
line(560, M, 650, 130); line(650, 130, 745, 130); line(745, 130, 830, M)
line(215, 130, 280, 70, True); line(390, 390, 455, 465, True); line(860, M, 955, 165, True); line(860, M, 955, 335, True)
for x, y, k in [(40, M, "live"), (215, 130, "live"), (330, 130, "live"), (420, M, "live"), (280, 70, "dead"), (390, 390, "live"), (500, 390, "live"), (600, M, "live"), (455, 465, "dead"), (650, 130, "live"), (745, 130, "live"), (830, M, "you")]: dot(x, y, k)
text(40, M + 30, ["Morning"], "start"); text(195, 104, ["Night worker,", "first version"], "end"); text(296, 66, ["Kept repeating what failed: retired"], "start", "#a33a3a"); text(345, 115, ["Second version"], "start")
text(420, M + 30, ["Works"]); text(372, 396, ["Can FU", "forget?"], "end"); text(470, 480, ["No. 20 of 20 facts were still there"], "start", "#a33a3a"); text(520, 420, ["A forget", "tool"], "start")
text(612, M + 30, ["0 of 20 left in", "its own memory"], "start"); text(650, 112, ["Readers check"]); text(760, 104, ["Papers did not say plainly", "what would prove them wrong"], "start"); text(830, M + 34, ["You are here"], c="#c4622d")
text(960, 150, ["?"], c="#8a8f98", s=22); text(960, M - 12, ["?"], c="#8a8f98", s=22); text(960, 370, ["?"], c="#8a8f98", s=22)
text(500, 528, ["Evolution does not march. It branches, forgets most of what it tried, and joins what still works."], s=16)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Georgia, serif" role="img" aria-label="One day of work drawn as a branching tree with two dead ends"><rect width="{W}" height="{H}" fill="#fbf8f2"/>{"".join(o)}</svg>'
Path(__file__).with_name("one_day_20261230.svg").write_text(svg, encoding="utf-8")
