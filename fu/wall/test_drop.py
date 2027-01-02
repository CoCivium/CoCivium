import io, json, sys, tempfile, threading, time, urllib.error, urllib.request, zipfile
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).parent)); import drop as D, wall as W
def zipped(**f):
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z: [z.writestr(k, v) for k, v in f.items()]
    return b.getvalue()
def test_names_cannot_climb_out(): assert [D.safe(x) for x in ("../../a.txt", "C:\\Windows\\b.txt", "a/./b", "con.txt", "..", "x:y?.md")] == ["a.txt", "C_/Windows/b.txt", "a/b", "_con.txt", "unnamed", "x_y_.md"]
def test_a_drop_is_kept_whole_and_told_plainly(tmp_path):
    d = D.Drop(tmp_path); n = d.begin(); z = zipped(**{"Eaky.doc": "x", "Midway.doc": "y"}); d.put(n, "tales/Eaky.zip", io.BytesIO(z), len(z)); d.put(n, "hello.txt", io.BytesIO(b"Once upon a time there was a mouse"), 34); d.put(n, "hello.txt", io.BytesIO(b"two"), 3)
    t = d.tell(n); assert len(d.files(n)) == 3 and "Inside Eaky.zip: 2 pieces of writing" in t and "there was a mouse\u201d" in t and "Nothing was sent" in t and d.files(n)[2].read_bytes() == z
def test_a_broken_send_leaves_nothing(tmp_path):
    d = D.Drop(tmp_path); n = d.begin()
    with pytest.raises(ValueError): d.put(n, "a.bin", io.BytesIO(b"12"), 9)
    assert d.files(n) == [] and not list(tmp_path.rglob("*.part"))
def test_only_pictures_are_shown_and_only_from_the_drop(tmp_path):
    (tmp_path / "wall.json").write_text("{}"); d = D.Drop(tmp_path); n = d.begin(); d.put(n, "cat.png", io.BytesIO(b"png"), 3); d.put(n, "x.html", io.BytesIO(b"<b>"), 3); assert d.pictures(n) == ["cat.png"] and d.picture(n, "cat.png") == (b"png", "image/png")
    for a in ((n, "x.html"), (n, "../../wall.json"), ("..", "wall.json"), (n, "no.png")):
        with pytest.raises(ValueError): d.picture(*a)
def test_the_whole_way_and_strangers_are_refused():
    w = W.Wall(tempfile.mkdtemp(), lambda *a: {"worried": False, "yes": False, "think": "", "answer": "a joke about it"}); s = W.serve(w, 8797); threading.Thread(target=s.serve_forever, daemon=True).start(); O = {"Origin": "http://127.0.0.1:8797"}
    def go(p, b=None, h=O):
        try: r = urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:8797" + p, b, h)); return r.status, r.read(), r.headers
        except urllib.error.HTTPError as e: return e.code, b"", e.headers
    n = json.loads(go("/drops", b"{}")[1])["drop"]; assert go(f"/drop?d={n}&f=cat.png", b"png", {"Origin": "https://evil.example"})[0] == 403 and go(f"/drop?d={n}&f=cat.png", b"png")[0] == 200 and go("/drop?d=../x&f=a", b"1")[0] == 400
    go("/write", json.dumps({"id": "abcd", "text": "Dropped here: cat.png and friends"}).encode()); assert go("/dropped", json.dumps({"id": "abcd", "drop": n}).encode())[0] == 200
    m = w.d["marks"][0]; r = go(m["pics"][0]); assert r[1] == b"png" and r[2]["Content-Type"] == "image/png" and r[2]["X-Content-Type-Options"] == "nosniff" and not w.turn(time.time() + 2, time.time()) and len(w.d["marks"]) == 1; s.shutdown(); s.server_close()
