"""A crowd or a relay? Thirty asked at once, who can't hear each other, against thirty in a row, each handed all that came before.
    python relay.py answers.json          needs Ollama at home
An idea counts as different when its meaning is below SAME to every earlier one. SAME was set before the run, and every answer is kept."""
import json, math, sys, urllib.request
MODEL, EMBED, TURNS, SAME = "gemma3:12b", "qwen3-embedding:4b", 30, 0.80
ASKS = ["Name one way to help a lonely neighbour.",
        "Name one use for a million old phones that nobody wants.",
        "Name one thing that could make a small town safer in a flood."]
TAIL = " One idea only, in under 15 words. No introduction."


def call(path, body):
    q = urllib.request.Request("http://127.0.0.1:11434/api/" + path, json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(q, timeout=300))


def ask(prompt, seed): return call("generate", {"model": MODEL, "prompt": prompt, "stream": False, "keep_alive": "5m", "options": {"seed": seed, "temperature": 0.8, "num_predict": 40, "num_ctx": 4096}})["response"].strip().replace("\n", " ")


def cos(a, b): return sum(x * y for x, y in zip(a, b)) / math.sqrt(sum(x * x for x in a) * sum(y * y for y in b))


def different(said):
    e = call("embed", {"model": EMBED, "input": said})["embeddings"]; kept, marks = [], []
    for v in e:
        new = all(cos(v, k) < SAME for k in kept); marks.append(new); kept += [v] if new else []
    return marks


if __name__ == "__main__":
    out = []
    for q in ASKS:
        crowd = [ask(q + TAIL, s) for s in range(1, TURNS + 1)]; relay = []
        for s in range(1, TURNS + 1):
            had = "" if not relay else "\nThese have been said already:\n" + "\n".join("- " + x for x in relay) + "\nGive one that is really different from all of them."
            relay.append(ask(q + TAIL + had, s))
        out.append({"asked": q, "crowd": crowd, "relay": relay})
    for o in out:
        for k in ("crowd", "relay"): o[k + "_new"] = different(o[k])
        print(o["asked"], "| crowd", sum(o["crowd_new"]), "| relay", sum(o["relay_new"]), "first half", sum(o["relay_new"][:15]), "second half", sum(o["relay_new"][15:]), flush=True)
    json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
