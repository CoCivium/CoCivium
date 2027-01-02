import sys, tempfile; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); import noise as N, wall as W, care
JUNK = ["sadkljgfn asdlkjfnhasdf;kjasdhfgk; jasdgb", "as;fkj lhasdrohaserio;wf ashasdfgo/; ihasdf go asdfhb"]
def test_junk_is_junk_and_strange_words_are_not():
    assert N.noise(JUNK[0]) and N.noise(JUNK[1])
    for t in ["typiing to test, and if i enter random junk something wise is now expected to result", "CoAura CoEnerget CoSong CoTheoryAll CoScendence", "rhythms and strengths", "Szczecin, Krak\u00f3w, chrz\u0105szcz brzmi w trzcinie", "Llanfairpwllgwyngyll is in Wales", "https://a.b/xkcdqrst;zz", "no", "grrr hmmmm", "Ich schreibe Deutschsprachige Geschichten"]: assert not N.noise(t), t
def test_the_same_letters_land_in_the_same_place_and_nothing_is_invented():
    e = ["relaxed humans tend to think more clearly too", "FU needs to become so much more than it is", "short"]; a = N.dice(JUNK[0], e); assert a == N.dice(JUNK[0], e[::-1]) and "relaxed humans" in a and "FU needs" in a and "short" not in a and "won't pretend" in N.dice(JUNK[0], [])
def test_what_the_wall_is_said_to_feel():
    for t in ["The wall still listens. It will wait, and so will I.", "The wall doesn\u2019t care what you type.", "A wall that doesn\u2019t understand can still reflect.", "The wall\u2019s pulse is slower when it notices you\u2019re watching.", "A wall that breathes might slow your thoughts."]: assert N.boasts(t), t
    for t in ["Soup listens better than people do.", "Put the shelf on the other wall.", "You could write it on the wall and wait a day.", "What did it sound like in the mornings?"]: assert not N.boasts(t), t
def wall(ask): w = W.Wall(tempfile.mkdtemp(), ask); w.write("aaaa", "relaxed humans tend to think more clearly too eh"); w.write("bbbb", "FU needs to become so much more than it is, eh?"); return w
def last(w): s = w.d["strokes"][-1]; w.quick(s); return [m["text"] for m in w.marks(s)]
def test_junk_needs_no_ai_and_never_digs_up_something_heavy():
    w = wall(lambda m, s, u, f: {"yes": False} if "yes" in f["properties"] else 1 / 0); w.write("cccc", "I miss my mum and the way she used to sing"); w.write("dddd", JUNK[0]); a = last(w); assert len(a) == 1 and "dice" in a[0] and "mum" not in a[0]
def test_a_boast_is_asked_again_and_then_dropped():
    said = []
    def ask(m, s, u, f):
        if "yes" in f["properties"]: return {"yes": False}
        said.append(s); return {"think": "", "answer": "The wall still listens to you." if len(said) < 2 else "Did the soup turn out as you hoped?"}
    w = wall(ask); w.write("cccc", "I made soup this evening for everybody"); assert last(w) == ["Did the soup turn out as you hoped?"] and len(said) == 2
    w = wall(lambda m, s, u, f: {"yes": False} if "yes" in f["properties"] else {"think": "", "answer": "The wall still listens to you."}); w.write("cccc", "I made soup this evening for everybody"); assert "listens" not in last(w)[0]
def test_does_the_wall_listen():
    w = wall(lambda m, s, u, f: {"yes": False} if "yes" in f["properties"] else 1 / 0); w.write("cccc", "does this wall listen to me or not?"); assert last(w) == [N.PLAINLY] and not N.ASKED.search("Can the wall take a shelf?") and not N.ASKED.search("do you know what I mean?")
