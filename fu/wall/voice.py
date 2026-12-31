"""Lets the wall read one of its own marks aloud, in CoCivia's voice. Only marks that are already there: nobody can make it say something else.
Never beside a paragraph that worried us. A machine's voice is the wrong thing to hear then."""
import hashlib, json, os, re, subprocess, threading
from pathlib import Path


def plain(t):
    """What is read aloud: no links, no marks of formatting."""
    t = re.sub(r"https?://\S+", "a link", t); t = re.sub(r"[*_`#>]+", "", t)
    return " ".join(t.split())[:1500]


class Voice:
    def __init__(self, base, start=None):
        self.dir = Path(base) / "wall" / "voice"; self.make = Path(base) / "makers"; self.lock = threading.Lock(); self.p = None; self.start = start or self._start

    def _start(self):
        py = self.make / "venv" / "Scripts" / "python.exe"; code = self.make / "fu_voice.py"
        if not py.exists() or not code.exists(): return None
        return subprocess.Popen([str(py), str(code)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, encoding="utf-8", creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))

    def ready(self): return (self.make / "fu_voice.py").exists()

    def say(self, d, mid):
        """The sound of one mark, or None."""
        m = next((m for m in d["marks"] if m["id"] == mid), None)
        s = m and next((s for s in d["strokes"] if s["id"] == m["stroke"]), None)
        if not s or s.get("care"): return None
        t = plain(m["text"])
        if not t: return None
        self.dir.mkdir(parents=True, exist_ok=True); f = self.dir / (hashlib.sha256(t.encode()).hexdigest()[:20] + ".wav")
        with self.lock:
            if not f.exists():
                if self.p is None or self.p.poll() is not None: self.p = self.start()
                if self.p is None: return None
                try:
                    self.p.stdin.write(json.dumps({"text": t, "to": str(f)}) + "\n"); self.p.stdin.flush()
                    if not json.loads(self.p.stdout.readline() or "{}").get("ok"): return None
                except (OSError, ValueError): self.p = None; return None
            b = f.read_bytes()
            for old in sorted(self.dir.glob("*.wav"), key=os.path.getmtime)[:-60]: old.unlink()
        return b
