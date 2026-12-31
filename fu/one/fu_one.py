"""FU in one file, for somebody who has never met us.
   python fu_one.py [folder] [--quiet]
It is the wall, with a first page of its own. It differs from FU at rick's house in four ways:
  1. No words can go to any outside AI. The door for that is taken out, and not only hidden.
  2. It uses whichever AI this computer already has, and works as a notebook when there is none.
  3. "Take everything" and "Stop" are on the first page. Nothing starts by itself with the computer, nothing is counted, nothing is reported to us.
  4. The numbers for somebody in danger are for more than one country."""
import io, json, os, sys, threading, time, urllib.request, webbrowser, zipfile
from pathlib import Path
HERE = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent)); sys.path.insert(0, str(HERE if (HERE / "wall.html").exists() else HERE.parent / "wall"))
import care, helper, wall

VERSION = "0.1"; PORT = int(os.environ.get("FU_ONE_PORT", 8766))
LIKED = ["qwen3:14b", "gemma3:12b", "phi4:14b", "qwen3:8b", "gemma3:4b", "qwen3:4b"]
OFFER = {"gemma3:4b": "3.3 GB. For most computers with 8 GB of memory. Quick, and often shallow.", "qwen3:14b": "9.3 GB. Needs a strong graphics card. Better company."}
LINES = "Canada and USA: call or text 9-8-8. UK and Ireland: 116 123. Elsewhere: findahelpline.com. In danger: your emergency number."
care.FIRST = "I'm glad you said it. Are you thinking about ending your life? Please talk to a person now. " + LINES + " I'm only a program, and you deserve a person. Who is near you that you could tell?"
care.THEM = "Take it seriously, and don't leave them alone with it. Ask them plainly if they are thinking of ending their life: asking helps, it doesn't plant it. You can call for advice too. " + LINES
care.UNDER = " (" + LINES + ")"
helper.WISHED = "That's a wish about this wall. I can't change it myself. If you'd like us to know, tell us at github.com/CoCivium/CoCivium. Nothing is sent from here."
helper.FACTS = "\n".join(l for l in helper.FACTS.splitlines() if "bigger AI\"" not in l and "sparks" not in l) + "\n- Nothing written here is sent to anybody. The one exception is the word \"talk\", which uses Windows' own listening.\n- \"Back to FU\", top left, opens the first page. There you can take a copy of everything, or stop FU."
helper.SAY = helper.SAY.replace("a person or a bigger AI should look", "a person should look"); helper.SAY = helper.SAY[:helper.SAY.index("HOW THIS WALL WORKS")] + helper.FACTS + helper.SAY[helper.SAY.index("\n\nAnswer in 15"):]


def have():
    """The AIs on this computer, or None if Ollama isn't answering."""
    try: return [m["name"] for m in json.loads(urllib.request.urlopen(wall.OLLAMA + "/api/tags", timeout=1.5).read())["models"] if "embed" not in m["name"] and "cloud" not in m["name"]]
    except (OSError, ValueError, KeyError): return None


def choose(names):
    names = names or []; return next((m for m in LIKED if m in names), names[0] if names else "")


class Wall(wall.Wall):
    def write(self, sid, text, after=None):
        super().write(sid, text, after)
        with self.lock:
            for s in self.d["strokes"]:
                if s.pop("go", None): self.save({"kept_here": s["id"]})
    def carry(self, sid, go): pass
    def home_again(self): pass
    def gauge(self, now): return None
    def _warm(self): self.front.model and super()._warm()
    def turn(self, now, last):
        s = self.d["strokes"] and max(self.d["strokes"], key=lambda s: s["t"])
        if not self.front.model and not (s and care.hit(s["text"]) | care.other(s["text"])): return False          # a notebook, until there is an AI. The fixed words need none
        return super().turn(now, last)


class Front:
    def __init__(self, w): self.w = w; w.front = self; self.model = ""; self.names = None; self.at = 0; self.got = {}; self.stop = threading.Event(); self.look()

    def look(self):
        if time.time() - self.at < 4: return
        self.at = time.time(); self.names = have(); self.model = choose(self.names)
        if self.model: wall.FIRST = self.model; wall.MODELS = [self.model]; wall.CTX = 12288 if "14b" in self.model or "12b" in self.model else 8192

    def state(self): return {"one": True, "nag": None, "voice": False}

    def zip(self):
        b = io.BytesIO(); d = self.w.dir
        with self.w.lock, zipfile.ZipFile(b, "w", zipfile.ZIP_DEFLATED) as z:
            for f in ("WALL.md", "wall.json", "history.jsonl"):
                if (d / f).exists(): z.write(d / f, f)
            z.writestr("READ ME.txt", "Everything FU kept for you.\nWALL.md is your words and FU's notes, readable in any text program.\nwall.json is the same for a program to read.\nhistory.jsonl is every change, including what you later removed.\n")
        return b.getvalue()

    def get(self, path):
        if path == "/": return 200, (HERE / "one.html").read_bytes(), "text/html"
        if path == "/everything.zip": return 200, self.zip(), "application/zip"
        if path == "/one":
            self.look(); return 200, json.dumps({"version": VERSION, "ollama": self.names is not None, "model": self.model, "folder": str(self.w.dir), "paragraphs": sum(bool(s["text"].strip()) for s in self.w.d["strokes"]), "getting": self.got, "offer": OFFER}).encode()
        if path in ("/home", "/voice"): return 404, b"{}"

    def post(self, path, b):
        if path in ("/write", "/rub", "/here", "/talk"): return None
        if path == "/stop": threading.Timer(.4, self.stop.set).start(); return 200
        if path == "/folder" and os.name == "nt": os.startfile(self.w.dir); return 200
        if path == "/get" and b["model"] in OFFER and not self.got.get("busy"): self.got = {"busy": True, "model": b["model"], "done": 0}; threading.Thread(target=self.fetch, daemon=True).start(); return 200
        return 404

    def fetch(self):
        """The person pressed a button that names the AI and its size. Ollama does the fetching."""
        try:
            r = urllib.request.Request(wall.OLLAMA + "/api/pull", json.dumps({"model": self.got["model"]}).encode(), {"Content-Type": "application/json"})
            for l in urllib.request.urlopen(r, timeout=600):
                d = json.loads(l)
                if d.get("error"): raise ValueError(d["error"])
                if d.get("total"): self.got["done"] = max(self.got["done"], round(100 * d.get("completed", 0) / d["total"])) if d["total"] > 1e8 else self.got["done"]
            self.got = {}; self.at = 0
        except (OSError, ValueError) as e: self.got = {"failed": str(e)[:200]}


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]; url = f"http://127.0.0.1:{PORT}/"; quiet = "--quiet" in sys.argv
    try: running = json.loads(urllib.request.urlopen(url + "one", timeout=1).read()).get("version")
    except (OSError, ValueError): running = None
    if running: quiet or wall.show(url); return
    w = Wall(Path(a[0]) if a else Path.home() / "Documents" / "FU" / "wall"); f = Front(w); srv = wall.serve(w, PORT, f)
    threading.Thread(target=w.burn, daemon=True).start(); threading.Thread(target=srv.serve_forever, daemon=True).start()
    quiet or wall.show(url); f.stop.wait(); srv.shutdown()


if __name__ == "__main__": main()
