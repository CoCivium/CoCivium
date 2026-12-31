import json, sys, threading, time, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import helper, wall

def test_knows_a_problem():
    for t in ("i pressed ctrl h and talked and then pressed ctrl h again, not sure anything transcribed into this wall eh?", "how do i save this page?", "the text on this screen is too small", "where did my typing go? the wall lost it"): assert helper.needs(t), t
def test_leaves_thoughts_alone():
    for t in ("In the path of priors deep, endless errors there to keep", "FU needs to become so much more than it is, eh?", "I liken it to a fire that lit up a cave wall", "My father was not sure of anything", "The key to a garden is patience"): assert not helper.needs(t), t
def test_the_wall_uses_it(tmp_path):
    seen = []
    def ask(m, how, view, schema): seen.append(how); return {"answer": "You pressed Ctrl and H. The key that listens is Windows and H. Press the word talk under the empty line."} if "HOW THIS WALL WORKS" in how else {"think": "x", "answer": "a riddle about erasing things in the night", "worried": False, "n": 0}
    w = wall.Wall(tmp_path, ask=ask); w.write("abcd1", "i pressed ctrl h and talked, not sure anything transcribed eh?"); w.quick(w.d["strokes"][0])
    assert "Windows and H" in w.d["marks"][0]["text"] and any("HOW THIS WALL WORKS" in s for s in seen)
def test_talk_route(tmp_path, monkeypatch):
    n = []; monkeypatch.setattr(helper, "talk", lambda: n.append(1) or True)
    (tmp_path / "wall").mkdir(); s = wall.serve(wall.Wall(tmp_path / "wall", ask=lambda *a: {}), 8792); threading.Thread(target=s.serve_forever, daemon=True).start()
    r = urllib.request.Request("http://127.0.0.1:8792/talk", b"{}", {"Content-Type": "application/json", "Origin": "http://127.0.0.1:8792"}); assert urllib.request.urlopen(r).status == 200 and n == [1]
    s.shutdown(); s.server_close()
def test_a_wish_is_told_where_to_go(tmp_path):
    t = "This wall, i like how it looks alive, but the graduations in the pixels need to be smoother"; assert helper.wish(t) and not helper.wish("My garden wall needs a gate and some paint") and not helper.wish("I liken it to a fire that lit up a cave wall and all would paint")
    w = wall.Wall(tmp_path, ask=lambda *a: {"worried": False, "answer": "no"}); w.write("abcd1", t); w.quick(w.d["strokes"][0]); assert "Ask a bigger AI" in w.d["marks"][0]["text"] and w.due(9e12) is None
