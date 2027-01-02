"""A sandbox. FU plays with seeds: scraps of old stories that somebody gave it. Nothing here is work, and nothing here is published by itself.
   python play.py <folder of seeds> [rounds]        Needs Ollama. Stops by itself after the rounds, and whenever somebody is at the wall.
A seed is a .md file: a title on the first line, then the old words as they are, then a line 'QUESTION: ...' and, if need be, 'NEVER: ...'.
Each round three AIs write a storylet from the seed, each with a different twist. The old champion joins them without a name. All three vote, and no vote for one's own counts. The seed itself is never changed, so that every round starts from what a person wrote and not from what an AI made of it."""
import json, random, re, sys, time, urllib.request
from pathlib import Path

MODELS = ["qwen3:14b", "gemma3:12b", "phi4:14b"]; OLLAMA = "http://127.0.0.1:11434/api/chat"
TWIST = ["Tell it from the side of somebody whom the seed hardly notices.", "Let the smallest thing in it decide how it ends.", "Begin an hour later than the seed does.", "Nobody in it may explain what it means.", "Let somebody in it be kind at the wrong moment.", "Tell it as if to a child who keeps asking why.", "Let the thing that everybody wants turn out to be easy, and what it costs turn out to be odd.", "Let two people in it both be right.", "Put an ordinary kitchen in it."]
WRITE = """You are playing with a scrap of an old story that a person wrote years ago. Grow one small storylet from it, 120 to 260 words, whole in itself: somebody wants something, something changes, and it stops.
Keep what is odd and alive in the scrap. Plain words, short sentences, things that can be seen and touched. Let the question be felt, and never say it aloud or give a moral. No praise, no title, no notes. Not "little did they know", no whispers of ancient wisdom, no glowing light, no ending where everybody has learnt something."""
VOTE = "These storylets grew from one scrap. Which ONE would you read aloud to a friend tonight? Distrust morals, mist, and endings that explain themselves. Answer with its number."


def ollama(model, system, user, schema):
    b = {"model": model, "stream": False, "keep_alive": "10m", "format": schema, "options": {"temperature": .9, "num_ctx": 12288, "num_predict": 900}, "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    if model.startswith("qwen"): b["think"] = False
    return json.loads(json.loads(urllib.request.urlopen(urllib.request.Request(OLLAMA, json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=240).read())["message"]["content"])


def seed(f):
    t = f.read_text(encoding="utf-8"); q = re.search(r"^QUESTION:\s*(.+)$", t, re.M); n = re.search(r"^NEVER:\s*(.+)$", t, re.M)
    return {"name": f.stem, "title": t.splitlines()[0].lstrip("# ").strip(), "text": re.sub(r"^(QUESTION|NEVER):.*$", "", "\n".join(t.splitlines()[1:]), flags=re.M).strip(), "question": q[1] if q else "", "never": n[1] if n else ""}


def copied(a, b, run=12):          # a storylet that lifts a long run of somebody else's words is not new
    A, B = re.findall(r"\w+", a.lower()), " " + " ".join(re.findall(r"\w+", b.lower())) + " "
    return any(" " + " ".join(A[i:i + run]) + " " in B for i in range(len(A) - run + 1))


def turn(s, best, ask=ollama, rnd=random):
    """One round. Gives the storylet that won, who wrote it, the votes, and everything that was offered."""
    twists = rnd.sample(TWIST, len(MODELS)); got = [dict(best, old=True)] if best else []
    for m, t in zip(MODELS, twists):
        try: a = str(ask(m, WRITE, f"THE SCRAP ({s['title']}):\n{s['text'][:6000]}\n\nTHE QUESTION UNDER IT: {s['question']}\n" + (f"NEVER: {s['never']}\n" if s["never"] else "") + f"THIS TIME: {t}", {"type": "object", "properties": {"storylet": {"type": "string"}}, "required": ["storylet"]})["storylet"]).strip()
        except Exception: continue
        if 90 <= len(a.split()) <= 320 and not copied(a, s["text"]): got.append({"who": m, "twist": t, "text": a})
    if not got: return best, [], []
    votes = [0] * len(got)
    for m in MODELS:
        o = list(range(len(got))); rnd.shuffle(o)
        try: n = int(ask(m, VOTE, "\n\n".join(f"{i + 1}.\n{got[j]['text']}" for i, j in enumerate(o)), {"type": "object", "properties": {"number": {"type": "integer"}}, "required": ["number"]})["number"])
        except Exception: continue
        if 1 <= n <= len(got) and got[o[n - 1]]["who"] != m: votes[o[n - 1]] += 1
    top = max(votes); win = next((g for g, v in zip(got, votes) if v == top and g.get("old")), None) or got[votes.index(top)]          # on a tie, the old one keeps its place
    return {k: win[k] for k in ("who", "twist", "text")}, votes, got


def play(folder, rounds=3, ask=ollama, free=lambda: True, rnd=random):
    d = Path(folder); out = d / "grown"; out.mkdir(exist_ok=True); done = 0
    for r in range(rounds):
        for f in sorted(d.glob("*.md")):
            while not free(): time.sleep(20)
            s = seed(f); k = out / (s["name"] + ".json"); h = json.loads(k.read_text(encoding="utf-8")) if k.exists() else {"best": None, "rounds": []}
            h["best"], votes, got = turn(s, h["best"], ask, rnd); h["rounds"].append({"t": round(time.time()), "votes": votes, "offered": got}); k.write_text(json.dumps(h, ensure_ascii=False, indent=1), encoding="utf-8"); done += 1
            if h["best"]: (out / (s["name"] + ".md")).write_text(f"# {s['title']}\n\n{h['best']['text']}\n\n*Grown by FU ({h['best']['who']}) from an old scrap, after {len(h['rounds'])} rounds. Twist: {h['best']['twist']} Nobody has edited it.*\n", encoding="utf-8")
    return done


if __name__ == "__main__":
    here = Path(sys.argv[1]).parent / "wall" / "HERE"; quiet = lambda: not here.exists() or time.time() - here.stat().st_mtime > 90
    print(play(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 3, free=quiet), "turns")
