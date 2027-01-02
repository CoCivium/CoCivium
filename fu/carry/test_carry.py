import json, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import heavy as H, notes, relay as R
def test_every_note_has_ten_points_and_two_readings(): assert all(len(p) == 10 and all(a != b for a, b in p) for _, p in notes.NOTES.values())
def reader(m, how, what, want, *a):
    if "same" in want["properties"]: x, y = what.split("THE SECOND:"); return {"same": x.split("THE FIRST:")[1].strip() == y.strip()}
    if "note" in want["properties"]: return {"note": what + " x"}
    return {k: "A" for k in want["properties"]}
def test_the_letters_are_shuffled_so_a_lazy_reader_is_half_right(): m = [x for s in range(40) for x in R.read("n", notes.NOTES["boat"][1], reader, "m", random.Random(s))]; assert 150 < m.count("kept") < 250 and m.count("turned") + m.count("kept") == 400
def test_a_chain_is_counted(tmp_path):
    C = R.run(tmp_path, reader, 3, {"boat": notes.NOTES["boat"]}, ["w"], 1); assert len(C) == 2 and len(C[0]["notes"]) == 4 and C[0]["same_a"] == [False] * 3 and C[0]["self_a"] and not C[0]["ends_a"] and "neighbours same 0%" in R.tell(C); assert R.run(tmp_path, None, 3, {"boat": notes.NOTES["boat"]}, ["w"], 1) == C
def test_the_last_word_counts_and_the_old_one_is_seen():
    M, last, old, kept = H.talk(["some ordinary words " * 30], 3000, random.Random(1)); assert len(old) == 4 and len(kept) == 12 and all(last[i] != old[i] for i in old) and len(M) > 40 and all(f"{H.ASK[i][0]}: {last[i]}" in kept for i in range(12))
    say = lambda A: (lambda m, M, s, most=0: (json.dumps({str(i + 1): a for i, a in enumerate(A)}), 10, 1, 1)); assert H.quiz("m", M, last, old, say(last))["marks"] == ["right"] * 12; stale = [old.get(i, "unknown") for i in range(12)]; g = H.quiz("m", M, last, old, say(stale))["marks"]; assert g.count("old") == 4 and g.count("unknown") == 8
def test_the_heaviest_two_try_two_ways_out(tmp_path):
    a = lambda m, M, s=None, most=0: (json.dumps({str(i + 1): "unknown" for i in range(12)}), 10, 1, 1) if s else ("a note", 10, 1, 1); r = H.run(tmp_path, ["ordinary words " * 40], a, 1, [0, 500], ["m"]); assert [x["way"] for x in r] == ["carried on", "its own note", "the kept list"] * 2 and "right   0%" in H.tell(r)
def test_a_broken_answer_is_counted_and_does_not_stop_the_run(): M, last, old, kept = H.talk(["x"], 0, random.Random(1)); assert H.quiz("m", M, last, old, lambda *a: ('{"1": "no end', 10, 1, 1))["marks"] == ["none"] * 12
def test_what_has_gone_is_asked_as_well(tmp_path):
    import missing as M
    (tmp_path / "chains.json").write_text(json.dumps([{"note": n, "writer": "w", "notes": ["a b " + n, "a"], "read_a": [["kept"] * 10, ["kept"] * 4 + ["lost"] * 6]} for n in ("x", "y")])); f = lambda m, how, what, want, *a: {"same": True} if "same" in want["properties"] else {"gone": ["b"] if "THE SECOND:\na" in what and what.endswith("a") else []}
    R = M.run(tmp_path, f, ["j"]); assert [r["lost"] for r in R if r["pair"] == "first and last"] == [6, 6] and "4 or more lost" in M.tell(R) and "named something gone  2" in M.tell(R)
