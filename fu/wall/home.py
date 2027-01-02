"""FU's home page: what FU is doing, the lists people and FU share, what it found, and the details for anyone who wants them.
Reads FU's own files and changes nothing in them, except: the lists, the pause file, and permission for ten more waves. All three need a person's click."""
import cards, care, meaning, nag, tide
import hashlib, json, os, re, tempfile, threading, time, uuid
from collections import OrderedDict
from pathlib import Path

START = [("fu", "What FU needs to become", [("Works day and night by itself", 1), ("Keeps its own clock", 1), ("Finds the questions our books do not answer", 1), ("A wall you can write on", 1), ("Ten careful waves without a slip", 0),
          ("One useful job with the internet cable out", 0), ("Starts again on a second machine", 0), ("CoChat knows what FU is", 0), ("Its memory switched back on, safely", 0), ("A stranger installs it, uses it, and leaves with everything", 0)]),
         ("you", "For you, when you feel like it", []), ("home", "Around the house", [])]


PETALS = 5; VOTERS = ["qwen3:14b", "gemma3:12b", "phi4:14b"]
WHICH = ("You are one of a small household of people and AIs. Each of you has five petals to give to the things FU, a small home-made AI helper, should do next. Choose the ONE that matters most, and a second. "
         "Think about what would hurt most if it stayed undone. Then give your reason in one plain sentence of at most 22 words, about the first choice. Do not flatter anyone.")


def read(p, d=""):
    try: return Path(p).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError): return d


def load(p, d):
    try: return json.loads(read(p))
    except ValueError: return d


class Home:
    def __init__(self, root):
        self.root = Path(root); (self.root / "wall").mkdir(parents=True, exist_ok=True); self.tide = tide.Tide(self.root); self.nag = nag.Nag(self.root); self.mean = meaning.Meaning(self.root); self.f = self.root / "wall" / "lists.json"; self.lock = threading.RLock(); self.lists = load(self.f, None) or [{"id": i, "name": n, "items": [{"id": uuid.uuid4().hex[:10], "text": t, "done": bool(d)} for t, d in x]} for i, n, x in START]
        if not self.f.exists(): self.save()
        self.vf = self.root / "wall" / "votes.json"; self.votes = load(self.vf, {})

    # The garden. Everyone gets five petals. The others' petals stay hidden until the person has given all of theirs, so that nobody is swayed.
    def seeds(self): return [i for i in next((l for l in self.lists if l["id"] == "fu"), {"items": []})["items"] if not i["done"]][:16]

    def keep(self, event):
        t = self.vf.with_suffix(".tmp"); t.write_text(json.dumps(self.votes, ensure_ascii=False, indent=1), encoding="utf-8"); os.replace(t, self.vf)
        with open(self.vf.with_name("votes_history.jsonl"), "a", encoding="utf-8") as f: f.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S"), **event}, ensure_ascii=False) + "\n")

    def petal(self, item, by):
        with self.lock:
            live = {i["id"] for i in self.seeds()}; mine = self.votes.setdefault("you", {"give": {}}); g = mine["give"]
            if item not in live or by not in (1, -1): return
            if by == 1 and sum(n for k, n in g.items() if k in live) < PETALS: g[item] = g.get(item, 0) + 1
            if by == -1 and g.get(item, 0) > 0: g[item] -= 1
            self.keep({"voter": "you", "give": g})

    def garden(self):
        with self.lock:
            s = self.seeds(); live = {i["id"] for i in s}; mine = {k: n for k, n in self.votes.get("you", {"give": {}})["give"].items() if k in live and n}; left = PETALS - sum(mine.values()); others = {v: self.votes[v] for v in VOTERS if v in self.votes} if left == 0 else {}
            return {"left": left, "waiting": sum(v in self.votes and self.votes[v]["of"] == self.sign() for v in VOTERS), "reasons": [{"who": v, "for": next((i["text"] for i in s if i["id"] == o["first"]), ""), "why": o["why"]} for v, o in others.items() if o["first"] in live],
                    "blooms": [{"id": i["id"], "text": i["text"], **self.mean.of(i["text"]), "by": {**({"you": mine[i["id"]]} if i["id"] in mine else {}), **{v: o["give"][i["id"]] for v, o in others.items() if o["give"].get(i["id"])}}} for i in s]}

    def sign(self): s = self.seeds(); return hashlib.sha256(("|".join(i["id"] for i in s) + self.mean.sign([i["text"] for i in s])).encode()).hexdigest()[:12]          # when a meaning changes, the AIs vote again

    def poll(self, ask):
        """Ask one AI that has not voted on the present choices. They never see the person's petals, or each other's."""
        if self.mean.guess([i["text"] for i in self.seeds()], ask, VOTERS[0]): return True
        with self.lock: s = self.seeds(); of = self.sign()
        if len(s) < 3: return False
        for v in VOTERS:
            if self.votes.get(v, {}).get("of") == of or time.time() < self.votes.get(v, {}).get("again", 0): continue
            r = VOTERS.index(v) * 2; o = s[r % len(s):] + s[:r % len(s)]                       # each reads the list from a different place, so that being first is no advantage
            try:
                a = ask(v, WHICH, "\n".join(f"{n}. {i['text'][:120]}" + (f" (It means: {m['means']} {meaning.STATE.get(m['state'], '')})" if (m := self.mean.of(i["text"]))["means"] else "") for n, i in enumerate(o, 1)), {"type": "object", "properties": {"first": {"type": "integer"}, "second": {"type": "integer"}, "why": {"type": "string"}}, "required": ["first", "second", "why"]})
                x, y = o[int(a["first"]) - 1], o[int(a["second"]) - 1]; assert x is not y and int(a["first"]) > 0 and int(a["second"]) > 0; new = {"of": of, "first": x["id"], "give": {x["id"]: 3, y["id"]: 2}, "why": " ".join(str(a["why"]).split())[:240]}
            except Exception: new = {**self.votes.get(v, {"give": {}, "first": "", "why": ""}), "of": self.votes.get(v, {}).get("of", ""), "again": time.time() + 900}
            with self.lock: self.votes[v] = new; self.keep({"voter": v, **new})
            return True
        return False

    def save(self):
        with self.lock:
            self.f.parent.mkdir(parents=True, exist_ok=True); t = self.f.with_suffix(".tmp"); t.write_text(json.dumps(self.lists, ensure_ascii=False, indent=1), encoding="utf-8"); os.replace(t, self.f)
            (self.f.parent / "LISTS.md").write_text("\n".join(f"## {l['name']}\n\n" + "".join(f"- [{'x' if i['done'] else ' '}] {i['text']}\n" for i in l["items"]) for l in self.lists), encoding="utf-8")     # opens in any notes program

    def change(self, b):
        op, text = b["op"], " ".join(str(b.get("text", "")).split())[:300]
        with self.lock:
            if op == "newlist":
                if text and len(self.lists) < 30: self.lists.append({"id": uuid.uuid4().hex[:8], "name": text, "items": []})
            else:
                l = next(x for x in self.lists if x["id"] == b["list"])
                if op == "add" and text and len(l["items"]) < 300: l["items"].append({"id": uuid.uuid4().hex[:10], "text": text, "done": False})
                elif op == "droplist" and not l["items"]: self.lists.remove(l)
                elif op in ("tick", "drop"):
                    i = next(x for x in l["items"] if x["id"] == b["item"]); i.update(done=not i["done"]) if op == "tick" else l["items"].remove(i)
            self.save()

    def note(self, kind, words):
        with open(self.root / "fu_sched" / "events.jsonl", "a", encoding="utf-8") as f: f.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "who": "a person, from the home page", "kind": kind, "detail": words}) + "\n")

    def pause(self, on, word=""):
        """A rest lasts an hour: the keeper ends it. A full stop lasts until a person ends it, and needs the word STOP, typed."""
        p = self.root / "fu_sched" / "PAUSE"; full = on and word == "STOP"
        p.write_text("FULL" if full else "", encoding="ascii") if on else p.unlink(missing_ok=True); self.note("pause" if on else "resume", "stopped until a person starts it again" if full else "resting for an hour" if on else "carry on")

    def more(self):
        f = self.root / "lane" / "plan" / "waves.json"; s = load(f, None)
        if s and not s["half"]: s["since"] = s["n"]; s["stopped"] = s["rest"] = ""; t = f.with_suffix(".tmp"); t.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8"); os.replace(t, f); self.note("waves", "a person let it answer questions again")

    def events(self, n=60):
        out = []
        try:
            with open(self.root / "fu_sched" / "events.jsonl", "rb") as f: f.seek(0, 2); f.seek(max(0, f.tell() - 40000)); L = f.read().decode("utf-8", "ignore").splitlines()[1:]
        except OSError: L = []
        for l in L:
            try: e = json.loads(l)
            except ValueError: continue
            d = str(e.get("detail", "")); m = re.search(r"lane: (\d+) checks finished, (\d+) waiting", d); r = re.search(r"wrote (\d+) jobs[^\"\\]*", d); w = re.search(r"wave (\d+): wrote (\d+) jobs \((\w+)\)", d)
            if e.get("kind") == "plan" or "new=0" in d: continue                                          # "I am about to look", and "nothing new"
            words = f"Wave {w[1]}: " + ("writing four answers and one trap" if w[3] == "write" else "judging them") if w else f"Finished {m[1]} jobs. {m[2]} to go." if m else "Set itself " + r[0][6:] if r else "New post in the shared letter box" if "coinbox_watch" in d else d
            out.append({"t": str(e.get("t", ""))[:16].replace("T", " "), "say": words[:240]})
        return out[-n:][::-1]

    def days(self):
        d = OrderedDict()
        for l in read(self.root / "autoevo" / "log.csv").splitlines()[1:]:
            x = l.split(",")
            if len(x) > 5 and "calibration" not in x[1]: a = d.setdefault(x[0], [0, 0]); a[1] += 1; a[0] += x[5] == "True"
        return [{"day": k, "good": g, "all": n} for k, (g, n) in list(d.items())[-14:]]

    TODAY = ("Waits for you", "What changed", "Chats")          # the page has more, such as what waits for an AI, which a person needn't see

    def today(self, f=None):
        """One view of what every AI session did, so that a person needn't follow the sessions. They write it together in the shared letter box, and FU only shows it."""
        f = f or next((x for x in (self.root / "wall" / "TODAY.md", Path(tempfile.gettempdir()) / "CoInbox" / "work" / "TODAY.md") if x.exists()), None); t = read(f) if f else ""; out = []
        for h, body in re.findall(r"^## (.+?)\s*\n(.*?)(?=^## |\Z)", t, re.S | re.M):
            if h in self.TODAY: out.append({"head": h, "lines": [" ".join(x.split())[:400] for x in re.findall(r"^(?:-|\d+\.) (.+?)(?=\n(?:-|\d+\.) |\n\s*\n|\Z)", body, re.S | re.M)][:12]})
        try: made = time.strftime("%H:%M", time.localtime(Path(f).stat().st_mtime)) if t else ""
        except OSError: made = ""
        n = re.search(r"^\*\*Not shown:\*\* (.+)$", t, re.M); return {"made": made, "not": n[1] if n else "", "parts": sorted((x for x in out if x["lines"]), key=lambda x: self.TODAY.index(x["head"]))}

    # Where the person talks: on the wall, or in the chat programs. The wall is the normal place. The switch only decides what opens by itself.
    def place(self): return "chats" if read(self.root / "wall" / "place.txt").strip() == "chats" else "wall"

    def move(self, to):
        if to in ("wall", "chats"): (self.root / "wall" / "place.txt").write_text(to, encoding="ascii")

    def desk(self):
        """What the wall shows under "For you": what waits, and what changed, from every AI, without opening a chat."""
        t = self.today(); return {**t, "parts": [x for x in t["parts"] if x["head"] != "Chats"], "place": self.place()}

    def due(self): return sum(len(x["lines"]) for x in self.today()["parts"] if x["head"] == "Waits for you")

    def score(self, now=None):
        """How the wall has done, day by day, from its own record: how many answers, how fast, and what a bigger AI was asked and answered. Slow ones count too."""
        D = OrderedDict()
        for e in filter(None, map(load_line, read(self.root / "wall" / "history.jsonl").splitlines())):
            d = D.setdefault(time.strftime("%Y-%m-%d", time.localtime(e.get("t", 0))), {"times": [], "sent": set(), "back": 0})
            if "quick" in e: d["times"].append(e.get("after", 0))
            if "carry" in e: (d["sent"].add if e["go"] else d["sent"].discard)(e["carry"])
            if e.get("came_home"): d["back"] += len(e["came_home"])
        return [{"day": k, "n": len(v["times"]), "mid": sorted(v["times"])[len(v["times"]) // 2] if v["times"] else None, "worst": max(v["times"], default=None), "sent": len(v["sent"]), "back": v["back"]} for k, v in list(D.items())[-14:] if v["times"] or v["sent"] or v["back"]][::-1]

    def nudge(self):
        """One small reminder, or none. See nag.py."""
        if care.recent(load(self.root / "wall" / "wall.json", {"strokes": []})["strokes"], time.time()): return None
        try: w = load(self.root / "lane" / "plan" / "waves.json", {"waves": []}); t = self.tide.look(w["waves"]) if time.time() - self.nag.kept[0] > 20 else {}; return self.nag.lately(t.get("in") and not t.get("done"))
        except Exception: return None

    def mood(self):
        """What the fire on the wall is made of: only things FU has measured."""
        h = load(self.root / "fu_sched" / "health_v2.json", {}); T = [x for x in map(load_line, read(self.root / "lane" / "TIMES.jsonl").splitlines()[-1:]) if x]
        return {"health": h.get("state", "UNKNOWN") if time.time() - h.get("observed_epoch", 0) < 400 else "UNKNOWN", "resting": (self.root / "fu_sched" / "PAUSE").exists(), "stage": T[-1]["stage"] if T and "took_s" not in T[-1] else ""}

    def state(self, gauge, last=""):
        h = load(self.root / "fu_sched" / "health_v2.json", {}); w = load(self.root / "lane" / "plan" / "waves.json", {"n": 0, "limit": 10, "half": "", "stopped": "", "waves": []}); T = [load_line(l) for l in read(self.root / "lane" / "TIMES.jsonl").splitlines()]; T = [t for t in T if t]
        paused = (self.root / "fu_sched" / "PAUSE").exists(); fresh = time.time() - h.get("observed_epoch", 0) < 400
        wonders = [m.strip() for m in re.findall(r"^\d+\. (.+?)\s*$", read(self.root / "lane" / "WONDERS.md"), re.M)]
        return {"paused": paused, "full": paused and read(self.root / "fu_sched" / "PAUSE").strip() == "FULL", "health": {"state": h.get("state", "") if fresh else "UNKNOWN", "checks": [{"name": c["name"], "ok": c["ok"], "say": c["detail"]} for c in h.get("checks", [])]}, "gauge": gauge,
                "page": hashlib.sha256((Path(__file__).with_name("home.html")).read_bytes()).hexdigest()[:12], "stage": T[-1]["stage"] if T and "took_s" not in T[-1] else "", "times": T[-8:], "lists": self.lists, "garden": self.garden(), "wonders": wonders, "events": self.events(), "days": self.days(),
                "waves": {"n": len(w["waves"]), "rest": bool(w.get("rest")), "going": bool(w["half"]), "stopped": w["stopped"], "list": [{"n": x["n"], "trap_ok": x["trap_ok"], "good": sum(i["good"] for i in x["items"] if not i["trap"]), "of": sum(not i["trap"] for i in x["items"])} for x in w["waves"][-10:]]},
                "diary": [t for t in map(load_line, read(self.root / "lane" / "days.jsonl").splitlines()) if t][-60:][::-1],
                "cards": [c[1] for c in cards.CARDS], "count": load(self.root / "count" / "state.json", {}), "nag": self.nudge(), "dreams": [d for d in map(load_line, read(self.root / "dream" / "dreams.jsonl").splitlines()) if d][-14:][::-1], "dream_rest": (self.root / "dream" / "REST").exists(),
                "tide": self.tide.look(w["waves"]),
                "score": self.score(), "tune": {k: v for k, v in load(self.root / "tune" / "tune.json", {}).items() if k in ("tried", "found", "at_once", "trying")},
                "today": self.today(), "replies": [{"note": f.stem, "text": read(f)[:20000]} for f in sorted((self.root / "stim" / "answers").glob("*.md"), reverse=True)[:20]],
                "evolve": {k: v for k, v in load(self.root / "lane" / "plan" / "evolve.json", {}).items() if k in ("n", "half", "now", "rest", "rounds")},
                "answers": [{**{k: i[k] for k in ("q", "book", "answer", "good")}, "silent": bool(i.get("silent", i.get("votes") and set(i["votes"]) == {"admits"}))} for x in reversed(w["waves"][-15:]) for i in x["items"] if not i["trap"]]}


def load_line(l):
    try: return json.loads(l)
    except ValueError: return None
