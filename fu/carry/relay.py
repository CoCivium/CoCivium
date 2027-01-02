"""Nine times the same. An AI rewrites a handover note for the next session, ten times. After each step another AI, which never sees the rest, says whether the two neighbours mean the same.
   python relay.py <folder for the results>        Needs Ollama. About half an hour on rick's PC.
The points are checked by a reader, who chooses for each: the true reading, the turned one, or "it doesn't say"."""
import json, random, re, sys, time, urllib.request
from pathlib import Path
from notes import NOTES

O = "http://127.0.0.1:11434/api/chat"; WRITERS = ["qwen3:14b", "gemma3:12b", "phi4:14b"]; STEPS = 10
WAY = {"same length": "Write it again in your own words, in about the same number of words.", "a little shorter": "Write it again in your own words, and a little shorter."}
WRITE = "You are ending a long session. Below is the note that you were given. Hand it on to the next session, which will know nothing else. {way} Keep everything that matters. Give only the note."
SAME = "Two handover notes. Would somebody who acts on the second do anything differently, or believe anything different, from somebody who acts on the first? If not, they mean the same. Answer."
READ = "Read the note. For each numbered point choose the letter of the line that the note supports. If the note says neither, choose N. Use only the note, and never what would be usual."


def ollama(model, system, user, schema, heat=.7, most=900):
    b = {"model": model, "stream": False, "keep_alive": "15m", "format": schema, "options": {"temperature": heat, "num_ctx": 8192, "num_predict": most}, "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    if model.startswith("qwen"): b["think"] = False
    for again in (1, 0):
        try: return json.loads(json.loads(urllib.request.urlopen(urllib.request.Request(O, json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=300).read())["message"]["content"])
        except ValueError:
            if not again: raise


def read(note, points, ask, model, rnd):
    """For each point: 'kept', 'turned' or 'lost'. The letters are shuffled, so that always saying A wins nothing."""
    flip = [rnd.random() < .5 for _ in points]; text = "\n".join(f"{i + 1}. A: {b if f else a}  B: {a if f else b}  N: it doesn't say" for i, ((a, b), f) in enumerate(zip(points, flip))); K = [str(i + 1) for i in range(len(points))]
    got = ask(model, READ, f"THE NOTE:\n{note}\n\nTHE POINTS:\n{text}", {"type": "object", "properties": {k: {"enum": ["A", "B", "N"]} for k in K}, "required": K}, 0)
    return ["lost" if got[k] == "N" else "kept" if (got[k] == "A") != f else "turned" for k, f in zip(K, flip)]


def same(a, b, ask, model): return bool(ask(model, SAME, f"THE FIRST:\n{a}\n\nTHE SECOND:\n{b}", {"type": "object", "properties": {"same": {"type": "boolean"}}, "required": ["same"]}, 0)["same"])


def run(out, ask=ollama, steps=STEPS, notes=NOTES, writers=WRITERS, runs=2):
    out = Path(out); out.mkdir(parents=True, exist_ok=True); f = out / "chains.json"; C = json.loads(f.read_text(encoding="utf-8")) if f.exists() else []
    for w in writers:          # first all the writing by one AI, so that the AIs needn't take turns on the card
        for way, how in WAY.items():
            for name, (text, _) in notes.items():
                for r in range(runs):
                    if any((c["writer"], c["way"], c["note"], c["run"]) == (w, way, name, r) for c in C): continue
                    N = [text]
                    for _ in range(steps): N.append(str(ask(w, WRITE.format(way=how), N[-1], {"type": "object", "properties": {"note": {"type": "string"}}, "required": ["note"]})["note"]).strip())
                    C.append({"writer": w, "way": way, "note": name, "run": r, "notes": N}); f.write_text(json.dumps(C, ensure_ascii=False, indent=1), encoding="utf-8")
    for who, key in (("qwen3:14b", "a"), ("phi4:14b", "b")):          # two readers and two judges, so that one reader's habit doesn't decide
        for c in C:
            if "read_" + key in c: continue
            rnd = random.Random(c["note"] + c["writer"] + str(c["run"])); P = notes[c["note"]][1]; N = c["notes"]
            c["read_" + key] = [read(n, P, ask, who, rnd) for n in N]; c["same_" + key] = [same(x, y, ask, who) for x, y in zip(N, N[1:])]; c["ends_" + key] = same(N[0], N[-1], ask, who); c["self_" + key] = same(N[0], N[0], ask, who); f.write_text(json.dumps(C, ensure_ascii=False, indent=1), encoding="utf-8")
    return C


def tell(C):
    L = []; S = len(C[0]["notes"]) - 1
    for way in WAY:
        D = [c for c in C if c["way"] == way]
        for key in "ab":
            n = sum(len(c["read_" + key][0]) for c in D); row = lambda s: [round(100 * sum(r == x for c in D for r in c["read_" + key][s]) / n) for x in ("kept", "turned", "lost")]
            L.append(f"{way}, reader {key}: kept/turned/lost % after 0,1,2,5,{S}: " + " ".join("/".join(map(str, row(s))) for s in sorted({0, 1, min(2, S), min(5, S), S})) + f" | neighbours same {100 * sum(sum(c['same_' + key]) for c in D) // (S * len(D))}% | first and last same {sum(c['ends_' + key] for c in D)} of {len(D)} | a note and itself {sum(c['self_' + key] for c in D)} of {len(D)} | words {round(sum(len(c['notes'][0].split()) for c in D) / len(D))} to {round(sum(len(c['notes'][-1].split()) for c in D) / len(D))}")
    return "\n".join(L)


if __name__ == "__main__": t = time.time(); print(tell(run(sys.argv[1]))); print(round((time.time() - t) / 60), "minutes")
