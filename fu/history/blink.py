"""What can FU say about all of human history in one blink?

A home computer's AIs are asked the same question. The clock starts at the first
piece of the answer and stops a third of a second later. Whatever is out by then is
the answer. Reading the question isn't timed, and we say so.

    python blink.py [answers.json]          needs Ollama running at home
"""
import json, sys, time, urllib.request

BLINK = 1 / 3
MODELS = ["gemma3:12b", "phi4:14b"]
ASK = ("You have one blink of an eye. Say the most important thing about all of human "
       "history. Begin with the thing itself. No introduction.")
TURNS = 10


def blink(model, seed, limit=BLINK):
    """(words out in one blink, the sentence it would have finished, pieces per second)"""
    body = json.dumps({"model": model, "prompt": ASK, "stream": True, "think": False, "keep_alive": "5m",
                       "options": {"seed": seed, "temperature": 0.8, "num_predict": 60}}).encode()
    if "qwen" not in model:
        body = body.replace(b'"think": false, ', b"")
    req = urllib.request.Request("http://127.0.0.1:11434/api/generate", body, {"Content-Type": "application/json"})
    first, inside, whole, rate = None, "", "", 0
    with urllib.request.urlopen(req, timeout=300) as r:
        for line in r:
            now, d = time.perf_counter(), json.loads(line)
            if d.get("response"):
                first = first or now
                whole += d["response"]
                if now - first <= limit:
                    inside += d["response"]
            if d.get("done"):
                rate = d.get("eval_count", 0) / max(d.get("eval_duration", 1), 1) * 1e9
    return inside.strip(), whole.strip(), round(rate, 1)


if __name__ == "__main__":
    out = []
    for m in MODELS:
        blink(m, 0)                                   # the first one only wakes it up
        for s in range(1, TURNS + 1):
            a, w, r = blink(m, s)
            out.append({"model": m, "turn": s, "in_a_blink": a, "would_have_said": w, "pieces_per_second": r})
            print(f"{m:12} {s:2} {r:6} | {a.encode('ascii', 'replace').decode()}", flush=True)
    if len(sys.argv) > 1:
        json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
