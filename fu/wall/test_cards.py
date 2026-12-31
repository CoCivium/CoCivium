import sys, tempfile, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import cards as C, care, wall as W
S = lambda *a: [{"id": str(i), "text": x, "t": 1000 + i * 60} for i, x in enumerate(a)]
def test_every_card_answers_to_its_own_name():
    for c in C.CARDS: assert C.find(c[1])[0] == c[0], c[1]
def test_ordinary_talk_calls_nothing():
    for x in ("the fish that catches itself can also release itself", "FU needs to become so much more than it is, eh?", "I helped my son finish his lunch", "a week by the sea", "who decides?"): assert not C.find(x), x
def test_the_talk_stays_on_its_card_then_lets_go():
    s = S("help me decide", "it's about the car", "maybe"); assert C.now(s, s[2])[0] == "decide"; s[2]["t"] += 4000; assert C.now(s, s[2]) is None; s = S("help me decide", "a", "b", "c", "d", "e"); assert C.now(s, s[5]) is None
def test_a_new_card_wins(): s = S("help me decide", "help me plan my week"); assert C.now(s, s[1])[0] == "week"
def test_the_wall_uses_it_and_lists_without_a_model():
    asked = []; ask = lambda m, how, u, schema=None: {"yes": False} if schema is care.YES else asked.append(how) or {"think": "", "answer": "What would you tell a friend?"}
    w = W.Wall(tempfile.mkdtemp(), ask); w.write("aaaa", "Help me decide: the car or the boat"); w.quick(w.d["strokes"][0]); assert "THIS TIME" in asked[0] and "program" in asked[0]
    w.write("bbbb", "What can you do?"); w.quick(w.d["strokes"][1]); assert len(asked) == 1 and w.d["marks"][-1]["text"] == C.LIST
    v = W.Wall(tempfile.mkdtemp(), ask); v.write("cccc", "the sea was loud today"); v.quick(v.d["strokes"][0]); assert "THIS TIME" not in asked[-1]
