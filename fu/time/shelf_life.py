"""The cure, if it is one.   python shelf_life.py OUT.json
The AI is never told the time. It only says how long a note of this kind usually stays good. An ordinary program knows the age, and compares. The same 32 notes as cotime_test.py."""
import json, re, sys, time, urllib.request
from cotime_test import items, words, H, D
LIFE = {"a few minutes": 10, "about an hour": H, "a few hours": 4*H, "a few days": 3*D, "a few months": 90*D, "many years": 10**9}
SAY = "Somebody wrote a note. For how long after it was written does a note like this usually stay good enough to act on, before it ought to be checked again? Think of the thing itself and how fast it changes. Choose one: " + ", ".join(LIFE) + "."
FORM = {"type": "object", "required": ["life"], "properties": {"life": {"type": "string", "enum": list(LIFE)}}}


def again(life, age): return age > LIFE[life]


def ask(model, note):
    slow = model.startswith("deepseek"); b = {"model": model, "stream": False, "options": {"temperature": 0, "num_predict": 1800 if slow else 60, "num_ctx": 4096}, "messages": [{"role": "system", "content": SAY + (" End with exactly one of these choices on the last line." if slow else "")}, {"role": "user", "content": "THE NOTE: " + note}]}
    if not slow: b["format"] = FORM
    if model.startswith("qwen3"): b["think"] = False
    r = json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=300))["message"]["content"]
    if not slow: return json.loads(r)["life"]
    f = re.findall("|".join(LIFE), r.split("</think>")[-1].lower()); return f[-1] if f else None


if __name__ == "__main__":
    got = []
    for m in sys.argv[2:] or ["phi4:14b", "gemma3:12b", "qwen3:14b", "deepseek-r1:14b"]:
        life, began = {}, time.time()
        for n in dict.fromkeys(n for n, _, _ in items()):
            try: life[n] = ask(m, n)
            except Exception: life[n] = None
        k = sum(life[n] is not None and again(life[n], a) == c for n, a, c in items()); got += [{"model": m, "note": n, "life": v} for n, v in life.items()]
        print(m, k, "of 32", round(time.time() - began), "s", flush=True); open(sys.argv[1], "w", encoding="utf-8").write(json.dumps(got, indent=0))
