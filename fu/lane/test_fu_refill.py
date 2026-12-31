"""python -I test_fu_refill.py   A whole day in miniature, with pretend models: does FU go through every stage once, write the report, and then go round for ever without the page growing?"""
import importlib.util, json, re, tempfile
from pathlib import Path
def load(n):
    s = importlib.util.spec_from_file_location(n, Path(__file__).with_name(n + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
R, F = load("fu_refill"), load("fu_lane")
class Fake:
    def family(self, n): return re.match("[a-z]+", n)[0]
    def ask(self, model, system, user, schema):
        if schema and "score" in schema["properties"]: return json.dumps({"problems": [], "score": 5})
        if schema: o = schema["properties"]["answer"]["enum"]; return json.dumps({"reason": "x", "answer": o[len(user) % len(o)]})
        if "WORDS:" in user: return "WORDS: " + re.search(r"Passage \d+ says[^.]*\.", user)[0] + "\nBETTER: It says so.\nWHY: shorter"
        if "FROM B" in user: return f"One idea number {abs(hash(user)) % 9999} quietly depends on the other idea being wrong in a way neither book admits."
        return f"Why does {abs(hash(user)) % 999} matter?"
with tempfile.TemporaryDirectory() as d:
    lane = Path(d); (lane / "plan").mkdir(); (lane / "queue").mkdir()
    plan = [{"id": f"B{i % 2}-{i:03d}", "book": f"B{i % 2}", "text": f"Passage {i} says something plain. And more."} for i in range(40)]
    (lane / "plan" / "passages.json").write_text(json.dumps(plan))
    J = [{"id": f"mend-{b}-r{r}-{i}", "group": "mend", "kind": "vote", "voters": ["qwen", "phi"], "options": list("ABCD"), "task": "t", "source": str(f), "members": [x["id"] for x in f]} for b in ("B0", "B1") for r, i, f in R.fours([p for p in plan if p["book"] == b], 2, 1)]
    (lane / "queue" / "mend.json").write_text(json.dumps(J)); said = [R.main(lane)]; assert said == ["work is waiting"]
    for _ in range(15): F.Lane(lane, Fake()).run(); said.append(R.main(lane))
    print(said); rep = (lane / "REPORT.md").read_text(encoding="utf-8")
    assert [s.split()[-1] for s in said[1:6]] == ["ask", "pick", "fix", "open", "mend2"] and said[6] == "wrote REPORT.md"
    won = (lane / "WONDERS.md").read_text(encoding="utf-8"); assert [s.split(", ")[-1] for s in said[7:11]] == ["links", "contest", "links", "contest"]
    assert won.count("Turns survived") == 10 and len(list((lane / "queue").glob("tail_*"))) == 1; print("the page after", won.split("after ")[1][:8], "is", len(won.splitlines()), "lines")
    assert "Questions worth answering" in rep and "Suggested mends" in rep and "WORDS: Passage" in rep and "What FU expected" in rep and "running" not in rep; led = R.rows(lane / "ledger.jsonl"); assert not [r for r in led if r["status"] == "invalid"]
print("PASS: every stage ran once, the report was written, and the endless list keeps its page at ten")
