import json, sys, tempfile, threading, urllib.request, urllib.error
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import wall as W, find, echo
def setup():
    w = W.Wall(tempfile.mkdtemp(), lambda *a: {}); d = Path(tempfile.mkdtemp()); (d / "old.md").write_text("# The boat and the tide (R0)\n\n*3 March 2026.* We decided to sell the boat before winter.", encoding="utf-8"); (d / "secret.env").write_text("boat boat"); (w.dir / "pages.txt").write_text(str(d))
    w.write("aaaa", "I keep thinking of the boat"); w.write("bbbb", "Something heavy"); w.write("cccc", "What should we do with the boat now?"); return w, d, find.Find(echo.Echo(w.dir, lambda x: []))
def test_finds_the_wall_and_the_pages():
    w, d, f = setup(); r = f.look("boat", w.d["strokes"], w.d["marks"]); assert {x["title"] for x in r} == {"I keep thinking of the boat", "What should we do with the boat now?", "The boat and the tide"} and not f.look("boat zebra", w.d["strokes"], []) and not f.look("", w.d["strokes"], []) and not f.look("oat", w.d["strokes"], [])
def test_opens_only_known_pages():
    w, d, f = setup(); assert "winter" in f.page(str(d / "old.md"))["text"] and f.page(str(d / "secret.env")) is None and f.page("/etc/passwd") is None
def test_the_pack_is_small_and_leaves_heavy_things_home():
    w, d, f = setup(); w.d["strokes"][1]["care"] = 1; s = w.d["strokes"]; a = find.pack(s, [], "cccc", False); b = find.pack(s, [], "cccc", True); assert "thinking" not in a and a.startswith("What should we do") and "thinking" in b and "heavy" not in b
def test_an_answer_comes_home_and_stays():
    w, d, f = setup(); w.bring("cccc", "ChatGPT", "Sell it in spring."); m = w.d["marks"][-1]; assert m["from"] == "ChatGPT" and m["who"] == W.BIG and "> ChatGPT: Sell it" in (w.dir / "WALL.md").read_text(encoding="utf-8")
    try: w.bring("nope", "x", "y"); assert False
    except StopIteration: pass
def test_other_websites_cannot_look():
    w, d, f = setup(); s = W.serve(w, 8797); threading.Thread(target=s.serve_forever, daemon=True).start()
    def go(p, **h):
        try: r = urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:8797" + p, None, h)); return r.status, json.loads(r.read())
        except urllib.error.HTTPError as e: return e.code, None
    assert go("/find?q=boat", Host="evil.example")[0] == 403 and go("/find?q=boat", Origin="https://evil.example")[0] == 403 and len(go("/find?q=boat")[1]) == 3 and go("/open?page=%2Fetc%2Fpasswd")[0] == 404 and go("/pack?id=cccc&more=1")[0] == 200; s.shutdown(); s.server_close()
