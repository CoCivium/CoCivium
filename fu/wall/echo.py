"""Near this: when somebody writes on the wall, FU shows one older page about the same thing, if it's fairly sure. Otherwise nothing.
A small free AI at home compares meanings (see fu/priors/fu_echo.py, where this was tried first). Nothing leaves the computer, and no words are written by an AI: only the page's own title, its day, and a way to open it.
It looks only in the folders named in wall/pages.txt, one on each line, so without that file it's off. "Not this one" hides a page for good. It keeps quiet beside anything heavy: an old page is the wrong thing to offer then."""
import array, base64, hashlib, json, math, operator, os, re, sys, threading, time, urllib.request
from pathlib import Path
MODEL, SIZE, SURE, WORDS = "qwen3-embedding:0.6b", 512, .62, 10
OLLAMA = os.environ.get("FU_OLLAMA", "http://127.0.0.1:11434")
LISTS = re.compile(r"MASTER_LIST|PUBLICATIONS|census|PICK_ONE|README|/NOW\.md|earlier/|Archive/", re.I)
LEAD = "Instruct: Given a note, find earlier passages about the same idea\nQuery: "


def embed(texts): return json.load(urllib.request.urlopen(urllib.request.Request(OLLAMA + "/api/embed", json.dumps({"model": MODEL, "input": texts, "truncate": True, "keep_alive": "10m"}).encode(), {"Content-Type": "application/json"}), timeout=300))["embeddings"]
def unit(v): v = v[:SIZE]; n = math.sqrt(sum(x * x for x in v)) or 1; return array.array("f", [x / n for x in v])


def pieces(text, size=130):
    out, now = [], ""
    for p in re.split(r"\n\s*\n", text):
        if now and len((now + p).split()) > size: out.append(now); now = ""
        now += p + "\n\n"
    return [x for x in out + [now] if len(x.split()) > 15]


def about(text, f):          # the page's own title and day, never a summary
    t = re.search(r"^#\s+(.+)$", text, re.M); d = re.search(r"\b(\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) 20\d\d)\b", text[:1500])
    return re.sub(r"\s*\((?:R|draft )\d+[^)]*\)|\s+R\d+$|[*_`]", "", t[1]).strip()[:120] if t else f.stem.replace("_", " "), d[1] if d else ""


def link(f):
    p = f.as_posix(); m = re.search(r"/CoCivium/docs/(.+\.md)$", p); return "https://cocivium.github.io/CoAcademy/read/?d=" + m[1] if m else ""


class Echo:
    def __init__(self, wall_folder, ask=embed):
        self.dir, self.ask, self.pages, self.found = Path(wall_folder), ask, {}, {}; self.keep, self.no = self.dir / "echo.json", self.dir / "echo_no.json"; self.lock = threading.Lock()
        try: self.hidden = set(json.loads(self.no.read_text(encoding="utf-8")))
        except (OSError, ValueError): self.hidden = set()

    def folders(self):
        try: return [Path(x.strip()) for x in (self.dir / "pages.txt").read_text(encoding="utf-8-sig").splitlines() if x.strip() and not x.startswith("#")]
        except OSError: return []

    def read(self):
        """Read what's new, and forget what's gone."""
        try: old = json.loads(self.keep.read_text(encoding="utf-8")) if not self.pages else self.pages
        except (OSError, ValueError): old = {}
        new, todo = {}, []
        for d in self.folders():
            for f in sorted(d.rglob("*")):
                if f.suffix not in (".md", ".txt") or LISTS.search(f.as_posix()) or not f.is_file() or f.stat().st_size > 2_000_000: continue
                text = f.read_text(encoding="utf-8", errors="replace"); title, day = about(text, f)
                for x in pieces(text):
                    k = hashlib.sha256(f"{MODEL}{SIZE}{f}{x}".encode()).hexdigest()[:20]
                    if k in old: new[k] = old[k]
                    elif k not in new: new[k] = {"f": str(f), "title": title, "day": day, "v": ""}; todo.append((k, x[:1500]))
        for i in range(0, len(todo), 32):
            for (k, _), v in zip(todo[i:i + 32], self.ask([x for _, x in todo[i:i + 32]])): new[k]["v"] = base64.b64encode(unit(v).tobytes()).decode()
        with self.lock: self.pages = new; self.vec = [(x["f"], array.array("f", base64.b64decode(x["v"]))) for x in new.values()]
        if todo or len(new) != len(old): t = self.keep.with_suffix(".tmp"); t.write_text(json.dumps(new), encoding="utf-8"); os.replace(t, self.keep)
        return len(todo)

    def near(self, note, sure=SURE):
        if not self.pages: return None
        q = unit(self.ask([LEAD + note[-3000:]])[0])
        with self.lock: s, f = max(((sum(map(operator.mul, q, v)), f) for f, v in self.vec if f not in self.hidden), default=(0, ""))
        if s < sure: return None
        x = next(x for x in self.pages.values() if x["f"] == f); return {"page": f, "title": x["title"], "day": x["day"], "link": link(Path(f)), "home": not link(Path(f)), "sure": round(s, 2)}

    def hide(self, page):
        self.hidden.add(page); self.found = {k: v for k, v in self.found.items() if not v or v["page"] != page}; self.no.write_text(json.dumps(sorted(self.hidden)), encoding="utf-8")

    def look(self, strokes, quiet, now=None):
        """One note at a time, when the writer has paused. quiet(text) says whether to leave it alone."""
        for s in reversed(strokes):
            k = s["id"] + hashlib.sha256(s["text"].encode()).hexdigest()[:12]
            if k in self.found or (now or time.time()) - s["t"] < 3: continue
            self.found[k] = None if s.get("care") or len(s["text"].split()) < WORDS or quiet(s["text"]) else self.near(s["text"]); return True
        return False

    def beside(self, strokes):
        out = {}
        for s in strokes:
            x = self.found.get(s["id"] + hashlib.sha256(s["text"].encode()).hexdigest()[:12])
            if x: out[s["id"]] = x
        return out

    def run(self, strokes, quiet, every=1800):
        last = 0
        while True:
            try:
                if not self.folders(): time.sleep(60); continue
                if time.time() - last > every: last = time.time(); self.read()
                if not self.look(strokes(), quiet): time.sleep(1)
            except Exception as e: print("echo:", e, file=sys.stderr); time.sleep(30)
