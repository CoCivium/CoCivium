"""CoNag: one small reminder, offered and never pushed.

A nag done right is a door that says it is open. So:
  1. One at a time, and only where the person already is: on FU's page, on the wall, or in the ember. It never pops up, makes a sound, or sends mail.
  2. It is true, it says why it is there, and it names something that takes a minute or less.
  3. "Not now" rests that kind for a day, then three, then nine: the less it is wanted, the quieter it gets. "Never this" ends that kind for good. "Done" is thanked by silence.
  4. Whatever the answer, it then keeps quiet about everything for four hours. Saying "not now" must never bring the next one.
  5. No guilt, no streaks, no counting how long somebody was away, no "FU misses you".
  6. It keeps what was said to it in one file on this PC (wall/nags.json), which anybody can read or delete.
A nag is a function of what FU can see. It returns a sentence, or nothing. Add one by adding a line to KINDS."""
import json, os, time
from pathlib import Path
DAY, HUSH = 86400, 4 * 3600


def load(p, d):
    try: return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError): return d


# kind, what it sees -> the sentence. In order of how much it matters. `v` is what look() gathers
KINDS = [
    ("rest", lambda v: "FU has stopped dreaming until somebody looks. It could not tell the dream from the page." if v["dream_rest"] else ""),
    ("tide", lambda v: "The tide is in. Five short things to judge, about five minutes." if v["tide_in"] else ""),
    ("back", lambda v: "A bigger AI has answered something you sent. It is waiting on the wall." if v["back"] else ""),
    ("chats", lambda v: v["chats"]),
    ("here", lambda v: "You can say it here. Begin a line with \"Claude\" and a bigger AI answers, about once a day. No chat window needed." if v["sent"] < 3 else ""),
    ("dream", lambda v: "FU had a dream. It is on FU's page, if you like that sort of thing." if v["dream_new"] else ""),
    ("ember", lambda v: "The small fire by the clock can be spoken to. Touch it once." if not v["ember"] else ""),
]


class Nag:
    def __init__(self, root): self.root = Path(root); self.f = self.root / "wall" / "nags.json"; self.kept = (0, None)

    def lately(self, tide_in=False):          # the pages ask several times a second; the files need not be read as often
        if time.time() - self.kept[0] > 20: self.kept = (time.time(), self.now(tide_in))
        return self.kept[1]

    def look(self, tide_in=False):
        r = self.root; W = load(r / "wall" / "wall.json", {"strokes": []})
        try: d = json.loads((r / "dream" / "dreams.jsonl").read_text(encoding="utf-8").splitlines()[-1])["t"]
        except (OSError, ValueError, IndexError, KeyError): d = ""
        s = load(self.f, {}); home = max((m.get("t", 0) for m in W.get("marks", []) if m.get("who") == "bigger"), default=0)          # only what is really on the wall
        return {"dream_rest": (r / "dream" / "REST").exists(), "tide_in": bool(tide_in), "back": home > s.get("back", {}).get("done", 0), "sent": len({x["id"] for x in W["strokes"] if x.get("go") or x.get("sent")}),
                "dream_new": bool(d) and time.mktime(time.strptime(d, "%Y-%m-%dT%H:%M")) > s.get("dream", {}).get("done", 0), "ember": (r / "fu_tray" / "ember_first_seen.txt").exists(), "chats": self.chats()}

    def chats(self):
        """Old conversations with other AIs. Asked for once; and told, when they are all read, that they may be put away."""
        h = load(self.root / "home" / "home.json", {})
        if not h.get("chats"): return "Your old chats with other AIs could live here too. On ChatGPT Business: Workspace settings, Members, the three dots beside your name, Export data if it is there. On other plans: Settings, Data controls. FU does the rest when the file lands in Downloads."
        return f"FU has read all {h['chats']} of your old chats. You may archive them where they came from, if you like." if h.get("read") == h["chats"] else ""

    def now(self, tide_in=False, t=None):
        t = t or time.time(); s = load(self.f, {})
        if t < s.get("quiet", {}).get("until", 0): return None
        v = self.look(tide_in)
        for k, say in KINDS:
            m = s.get(k, {})
            if m.get("never") or t < m.get("until", 0): continue
            w = say(v)
            if w: return {"kind": k, "say": w}
        return None

    def answer(self, kind, word, t=None):
        if kind not in dict(KINDS) or word not in ("done", "later", "never"): return
        t = t or time.time(); s = load(self.f, {}); m = s.setdefault(kind, {})
        if word == "never": m["never"] = True
        elif word == "done": m.update(done=t, n=0, until=t + DAY)
        else: m["n"] = m.get("n", 0) + 1; m["until"] = t + DAY * 3 ** min(m["n"] - 1, 5)
        s["quiet"] = {"until": t + HUSH}; self.kept = (0, None); q = self.f.with_suffix(".tmp"); q.write_text(json.dumps(s, indent=1), encoding="utf-8"); os.replace(q, self.f)
