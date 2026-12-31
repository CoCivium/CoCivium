import sys, time, calendar
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import tide
W = [{"items": [{"q": f"q{i}", "book": "B", "answer": "a", "good": i % 2 == 0, "trap": False} for i in range(20)] + [{"q": "TRAP", "book": "B", "answer": "a", "good": True, "trap": True}]}]
U = lambda *a: calendar.timegm((*a, 0, 0, 0))

def test_known_moons():                              # total eclipses: 12 Aug 2026 17:46 (new), 3 Mar 2026 11:34 (full). They happen at the moon's own minute, near enough
    near = lambda t: min(abs(tide.moon(h) - t) for h in range(500, 800))
    assert near(U(2026, 8, 12, 17, 37)) < 2400 and near(U(2026, 3, 3, 11, 38)) < 2400

def test_a_whole_tide(tmp_path):
    (tmp_path / "wall").mkdir(); T = tide.Tide(tmp_path); a = time.mktime((2027, 1, 5, 12, 0, 0, 0, 0, -1)); s = T.look(W, a); assert not s["in"] and not s["items"] and s["moon"] == "new" and s["day"] in ("7 January", "8 January")
    now = a + 3 * 86400; s = T.look(W, now); assert s["in"] and len(s["items"]) == 5 and all("good" not in i for i in s["items"]) and not any(i["q"] == "TRAP" for i in s["items"])
    for i in s["items"]: T.say({"id": i["id"], "say": "yes"}, now)
    s = tide.Tide(tmp_path).look(W, now); assert s["done"] and sum(i["good"] for i in s["items"]) == 3 and s["kept"] == 1
    T.say({"id": s["items"][0]["id"], "say": "no"}, now); assert T.look(W, now)["items"][0]["say"] == "yes"
    first = {i["id"] for i in s["items"]}; assert not first & {i["id"] for i in T.look(W, now + 15 * 86400)["items"]}
