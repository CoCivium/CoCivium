"""Two questions about the same pair of notes: "do they mean the same?" and "what has gone?".
   python missing.py <folder that holds chains.json>
Pairs: the first and the last note of every chain; a note and itself; and two notes about different things, to see whether the judge can say "different" at all."""
import json, sys
from pathlib import Path
from relay import SAME, ollama, same

GONE = "Two handover notes. Go through the first, point by point. List each point that the second leaves out, or says differently: a number, a name, a not, an if, a perhaps, or who did what. Use a few words for each. If nothing is gone and nothing is changed, give an empty list."


def gone(a, b, ask, model): return [str(x) for x in ask(model, GONE, f"THE FIRST:\n{a}\n\nTHE SECOND:\n{b}", {"type": "object", "properties": {"gone": {"type": "array", "items": {"type": "string"}, "maxItems": 12}}, "required": ["gone"]}, 0)["gone"]]


def run(out, ask=ollama, judges=("qwen3:14b", "phi4:14b")):
    C = json.loads((Path(out) / "chains.json").read_text(encoding="utf-8")); R = []; first = {c["note"]: c["notes"][0] for c in C}; names = list(first)
    for j in judges:
        for c in C: lost = [10 - c[k][-1].count("kept") for k in ("read_a", "read_b") if k in c]; R.append({"judge": j, "pair": "first and last", "writer": c["writer"], "lost": sum(lost) / len(lost), "same": same(c["notes"][0], c["notes"][-1], ask, j), "gone": gone(c["notes"][0], c["notes"][-1], ask, j)})
        for i, n in enumerate(names): a, b = first[n], first[names[i - 1]]; R.append({"judge": j, "pair": "itself", "lost": 0, "same": same(a, a, ask, j), "gone": gone(a, a, ask, j)}); R.append({"judge": j, "pair": "another subject", "lost": 10, "same": same(a, b, ask, j), "gone": gone(a, b, ask, j)})
        (Path(out) / "missing.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    return R


def tell(R):
    L = []
    for j in dict.fromkeys(r["judge"] for r in R):
        for name, keep in (("itself", lambda r: r["pair"] == "itself"), ("another subject", lambda r: r["pair"] == "another subject"), ("first and last, 0 or 1 lost", lambda r: r["pair"] == "first and last" and r["lost"] <= 1), ("first and last, 1.5 to 3.5 lost", lambda r: r["pair"] == "first and last" and 1 < r["lost"] < 4), ("first and last, 4 or more lost", lambda r: r["pair"] == "first and last" and r["lost"] >= 4)):
            D = [r for r in R if r["judge"] == j and keep(r)]
            if D: L.append(f"{j:10} {name:32} pairs {len(D):2}: called the same {sum(r['same'] for r in D):2}; named something gone {sum(bool(r['gone']) for r in D):2}, on average {sum(len(r['gone']) for r in D) / len(D):.1f} things")
    return "\n".join(L)


if __name__ == "__main__": print(tell(run(sys.argv[1])))
