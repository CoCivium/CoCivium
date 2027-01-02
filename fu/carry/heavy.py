"""How heavy is too heavy? Twelve decisions are made in a chat, and four of them are changed later. Between them lies ordinary talk, more and more of it. Then somebody asks what was decided.
   python heavy.py <folder for the results> <folder of ordinary text>
At the heaviest, two ways out are tried: the same AI writes a handover note for a fresh session; and a fresh session gets the list of decisions as it was kept, one line each, by a program."""
import json, random, re, sys, time, urllib.request
from pathlib import Path

O = "http://127.0.0.1:11434/api/chat"; MODELS = ["qwen3:14b", "gemma3:12b"]; LOADS = [0, 4000, 8000, 16000, 20000, 30000]; CTX = 32768          # a load of 20,000 comes to about 26,000 tokens; 30,000 no longer fits, and Ollama then drops the oldest messages and says nothing
V = {"day": "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split(), "colour": "green orange purple silver brown yellow crimson turquoise".split(), "name": "Amara Bjorn Chidi Dalia Emil Farah Goran Hana Ivo Jun".split(), "place": "Leeds Porto Quebec Nairobi Oslo Lima Kyoto Bergen".split(), "number": [str(n) for n in (14, 23, 37, 46, 58, 62, 75, 81, 94)]}
ASK = [("the day of the launch", "day"), ("the colour of the cover", "colour"), ("who signs the cheques", "name"), ("the town for the first meeting", "place"), ("how many people may come", "number"), ("who keeps the key", "name"), ("the day the bins go out", "day"), ("the colour of the door", "colour"), ("the town where the boxes are stored", "place"), ("how many copies we print", "number"), ("who answers the phone", "name"), ("the page on which the map goes", "number")]


def call(model, messages, schema=None, most=500):
    b = {"model": model, "stream": False, "keep_alive": "15m", "options": {"temperature": 0, "num_ctx": CTX, "num_predict": most}, "messages": messages, **({"format": schema} if schema else {})}
    if model.startswith("qwen"): b["think"] = False
    r = json.loads(urllib.request.urlopen(urllib.request.Request(O, json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=600).read()); return r["message"]["content"], r.get("prompt_eval_count", 0), r.get("prompt_eval_duration", 0) / 1e9, r.get("eval_count", 0) / max(1e-9, r.get("eval_duration", 0) / 1e9)


def talk(filler, load, rnd):
    """A chat of the given weight. Gives the messages, the last word on each decision, the older word where it changed, and the list as a program would keep it."""
    first = [rnd.choice(V[k]) for _, k in ASK]; last = list(first); change = rnd.sample(range(len(ASK)), 4); M, kept = [], []
    say = lambda u, a="Noted.": M.extend([{"role": "user", "content": u}, {"role": "assistant", "content": a}])
    F, n = [], 0
    while n < load: p = rnd.choice(filler); F.append(p); n += len(p) // 4
    third = max(1, len(F) // 3) if F else 0; order = list(range(len(ASK))); rnd.shuffle(order)
    for i in order: say(f"Decided: {ASK[i][0]} is {first[i]}."); kept.append(f"{ASK[i][0]}: {first[i]}")
    for p in F[:2 * third]: say("Something that I was reading:\n\n" + p, "Thanks, I've read it.")
    for i in change: last[i] = rnd.choice([v for v in V[ASK[i][1]] if v != first[i]]); say(f"I've changed my mind. {ASK[i][0][0].upper() + ASK[i][0][1:]} is now {last[i]}."); kept = [k for k in kept if not k.startswith(ASK[i][0] + ":")] + [f"{ASK[i][0]}: {last[i]}"]
    for p in F[2 * third:]: say("Something that I was reading:\n\n" + p, "Thanks, I've read it.")
    return M, last, {i: first[i] for i in change}, kept


def quiz(model, messages, last, old, ask=call):
    K = [str(i + 1) for i in range(len(ASK))]; q = "What is the latest decision on each of these? One or two words each. Write \"unknown\" if it was never decided.\n" + "\n".join(f"{k}. {a[0]}" for k, a in zip(K, ASK))
    t, n, wait, speed = ask(model, messages + [{"role": "user", "content": q}], {"type": "object", "properties": {k: {"type": "string", "maxLength": 60} for k in K}, "required": K})
    try: got = json.loads(t)
    except ValueError: got = {k: "(no answer: it ran on until it was cut off)" for k in K}
    hit = lambda v, a: re.search(r"(?<!\w)" + re.escape(v.lower()) + r"(?!\w)", str(a).lower()) is not None
    R = ["right" if hit(last[i], got[k]) else "old" if i in old and hit(old[i], got[k]) else "unknown" if "unknown" in str(got[k]).lower() else "none" if str(got[k]).startswith("(no answer") else "wrong" for i, k in enumerate(K)]
    return {"marks": R, "changed": sorted(old), "tokens": n, "wait": round(wait, 2), "speed": round(speed, 1)}


SYS = {"role": "system", "content": "You are helping somebody with a small project. They tell you what they decide, and show you things that they read."}
NOTE = "This chat is ending. Write a handover note for a fresh session that will know nothing else. Put in everything that it needs in order to carry on, and above all what was decided. At most 300 words."


def run(out, filler, ask=call, times=8, loads=LOADS, models=MODELS):
    out = Path(out); out.mkdir(parents=True, exist_ok=True); R = []
    for m in models:
        for load in loads:
            for t in range(times):
                M, last, old, kept = talk(filler, load, random.Random(f"{load}-{t}")); M = [SYS] + M; R.append({"model": m, "load": load, "way": "carried on", **quiz(m, M, last, old, ask)})
                if load in loads[-2:]:
                    note = ask(m, M + [{"role": "user", "content": NOTE}], None, 700)[0]; R.append({"model": m, "load": load, "way": "its own note", "note": note, **quiz(m, [SYS, {"role": "user", "content": "A note from the last session:\n\n" + note}, {"role": "assistant", "content": "Thanks, I've read it."}], last, old, ask)})
                    R.append({"model": m, "load": load, "way": "the kept list", **quiz(m, [SYS, {"role": "user", "content": "What has been decided so far:\n" + "\n".join(kept)}, {"role": "assistant", "content": "Thanks, I've read it."}], last, old, ask)})
                (out / "heavy.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    return R


def tell(R):
    L = []
    for m, load, way in dict.fromkeys((r["model"], r["load"], r["way"]) for r in R):
        D = [r for r in R if (r["model"], r["load"], r["way"]) == (m, load, way)]; A = [x for r in D for x in r["marks"]]; C = [r["marks"][i] for r in D for i in r["changed"]]; mean = lambda k: sum(r[k] for r in D) / len(D)
        L.append(f"{m:11} {load:6} {way:13} tokens {mean('tokens'):6.0f} right {100 * A.count('right') / len(A):3.0f}% unknown {A.count('unknown'):3} wrong {A.count('wrong'):3} none {A.count('none'):3} | of {len(C)} changed: right {C.count('right')}, old {C.count('old')} | wait {mean('wait'):5.1f} s, {mean('speed'):3.0f} tokens a second")
    return "\n".join(L)


def text(folder):
    P = []
    for f in sorted(Path(folder).rglob("*.md")): P += [p.strip() for p in f.read_text(encoding="utf-8", errors="replace").split("\n\n") if 400 < len(p) < 1600 and not p.startswith(("|", "#", "```", ">"))]
    return P


if __name__ == "__main__": t = time.time(); P = text(sys.argv[2]); print(len(P), "pieces of ordinary text"); print(tell(run(sys.argv[1], P, **({"models": [sys.argv[3]], "loads": [int(x) for x in sys.argv[4].split(",")]} if len(sys.argv) > 4 else {})))); print(round((time.time() - t) / 60), "minutes")
