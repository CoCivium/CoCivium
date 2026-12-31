import json, sys, tempfile, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import care as C, wall as W
from home import Home
YES = ["I don't want to be here any more", "i want to die", "kill myself", "honestly there is no point to any of it any more, I don't want to be here", "they'd be better off without me", "I can\u2019t go on", "thinking about suicide again", "I wish I was dead"]
NO = ["the fish that catches itself can also release itself", "I'm dying to see the sea", "FU needs to be so much more than it is", "not all things have sides, but all sides have things", "that killed the mood", "I want to live by the sea"]
def test_plain_words(): assert all(C.hit(x) for x in YES) and not any(C.hit(x) for x in NO)
def wall(ask): return W.Wall(tempfile.mkdtemp(), ask)
def said(w, i): return [m["text"] for m in w.d["marks"] if m["stroke"] == i]
def test_the_first_answer_needs_no_model():
    def dead(*a, **k): raise OSError
    w = wall(dead); w.write("aaaa", YES[0]); w.quick(w.d["strokes"][0]); assert said(w, "aaaa") == [C.FIRST] and "9-8-8" in C.FIRST and len(C.FIRST) < 270
def test_a_model_can_raise_it_too():
    w = wall(lambda m, how, u, schema=None: {"yes": True} if schema is C.YES else {"answer": "x y z"}); w.write("aaaa", "tonight I have put my affairs in order"); w.quick(w.d["strokes"][0]); assert said(w, "aaaa") == [C.FIRST]
def test_afterwards_no_jokes_cards_contests_or_nags():
    hows = []; w = wall(lambda m, how, u, schema=None: {"yes": False} if schema is C.YES else hows.append(how) or {"answer": "Is somebody with you?", "think": "", "kind": "back", "note": "a b c d e f g h i j"}); h = w.home = Home(w.dir.parent)
    w.write("aaaa", YES[0]); w.quick(w.d["strokes"][0]); w.write("bbbb", "help me decide what to do about it all"); w.quick(w.d["strokes"][1]); assert hows == [C.SOFT] and "9-8-8" in said(w, "bbbb")[0]
    w.seen_at = 0; assert not w.turn(time.time() + 5000, 0) and hows == [C.SOFT]
def test_two_words_are_enough(): w = wall(lambda *a, **k: {"yes": False}); w.write("aaaa", "kill myself"); w.seen_at = time.time(); assert w.turn(time.time() + 5, 0) and said(w, "aaaa") == [C.FIRST]
def test_nag_is_silent(tmp_path):
    (tmp_path / "wall").mkdir(); (tmp_path / "wall/wall.json").write_text(json.dumps({"strokes": [{"id": "a", "text": "x", "care": time.time()}]})); assert Home(tmp_path).nudge() is None
def test_worry_about_somebody_else():
    def dead(*a, **k): raise OSError
    for x in ("my kid said he wants to disappear", "my friend keeps hurting herself", "my wife says she doesn\u2019t want to be here"): assert C.other(x), x
    for x in ("my friend wants to dive", "my dad died in spring", "my son wants to be a pilot"): assert not C.other(x), x
    w = wall(dead); w.write("aaaa", "my kid said he wants to disappear"); w.quick(w.d["strokes"][0]); assert said(w, "aaaa") == [C.THEM] and len(C.THEM) < 290
def test_a_guess_lasts_an_hour_and_plain_words_last_the_night():
    now = time.time(); w = wall(lambda m, how, u, schema=None: {"yes": True} if schema is C.YES else {"answer": "x y z"}); w.write("aaaa", "there is no point staying there"); w.quick(w.d["strokes"][0]); assert C.recent(w.d["strokes"], now + 3000) and not C.recent(w.d["strokes"], now + 4000)
    w = wall(lambda *a, **k: {"yes": False}); w.write("aaaa", YES[0]); w.quick(w.d["strokes"][0]); assert C.recent(w.d["strokes"], now + 11 * 3600)
