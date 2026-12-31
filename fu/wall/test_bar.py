import sys, tempfile, threading, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import wall as W


def test_the_bar_is_served_and_brings_nothing_from_outside():
    s = W.serve(W.Wall(tempfile.mkdtemp(), lambda *a: {}), 8797); threading.Thread(target=s.serve_forever, daemon=True).start()
    def get(p): return urllib.request.urlopen("http://127.0.0.1:8797" + p).read().decode()
    try: page, code, home = get("/bar"), get("/bar.js"), get("/")
    finally: s.shutdown()
    assert "/bar.js" in page and "Shrink to a bar" in home
    for t in (page, code): assert "http://" not in t and "https://" not in t
