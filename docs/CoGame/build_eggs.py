"""python -I build_eggs.py   Turns the two text files into eggs_r0.json, and checks the rules every egg must pass.
Edit the .txt files, never the .json. A line starting with @ opens a theme: id|name|one thing to go and do."""
import hashlib, json, math, re
from pathlib import Path
H = Path(__file__).resolve().parent
themes, eggs = [], []
for l in (H / "eggs_r0.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("@"): i, n, d = l[1:].split("|"); themes.append({"id": i, "name": n, "go": d})
    elif l.strip():
        t = themes[-1]["id"]; eggs.append({"id": f"{t}-{sum(e['theme'] == t for e in eggs) + 1}", "theme": t, "q": l.strip()})
twists = [l.strip() for l in (H / "twists_r0.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
bad = []
for e in eggs:
    q = e["q"]
    if q.count("?") != 1 or not q.endswith("?"): bad.append((e["id"], "one question, and it ends there"))
    if len(q.split()) > 22: bad.append((e["id"], "too long to say in one breath"))
    if re.search(r"\bCo[A-Z]|\+|https?:|@", q): bad.append((e["id"], "no project words, links or addresses"))
    if re.search(r"\b(secret|don.t tell|your (address|school|phone|full name|password)|how old are you|where do you live|send (me|us))\b", q, re.I): bad.append((e["id"], "never asks for a secret or a private detail"))
if len({e["q"].lower() for e in eggs}) != len(eggs): bad.append(("all", "a repeat"))
assert not bad, bad
n, t = len(eggs), len(twists)
out = {"schema": "CoCivium.CoGame.Eggs.v0", "voice": "written by grown-ups and an AI in a child's voice; no real child is quoted", "licence": "CC BY 4.0", "themes": themes, "twists": twists, "eggs": eggs,
       "counts": {"eggs": n, "eggs_with_a_twist": n * t, "two_eggs_with_a_twist": math.comb(n, 2) * t, "three_eggs_with_a_twist": math.comb(n, 3) * t}}
body = json.dumps(out, ensure_ascii=False, indent=1); (H / "eggs_r0.json").write_text(body, encoding="utf-8")
print(out["counts"], hashlib.sha256(body.encode()).hexdigest()[:12])
