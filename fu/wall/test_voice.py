import json, sys, threading, urllib.request, urllib.error
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import voice, wall

class Fake:
    """Stands in for the helper: writes a file, says ok, remembers what it was told."""
    def __init__(self): self.told = []; self.stdin = self; self.stdout = self
    def poll(self): return None
    def write(self, x): b = json.loads(x); self.told.append(b["text"]); Path(b["to"]).write_bytes(b"RIFFx")
    def flush(self): pass
    def readline(self): return '{"ok": true}\n'

D = {"strokes": [{"id": "a", "text": "hi"}, {"id": "b", "text": "low", "care": 5}], "marks": [{"id": "m1", "stroke": "a", "text": "See **this** https://x.y/z now", "who": "q"}, {"id": "m2", "stroke": "b", "text": "Please tell somebody", "who": "q"}]}

def test_says_only_what_is_there(tmp_path):
    f = Fake(); v = voice.Voice(tmp_path, lambda: f)
    assert v.say(D, "m1") == b"RIFFx" and f.told == ["See this a link now"]
    assert v.say(D, "m1") and len(f.told) == 1                                  # kept, not made twice
    assert v.say(D, "nothing") is None
def test_silent_beside_a_worry(tmp_path):
    f = Fake(); assert voice.Voice(tmp_path, lambda: f).say(D, "m2") is None and not f.told
def test_no_voice_installed(tmp_path): assert voice.Voice(tmp_path).say(D, "m1") is None and not voice.Voice(tmp_path).ready()
def test_dead_helper(tmp_path):
    class Dead(Fake):
        def write(self, x): raise OSError
    v = voice.Voice(tmp_path, Dead); assert v.say(D, "m1") is None and v.p is None
def test_over_http(tmp_path):
    (tmp_path / "wall").mkdir(); w = wall.Wall(tmp_path / "wall", ask=lambda *a: {}); w.d = D; s = wall.serve(w, 8791); s.voice.start = Fake
    threading.Thread(target=s.serve_forever, daemon=True).start()
    r = urllib.request.urlopen("http://127.0.0.1:8791/voice?m=m1"); assert r.read() == b"RIFFx" and r.headers["Content-Type"] == "audio/wav"
    try: urllib.request.urlopen("http://127.0.0.1:8791/voice?m=m2"); assert False
    except urllib.error.HTTPError as e: assert e.code == 404
    s.shutdown(); s.server_close()
