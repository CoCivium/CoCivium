"""A pretend reader that does well or badly depending on the instruction it is given."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import fu_evolve as e, fu_refill as R

PLAN = [{"id": f"p{i}", "book": "B", "text": (f"passage{i} " + "common words about living things " * 20)} for i in range(90)]

def play(tmp, skill, writes, turns=200):
    """skill(instruction, item, part) -> is the reader right?  writes(n) -> the new instruction"""
    (tmp / "plan").mkdir(); (tmp / "queue").mkdir(); led, text = [], {}; seen = []
    near = lambda q, plan, book, n=3: [p for p in plan if p["id"] != q.split()[1]][:n]
    for _ in range(turns):
        r = e.step(tmp, led, PLAN, lambda l, row: text[row["id"]], near, "t1")
        if r is None: return e.load(tmp), seen
        half = e.load(tmp)["half"]; J = json.loads((tmp / "queue" / f"evolve_{e.load(tmp)['n']:03d}_{half}.json").read_text())
        X = tmp / "plan/evolve_exam.json"; exam = json.loads(X.read_text()) if X.exists() else {}
        for j in J:
            if j["kind"] == "draft": text[j["id"]] = f"About {j['id'].split('-q-')[1]} what?" if "-q-" in j["id"] else writes(e.load(tmp)["n"]); led.append({"id": j["id"], "status": "pass"}); seen.append(j["source"])
            else:
                part = "locked" if half == "locked" or "-base-l" in j["id"] else "practice"; k = j["id"].split("-base-")[1][1:] if half == "base" else j["id"].split("-")[-1]
                want = next(x["want"] for x in exam[part] if x["id"] == k); led.append({"id": j["id"], "answer": want if skill(j["task"], k, part) else {"yes": "no", "no": "yes"}[want]})
    raise AssertionError("never rested")

GOOD = "GOOD " + e.FIRST; POOR = "POOR " + e.FIRST; easy = lambda k: int(k[:-1]) % 4 != 0

def test_keeps_what_is_better_on_both(tmp_path):
    s, _ = play(tmp_path, lambda t, k, part: easy(k) or t.startswith("GOOD"), lambda n: GOOD); assert s["now"] == GOOD and s["before"] == e.FIRST and s["rounds"][0]["kept"] and s["rest"] == "t1"

def test_not_fooled_by_learning_the_practice(tmp_path):
    s, _ = play(tmp_path, lambda t, k, part: easy(k) or (t.startswith("POOR") and part == "practice"), lambda n: POOR + str(n)); assert s["now"] == e.FIRST and not any(r["kept"] for r in s["rounds"]) and "only learned the practice" in s["rounds"][0]["why"]

def test_rests_when_it_gets_nowhere(tmp_path):
    s, _ = play(tmp_path, lambda t, k, part: easy(k), lambda n: POOR + str(n)); assert s["now"] == e.FIRST and len(s["rounds"]) == e.TIRED

def test_writer_never_sees_the_locked_half(tmp_path):
    s, seen = play(tmp_path, lambda t, k, part: easy(k), lambda n: POOR + str(n)); locked = {x["q"] for x in json.loads((tmp_path / "plan/evolve_exam.json").read_text())["locked"]}
    notes = [x for x in seen if x.startswith("INSTRUCTION")]; assert notes and not any(q in x for q in locked for x in notes)

def test_a_changed_test_does_not_count(tmp_path):
    (tmp_path / "plan").mkdir(); (tmp_path / "queue").mkdir(); (tmp_path / "plan/evolve_exam.json").write_text("{}"); e.save(tmp_path, {**e.load(tmp_path), "n": 3, "half": "practice", "exam": "something else"})
    e.step(tmp_path, [], PLAN, None, R.near, "t1"); s = e.load(tmp_path); assert "had been changed" in s["rounds"][-1]["why"] and s["now"] == e.FIRST and s["half"] == "items"

def test_numbers_are_found():
    plan = [{"id": str(i), "book": "B", "text": f"Hypothesis {i}: things and hypothesis talk"} for i in range(30)]; assert R.near("What are the tricks in Hypothesis 9?", plan, "B")[0]["id"] == "9"
