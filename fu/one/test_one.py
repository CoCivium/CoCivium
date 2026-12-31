import io, json, sys, threading, time, urllib.request, urllib.error, zipfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import fu_one as o, care, helper, wall


def up(tmp, names=None, port=8931):
    o.have = lambda: names
    w = o.Wall(tmp / "wall", ask=lambda *a: {"answer": "One two three four five.", "think": "", "yes": False}); f = o.Front(w); s = wall.serve(w, port, f); threading.Thread(target=s.serve_forever, daemon=True).start(); return w, f, s, f"http://127.0.0.1:{port}"


def call(u, b=None, h=None):
    try: r = urllib.request.urlopen(urllib.request.Request(u, None if b is None else json.dumps(b).encode(), {"Content-Type": "application/json", **({} if b is None else {"Origin": u.rsplit("/", 1)[0]}), **(h or {})})); return r.status, r.read()
    except urllib.error.HTTPError as e: return e.code, b""


def test_no_way_out(tmp_path):
    w, f, s, u = up(tmp_path)
    assert call(u + "/write", {"id": "abcd", "text": "Claude, please CoLead this for me"})[0] == 200
    assert call(u + "/carry", {"id": "abcd", "go": True})[0] == 404; assert not w.d["strokes"][0].get("go")
    for p in ("/pause", "/petal", "/list", "/nag", "/tide", "/means", "/more"): assert call(u + p, {"on": True})[0] == 404
    assert call(u + "/write", {"id": "abcd", "text": "x"}, {"Origin": "http://evil.example"})[0] == 403; s.shutdown(); s.server_close()


def test_the_fixed_words_need_no_ai(tmp_path):
    w, f, s, u = up(tmp_path); w.ask = lambda *a: 1 / 0; call(u + "/here", {}); call(u + "/write", {"id": "abcd", "text": "I don't want to be here any more"}); w.d["strokes"][0]["t"] -= 5
    assert w.turn(time.time(), 0); m = w.d["marks"][0]["text"]; assert m == care.FIRST and "116 123" in m and "findahelpline" in m; assert len(m.split()) <= 90; s.shutdown(); s.server_close()
    assert len(care.THEM.split()) <= 90 and "116 123" in care.UNDER


def test_a_notebook_without_an_ai(tmp_path):
    w, f, s, u = up(tmp_path); w.ask = lambda *a: 1 / 0; call(u + "/here", {}); call(u + "/write", {"id": "abcd", "text": "The kettle is slow today"}); w.d["strokes"][0]["t"] -= 5; assert w.turn(time.time(), 0) is False
    z = zipfile.ZipFile(io.BytesIO(call(u + "/everything.zip")[1])); assert "kettle" in z.read("WALL.md").decode() and len(z.namelist()) == 4
    assert call(u + "/get", {"model": "something:else"})[0] == 404; call(u + "/stop", {}); assert f.stop.wait(3); s.shutdown(); s.server_close()


def test_it_takes_what_is_here(tmp_path):
    assert o.choose(["llama3:8b"]) == "llama3:8b" and o.choose(["gemma3:4b", "qwen3:8b"]) == "qwen3:8b" and o.choose(None) == ""
    w, f, s, u = up(tmp_path, ["gemma3:4b"]); call(u + "/here", {}); call(u + "/write", {"id": "abcd", "text": "The kettle is slow today"}); w.d["strokes"][0]["t"] -= 5; assert w.turn(time.time(), 0); assert w.d["marks"][0]["who"] == "gemma3:4b"; s.shutdown(); s.server_close()


def test_nothing_of_ours_shows():
    t = (Path(o.__file__).parent / "one.html").read_text(encoding="utf-8") + helper.SAY + helper.WISHED + care.FIRST
    for x in ("rick", "ChatGPT", "CoPIA", "bigger AI", "X2"): assert x not in t, x
