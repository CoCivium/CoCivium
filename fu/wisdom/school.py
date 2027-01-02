"""Does wisdom compound? An AI answers, hears where it was wrong, writes itself a lesson, and is tested on questions that it never practised.
Round after round. Then it thinks first before answering. Then it's taught by the other one's lessons.    python school.py answers.json   (Ollama at home)"""
import json, re, sys, urllib.request
from items import ASK, LEARN, TEST
MODELS, ROUNDS = ["gemma3:12b", "phi4:14b"], 5


def say(m, p, n, seed=1, t=0.0):
    q = urllib.request.Request("http://127.0.0.1:11434/api/generate", json.dumps({"model": m, "prompt": p, "stream": False, **({"think": False} if "qwen3" in m else {}), "keep_alive": "10m", "options": {"temperature": t, "seed": seed, "num_predict": n, "num_ctx": 4096}}).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(q, timeout=600))["response"].strip()


def answer(m, item, notes="", think=False):
    k, text, _ = item; p = (f"Lessons from before:\n{notes}\n\n" if notes else "") + ASK[k] + f"\n\n{text}\n\n"
    out = say(m, p + ("Think it over in two or three sentences first. Then end with a last line that holds only the one word." if think else "Answer with the one word only."), 160 if think else 6)
    w = re.findall(r"UNKNOWN|KNOWN|STOP|GO|CHANGE|KEEP", out.upper() if not think else out); return (w[-1] if w else "?"), out


def test(m, notes="", think=False):
    got = [answer(m, i, notes, think) for i in TEST]; ok = [g[0] == i[2] for g, i in zip(got, TEST)]
    return {"right": sum(ok), **{k: sum(o for o, i in zip(ok, TEST) if i[0] == k) for k in ASK}, "said": [g[0] for g in got]}


if __name__ == "__main__":
    out = {"of": len(TEST), "models": {}}
    for m in MODELS:
        notes, r = "", []
        for n in range(ROUNDS + 1):
            r.append({"round": n, "notes": notes, **test(m, notes)}); print(m, "round", n, {k: r[-1][k] for k in ("right", *ASK)}, flush=True)
            if n == ROUNDS: break
            wrong = [(i, a) for i in LEARN for a in [answer(m, i, notes)[0]] if a != i[2]]
            told = "\n".join(f"- {i[1]} You said {a}. It should have been {i[2]}." for i, a in wrong[:12]) or "- You got all of them right."
            notes = say(m, (f"Your lessons so far:\n{notes}\n\n" if notes else "") + f"You have just been tested. This is where you were wrong:\n{told}\n\nWrite your lessons again, better than before, so that next time you, or somebody else, will judge new cases well. General lessons, not these cases. At most eight short lines.", 300, n + 1, 0.5)
        think = test(m, "", True); both = test(m, notes, True); out["models"][m] = {"rounds": r, "contemplate": think, "lessons_and_contemplate": both}
        print(m, "contemplate", think["right"], "| lessons and contemplate", both["right"], flush=True)
    a, b = MODELS
    for m, o in ((a, b), (b, a)):
        t = test(m, out["models"][o]["rounds"][-1]["notes"]); out["models"][m]["taught_by_other"] = t; print(m, "taught by", o, t["right"], flush=True)
    json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
