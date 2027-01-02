import json, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import play as P
SEED = "# The Land\nImagine a land where nobody has anything to be afraid of at all, and where everybody smiles from morning until night.\nQUESTION: Who washes up?\nNEVER: names of real people"
def ask(m, how, what, want):
    if "number" in want["properties"]: return {"number": 1}
    ask.saw.append(what); return {"storylet": f"{m} says: " + " ".join(f"{m[0]}word{i}" for i in range(120))}
def setup_function(_): ask.saw = []
def make(d): (d / "land.md").write_text(SEED, encoding="utf-8"); return d
def test_it_reads_a_seed_and_leaves_it_as_it_was(tmp_path):
    make(tmp_path); assert P.play(tmp_path, 2, ask, rnd=random.Random(1)) == 2 and (tmp_path / "land.md").read_text(encoding="utf-8") == SEED; h = json.loads((tmp_path / "grown/land.json").read_text(encoding="utf-8"))
    assert len(h["rounds"]) == 2 and "Nobody has edited it" in (tmp_path / "grown/land.md").read_text(encoding="utf-8") and all("Who washes up?" in x and "QUESTION:" not in x.split("THE QUESTION")[0] and "says: " not in x for x in ask.saw)
def test_no_vote_for_ones_own_and_the_old_one_wins_a_tie():
    old = {"who": "qwen3:14b", "twist": "t", "text": "the old one"}; a = lambda m, how, what, want: {"number": next(i + 1 for i, x in enumerate(what.split("\n\n")) if ("the old one" in x if m.startswith("qwen") else f"{m} says" in x))} if "number" in want["properties"] else ask(m, how, what, want)
    win, votes, _ = P.turn(P.seed(make(Path(__import__("tempfile").mkdtemp())) / "land.md"), old, a, random.Random(2)); assert sum(votes) == 0 and win["text"] == "the old one"
def test_a_copy_is_not_new(): t = "one two three four five six seven eight nine ten eleven twelve thirteen"; assert P.copied("He said " + t, t) and not P.copied("one two three and then something else", t)
