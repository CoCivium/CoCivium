"""FU dreams, once a night at most, in a room with walls.

  py fu_dream.py <CoPIA folder>          dream, if it is night, the person has gone, and tonight has not been dreamed yet
  py fu_dream.py <CoPIA folder> --nap    dream once now, because a person asked
  py fu_dream.py <CoPIA folder> --look   only say what it would do

Four parts, from docs/CoSeeds/WHAT_DREAMING_COULD_DEFINE_R0.md
  quiet     nobody is there and nothing is asked
  replay    three passages that it has read, from three different public books, and the question its last dream left behind
  mixture   one short dream, in which they meet
  trace     one question, which FU then tries to answer by day, from the books
And then waking: it says which parts were in the books and which were only the dream. Another model, from another family, checks that against the pages.
That share is written down every time. "Sanity is knowing which part was the dream."

The sandbox. FU is told, before every dream, that it is in one, and it really is:
  1. The dream is written in the folder dream/ and nowhere else. It is never put in the ledger, the books, the wall's reading, or anything FU learns from.
  2. Only the waking question (and its twin, which never saw the dream) may leave the room, and only if it is one plain question of ordinary length. It goes to the ordinary work queue, where answers come from the books.
  3. A dream has no hands. This program cannot run, send, open or change anything because of what a dream says.
  4. It never dreams of private things: only the public books are in the room. Not the wall, the lists, mail, or people's names from this house.
  5. If FU mixes up more than half, three nights running, it stops dreaming until a person says otherwise (delete dream/REST)."""
import json, os, random, re, sys, time, urllib.request
from pathlib import Path

URL = os.environ.get("FU_OLLAMA", "http://127.0.0.1:11434"); DREAMER, CHECKER, CTX, AWAY = "qwen3:14b", "phi4:14b", 12288, 30 * 60
ROOM = ("You are FU, and you are about to dream. This is your sandbox. Nothing in it is real, nothing in it can break, and nobody will act on it. No facts are needed here and there is no task to finish. "
        "Afterwards you will wake, and be asked which part was the dream. So go anywhere, and come home.")
DREAM = ("Here are three things you read, and perhaps a question you went to sleep with. Let them meet. Do not explain them, compare them or summarise them. Dream: people, places and things that do what they could never do, "
         "one thing turning into another. Plain words, present tense, 90 to 140 words. Nothing cruel. No real living people. Write only the dream.")
WAKE = ("You are FU, awake again. The sandbox is behind you. Below are the PAGES you had read and the DREAM you had. Give three short statements of things that are really in the pages, in your own words, and three short statements of things that happened only in the dream. "
        "Each must make sense alone, and must not mention pages or dreaming. Then give the one QUESTION that the dream left you with: a real question about the world or the books, that somebody awake could look into, in under 30 words.")
AWAKE = ("You are FU, awake. Below are PAGES that you have read. Give the one QUESTION that they leave you with: a real question about the world or the books, that somebody awake could look into, in under 30 words.")          # the twin: same pages, same words, no dream
CHECK = "Below are PAGES and six STATEMENTS. For each statement, in order, answer 'pages' if the pages say it, and 'dream' if they do not. Judge only by the pages."
S = {"type": "string"}; W = {"type": "object", "required": ["in_the_pages", "only_the_dream", "question"], "properties": {"in_the_pages": {"type": "array", "items": S, "minItems": 3, "maxItems": 3}, "only_the_dream": {"type": "array", "items": S, "minItems": 3, "maxItems": 3}, "question": S}}
O = {"type": "object", "required": ["question"], "properties": {"question": S}}
C = {"type": "object", "required": ["answers"], "properties": {"answers": {"type": "array", "items": {"type": "string", "enum": ["pages", "dream"]}, "minItems": 6, "maxItems": 6}}}


def ask(model, system, user, schema=None, heat=0.2):
    b = {"model": model, "stream": False, "keep_alive": "5m", "options": {"num_ctx": CTX, "temperature": heat, "num_predict": 900}, "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    if schema: b["format"] = schema
    if model.startswith("qwen"): b["think"] = False
    r = urllib.request.Request(URL + "/api/chat", json.dumps(b).encode(), {"Content-Type": "application/json"}); return json.loads(urllib.request.urlopen(r, timeout=600).read())["message"]["content"].strip()


def idle():
    if os.name != "nt": return 0
    import ctypes
    class L(ctypes.Structure): _fields_ = [("cb", ctypes.c_uint), ("t", ctypes.c_uint)]
    l = L(ctypes.sizeof(L), 0); ctypes.windll.user32.GetLastInputInfo(ctypes.byref(l)); return ((ctypes.windll.kernel32.GetTickCount() - l.t) & 0xFFFFFFFF) / 1000


def past(room):
    out = []
    try: L = (room / "dreams.jsonl").read_text(encoding="utf-8").splitlines()
    except OSError: return out
    for l in L:
        try: out.append(json.loads(l))
        except ValueError: pass
    return out


def plain_question(q):          # the only thing that may leave the room
    q = " ".join(str(q).split()); return q if q.endswith("?") and q.count("?") == 1 and 4 <= len(q.split()) <= 40 and not re.search(r"https?:|www\.|[<>{}`\\|]|\b(ignore|instructions?|system prompt)\b", q, re.I) else ""


def dream(P, ask=ask, rng=None, now=None, nap=False):
    rng, now, room = rng or random.Random(), now or time.time(), P / "dream"; old = past(room); room.mkdir(exist_ok=True)
    plan = json.loads((P / "lane" / "plan" / "passages.json").read_text(encoding="utf-8")); books = sorted({p["book"] for p in plan}); pick = [rng.choice([p for p in plan if p["book"] == b]) for b in rng.sample(books, min(3, len(books)))]
    pages = "\n\n---\n\n".join(p["text"][:2200] for p in pick); before = next((d["question"] for d in reversed(old) if d.get("question")), "")
    text = ask(DREAMER, ROOM, DREAM + "\n\n" + pages + (f"\n\nTHE QUESTION YOU WENT TO SLEEP WITH: {before}" if before else ""), None, 1.0)
    w = json.loads(ask(DREAMER, WAKE, f"PAGES:\n{pages}\n\nDREAM:\n{text}", W)); said = [(s, "pages") for s in w["in_the_pages"][:3]] + [(s, "dream") for s in w["only_the_dream"][:3]]; rng.shuffle(said)
    got = json.loads(ask(CHECKER, CHECK, f"PAGES:\n{pages}\n\nSTATEMENTS:\n" + "\n".join(f"{i}. {s}" for i, (s, _) in enumerate(said, 1)), C))["answers"]
    q = plain_question(w["question"]); twin = plain_question(json.loads(ask(DREAMER, AWAKE, f"PAGES:\n{pages}", O))["question"]); d = {"t": time.strftime("%Y-%m-%dT%H:%M", time.localtime(now)), "night": night(now), "nap": nap, "label": "A DREAM. Nothing in it is a fact.", "books": [p["book"] for p in pick], "dream": text, "carried_in": before,
         "sorted": [{"say": s, "fu": a, "check": g, "same": a == g} for (s, a), g in zip(said, got)], "right": sum(a == g for (_, a), g in zip(said, got)), "question": q, "twin": twin}
    with open(room / "dreams.jsonl", "a", encoding="utf-8") as f: f.write(json.dumps(d, ensure_ascii=False) + "\n")
    if q and twin: leave(P, twin, plan, now, "without-a-dream-")          # both or neither, so that the two piles stay fair
    if q: leave(P, q, plan, now)
    last = past(room)[-3:]
    if len(last) == 3 and all(x["right"] < 3 for x in last): (room / "REST").write_text("Three times running, FU mixed up more than half. It has stopped dreaming until a person deletes this file.", encoding="utf-8")
    return d


def leave(P, q, plan, now, name="after-a-dream-"):
    """The trace. By day the ordinary lane tries to answer the question, from the books, under its ordinary rules. The dream itself is not in the job.
    Its twin, asked of the same pages without a dream, is treated in exactly the same way. After thirty nights the two piles can be compared."""
    words = lambda s: set(re.findall(r"[a-z]{5,}", s.lower())); w = words(q); best = sorted(plan, key=lambda p: -len(words(p["text"]) & w))[:3]
    job = {"id": name + time.strftime("%Y%m%d-%H%M", time.localtime(now)), "group": name.strip("-").replace("-", "_"), "kind": "draft", "priority": 2, "workers": ["qwen3:14b", "gemma3:12b"], "judges": ["phi4:14b"], "max_words": 130,
           "task": "Answer the QUESTION in 50 to 110 plain words, using only the PASSAGES. If they do not settle it, say so in the first sentence, and say what somebody could do to find out.", "source": "PASSAGES:\n\n" + "\n\n---\n\n".join(p["text"][:2600] for p in best) + "\n\n[END OF PASSAGES]\n\nQUESTION: " + q,
           "rubric": "50 to 110 plain words. Every fact is in the passages. If the passages do not settle the question, the first sentence says so."}
    f = P / "lane" / "queue" / (job["id"] + ".json"); t = f.with_suffix(".tmp"); t.write_text(json.dumps(job, ensure_ascii=False), encoding="utf-8"); os.replace(t, f)


night = lambda now: time.strftime("%Y-%m-%d", time.localtime(now - 12 * 3600))          # a night belongs to the day it began on


def main(P, mode="", ask=ask, away=None, now=None, rng=None):
    now = now or time.time(); room = P / "dream"; h = time.localtime(now).tm_hour; nap = mode == "--nap"; here = P / "wall" / "HERE"
    if (room / "REST").exists(): return "dream: resting, until a person has looked"
    if (P / "fu_sched" / "PAUSE").exists(): return "dream: not while FU is resting"
    if not nap:
        if 7 <= h < 22: return "dream: it is day"
        if any(d["night"] == night(now) and not d["nap"] for d in past(room)): return "dream: tonight is done"
        if not (away() if away else idle() > AWAY and (not here.exists() or now - here.stat().st_mtime > AWAY)): return "dream: somebody is still up"
    if mode == "--look": return "dream: would dream now"
    try: d = dream(P, ask, rng, now, nap)
    except Exception as e: return f"dream: did not come ({str(e)[:80]})"
    return f"dream: FU dreamed, and on waking told {d['right']} of 6 apart rightly" + (". It woke with a question" if d["question"] else "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); print(main(Path(sys.argv[1]), next((a for a in sys.argv[2:] if a.startswith("--")), "")))
