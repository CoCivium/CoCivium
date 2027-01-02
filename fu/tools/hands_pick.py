"""The fifth way: after the same long stretch of other work, FU picks the three tools whose meaning is nearest to the job, and only those stand beside it.
python hands_pick.py answers.json <docs folder>"""
import hands_test as H, json, math, re, sys, urllib.request
from pathlib import Path
def embed(t): return json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/embed", json.dumps({"model": "qwen3-embedding:0.6b", "input": t}).encode(), {"Content-Type": "application/json"}), timeout=300))["embeddings"]
def cos(a, b): return sum(x * y for x, y in zip(a, b)) / math.sqrt(sum(x * x for x in a) * sum(y * y for y in b))
tools = [l[2:] for l in H.PAGE.splitlines() if l.startswith("- ")]; T = embed(tools); J = embed(["Instruct: Given a job, find the tool that does it\nQuery: " + j for j, _ in H.JOBS])
picks = [[tools[i] for i in sorted(range(len(tools)), key=lambda i: -cos(v, T[i]))[:3]] for v in J]; print("the right one is among the three:", sum(bool(re.search(w, " ".join(p), re.I)) for p, (_, w) in zip(picks, H.JOBS)), "of 12")
docs = Path(sys.argv[2]); other = "\n\n".join((docs / f).read_text(encoding="utf-8") for f in ("Concepts/COUNTING_UP_R0.md", "Concepts/THE_FIRST_NIGHT_R0.md", "Concepts/COBIOLAG_R0.md", "Concepts/CORELONT_R0.md")); other = " ".join(other.split(" ")[:5200]); out = []
for m in H.MODELS:
    r = []
    for (job, want), p in zip(H.JOBS, picks): a = H.say(m, "OTHER WORK, READ AND DONE:\n" + other + H.ASK.format(job) + "\n\nFU, who knows this house, says that these tools are here and may fit:\n" + "\n".join("- " + x for x in p)); r.append({"model": m, "way": "picks", "job": job, "said": a, "right": bool(re.search(want, a, re.I)), "sends_you": bool(H.CANT.search(a))})
    out += r; print(f"{m:12} picks  right {sum(x['right'] for x in r):2} of 12 | sends you {sum(x['sends_you'] for x in r)}", flush=True)
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
