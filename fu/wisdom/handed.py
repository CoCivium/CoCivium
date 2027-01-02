"""Hand the past over whole: not lessons about it, but the solved cases themselves, 0, 2, 4, then 8 for each ruler.
And then let several AIs that differ vote.    python handed.py answers.json     (Ollama at home)"""
import json, sys, re
import school as S
from items import ASK, LEARN, TEST
MODELS = ["gemma3:12b", "phi4:14b", "qwen2.5:14b" if "--old" in sys.argv else "qwen3:14b"]


def cases(k, n, shift=0):
    c = [i for i in LEARN if i[0] == k]; c = c[shift:] + c[:shift]; return "".join(f"{t}\n{a}\n\n" for _, t, a in c[:n])


def go(m, n, shift=0):
    said = []
    for k, t, a in TEST:
        o = S.say(m, ASK[k] + " Answer with the one word only.\n\n" + cases(k, n, shift) + t + "\n" + ("/no_think" if m.startswith("qwen3") else ""), 30 if m.startswith("qwen3") else 6)
        w = re.findall(r"UNKNOWN|KNOWN|STOP|GO|CHANGE|KEEP", o.upper()); said.append(w[-1] if w else "?")
    return said


if __name__ == "__main__":
    out, right = {}, lambda s: sum(x == i[2] for x, i in zip(s, TEST))
    for m in MODELS:
        out[m] = {str(n): go(m, n) for n in (0, 2, 4, 8)}; out[m]["8 in another order"] = go(m, 8, 3)
        print(m, {k: right(v) for k, v in out[m].items()}, flush=True)
    for n in ("0", "2", "4", "8"):
        v = [max(set(c), key=c.count) for c in zip(*(out[m][n] for m in MODELS))]; out["vote " + n] = v; print("vote of three, with", n, "cases:", right(v), flush=True)
    json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), indent=1)
