import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import meaning as M; from home import Home, START
def home(p): (p / "wall").mkdir(); return Home(p)
def add(h, t): h.change({"op": "add", "list": "fu", "text": t})
def test_every_first_choice_has_a_meaning(): assert all(t in M.KNOWN for t, _ in START[0][2]) and all(k in M.KINDS and s in M.STATE for k, _, s, _ in M.KNOWN.values())
def test_a_new_wish_gets_a_guess_then_the_person_decides(tmp_path):
    m = M.Meaning(home(tmp_path).root); ask = lambda *a: {"kind": "be", "meaning": "People  smile when they use it."}; assert m.guess(["Viral and fun"], ask, "q") and m.of("Viral and fun") == {"kind": "be", "means": "People smile when they use it.", "state": "not", "guess": True}; assert not m.guess(["Viral and fun"], ask, "q")
    m.say("Viral and fun"); assert not m.of("Viral and fun")["guess"]; m.say("Viral and fun", "I meant quick"); assert m.of("Viral and fun")["means"] == "I meant quick"
def test_a_broken_answer_changes_nothing(tmp_path): m = M.Meaning(home(tmp_path).root); assert not m.guess(["x"], lambda *a: {"kind": "zzz", "meaning": "a"}, "q") and not m.guess(["x"], lambda *a: 1 / 0, "q") and m.of("x")["means"] == ""
def test_the_voters_see_the_meaning_and_vote_again_when_it_changes(tmp_path):
    h = home(tmp_path); seen = []; ask = lambda m, how, u, s=None: seen.append(u) or {"first": 1, "second": 2, "why": "because"}
    a = h.sign(); assert h.poll(ask) and "It means:" in seen[0] and "Not yet." in seen[0]; h.mean.say("Ten careful waves without a slip", "Something else"); assert h.sign() != a
