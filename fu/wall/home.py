"""FU's home page: what FU is doing, the lists people and FU share, what it found, and the details for anyone who wants them.
Reads FU's own files and changes nothing in them, except: the lists, the pause file, and permission for ten more waves. All three need a person's click."""
import json, os, re, threading, time, uuid
from collections import OrderedDict
from pathlib import Path

START = [("fu", "What FU needs to become", [("Works day and night by itself", 1), ("Keeps its own clock", 1), ("Finds the questions our books do not answer", 1), ("A wall you can write on", 1), ("Ten careful waves without a slip", 0),
          ("One useful job with the internet cable out", 0), ("Starts again on a second machine", 0), ("CoChat knows what FU is", 0), ("Its memory switched back on, safely", 0), ("A stranger installs it, uses it, and leaves with everything", 0)]),
         ("you", "For you, when you feel like it", []), ("home", "Around the house", [])]


def read(p, d=""):
    try: return Path(p).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError): return d


def load(p, d):
    try: return json.loads(read(p))
    except ValueError: return d


class Home:
    def __init__(self, root):
        self.root = Path(root); self.f = self.root / "wall" / "lists.json"; self.lock = threading.RLock(); self.lists = load(self.f, None) or [{"id": i, "name": n, "items": [{"id": uuid.uuid4().hex[:10], "text": t, "done": bool(d)} for t, d in x]} for i, n, x in START]
        if not self.f.exists(): self.save()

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

    def pause(self, on):
        p = self.root / "fu_sched" / "PAUSE"; p.touch() if on else p.unlink(missing_ok=True); self.note("pause" if on else "resume", "paused" if on else "carry on")

    def more(self):
        f = self.root / "lane" / "plan" / "waves.json"; s = load(f, None)
        if s and not s["half"]: s["limit"] = s["n"] + 10; s["stopped"] = ""; t = f.with_suffix(".tmp"); t.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8"); os.replace(t, f); self.note("waves", "ten more waves allowed")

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

    def state(self, gauge, last=""):
        h = load(self.root / "fu_sched" / "health_v2.json", {}); w = load(self.root / "lane" / "plan" / "waves.json", {"n": 0, "limit": 10, "half": "", "stopped": "", "waves": []}); T = [load_line(l) for l in read(self.root / "lane" / "TIMES.jsonl").splitlines()]; T = [t for t in T if t]
        paused = (self.root / "fu_sched" / "PAUSE").exists(); fresh = time.time() - h.get("observed_epoch", 0) < 400
        wonders = [m.strip() for m in re.findall(r"^\d+\. (.+?)\s*$", read(self.root / "lane" / "WONDERS.md"), re.M)]
        return {"paused": paused, "health": {"state": h.get("state", "") if fresh else "UNKNOWN", "checks": [{"name": c["name"], "ok": c["ok"], "say": c["detail"]} for c in h.get("checks", [])]}, "gauge": gauge,
                "stage": T[-1]["stage"] if T and "took_s" not in T[-1] else "", "times": T[-8:], "lists": self.lists, "wonders": wonders, "events": self.events(), "days": self.days(),
                "waves": {"n": len(w["waves"]), "limit": w["limit"], "going": bool(w["half"]), "stopped": w["stopped"], "list": [{"n": x["n"], "trap_ok": x["trap_ok"], "good": sum(i["good"] for i in x["items"] if not i["trap"]), "of": sum(not i["trap"] for i in x["items"])} for x in w["waves"]]},
                "answers": [{k: i[k] for k in ("q", "book", "answer", "good")} for x in reversed(w["waves"]) for i in x["items"] if not i["trap"]]}


def load_line(l):
    try: return json.loads(l)
    except ValueError: return None
