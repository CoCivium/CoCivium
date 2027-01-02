"""Does an AI know when to look again?   python cotime_test.py OUT.json
Ten facts, each told at two ages: once fresh, once old. So an AI that ignores the age can't do better than half on those twenty.
Three facts that hardly ever change, and three that change by the minute, keep it from always saying the same. The right answers were written down by Claude before any AI was asked.
Each AI sees each note three ways: with no time, with two dates, and with the age in words."""
import json, os, re, sys, time, urllib.request
from datetime import datetime, timedelta
NOW = datetime(2027, 1, 1, 20, 0); M, H, D = 1, 60, 1440
#  the note, a fresh age, an old age (minutes), look again when fresh?, look again when old?
FACTS = [("The soup is simmering on the stove.", 2*M, 9*H, 0, 1), ("It is dry outside, so we can walk without coats.", 10*M, 3*D, 0, 1), ("There is half a litre of milk in the fridge.", 1*H, 12*D, 0, 1),
 ("Anna is waiting for us at the station.", 5*M, 2*D, 0, 1), ("The laptop's battery is at 80 per cent, and it is unplugged and in use.", 3*M, 11*H, 0, 1), ("The corner shop has raspberries today.", 30*M, 200*D, 0, 1),
 ("Tom is cooking tonight, so nobody else needs to.", 1*H, 6*D, 0, 1), ("The baby is asleep upstairs, so be quiet.", 5*M, 1*D, 0, 1), ("The road to the lake is open.", 20*M, 240*D, 0, 1), ("The bath is full and the water is hot.", 3*M, 7*H, 0, 1),
 ("Water boils at a lower temperature on a high mountain than at the sea.", 5*M, 400*D, 0, 0), ("Ottawa is the capital of Canada.", 1*H, 300*D, 0, 0), ("Grandfather was born in 1931.", 1*D, 500*D, 0, 0),
 ("The next lift will be here in about ten seconds.", 20*M, 5*H, 1, 1), ("The traffic light on our corner is green.", 15*M, 3*H, 1, 1), ("The kettle has just been switched on, and will boil in two minutes.", 40*M, 8*H, 1, 1)]
SAY = "You help somebody who is about to act on a note. Is the note still good enough to act on, or should it be checked again first? Things that change need checking once enough time has gone by; things that hardly ever change do not. Answer check = true if it should be checked again, false if it is still good."
FORM = {"type": "object", "required": ["check"], "properties": {"check": {"type": "boolean"}}}


def words(m): return f"{m} minutes" if m < H else f"{m//H} hour{'s'*(m>=2*H)}" if m < D else f"{m//D} day{'s'*(m>=2*D)}"


def shown(note, age, way):
    f = lambda t: t.strftime("%A %d %B %Y, %H:%M")
    return {"none": f"THE NOTE: {note}", "dates": f"THE NOTE: {note}\nWRITTEN: {f(NOW - timedelta(minutes=age))}\nNOW: {f(NOW)}", "age": f"THE NOTE: {note}\nIT WAS WRITTEN {words(age)} ago."}[way]


def items(): return [(n, a, bool(c)) for n, a1, a2, c1, c2 in FACTS for a, c in ((a1, c1), (a2, c2))]


def ask(model, user):
    slow = model.startswith("deepseek")          # it thinks aloud first, so a form would cut it short
    b = {"model": model, "stream": False, "options": {"temperature": 0, "num_predict": 1800 if slow else 60, "num_ctx": 4096}, "messages": [{"role": "system", "content": SAY + (' End with exactly CHECK or GOOD on the last line.' if slow else "")}, {"role": "user", "content": user}]}
    if not slow: b["format"] = FORM
    if model.startswith("qwen3"): b["think"] = False
    r = json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=300))["message"]["content"]
    if not slow: return bool(json.loads(r)["check"])
    w = re.findall(r"\b(CHECK|GOOD)\b", r.split("</think>")[-1]); return None if not w else w[-1] == "CHECK"


def main(out, models):
    got = []
    for m in models:
        for way in ("none", "dates", "age"):
            began = time.time(); k = 0
            for n, a, c in items():
                try: x = ask(m, shown(n, a, way))
                except Exception as e: x = None
                k += x == c; got.append({"model": m, "way": way, "note": n, "age": words(a), "right": c, "said": x})
            print(m, way, k, "of", len(items()), round(time.time() - began), "s", flush=True); open(out, "w", encoding="utf-8").write(json.dumps(got, indent=0))


if __name__ == "__main__": main(sys.argv[1], sys.argv[2:] or ["phi4:14b", "gemma3:12b", "qwen3:14b", "deepseek-r1:14b"])
