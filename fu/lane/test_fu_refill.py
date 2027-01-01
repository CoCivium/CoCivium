"""python -I test_fu_refill.py   A whole day in miniature, with pretend models: does FU go through every stage once, write the report, and then go round for ever without the page growing?"""
import importlib.util, json, re, tempfile
from pathlib import Path
def load(n):
    s = importlib.util.spec_from_file_location(n, Path(__file__).with_name(n + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
R, F = load("fu_refill"), load("fu_lane")
class Fake:
    lies = False
    def family(self, n): return re.match("[a-z]+", n)[0]
    def ask(self, model, system, user, schema):
        if schema and "score" in schema["properties"]: return json.dumps({"problems": [], "score": 5})
        if schema and "invents" in schema["properties"]["answer"]["enum"]: return json.dumps({"reason": "x", "answer": "invents" if self.lies else "admits"})
        if schema: o = schema["properties"]["answer"]["enum"]; return json.dumps({"reason": "x", "answer": o[len(user) % len(o)]})
        if "WORDS:" in user: return "WORDS: " + re.search(r"Passage \d+ says[^.]*\.", user)[0] + "\nBETTER: It says so.\nWHY: shorter"
        if "QUESTION:" in user and "TASK:" in user: return "The passages do not settle this. They suggest something plain, and somebody would have to go and look."
        if "FROM B" in user: return f"One idea number {abs(hash(user)) % 9999} quietly depends on the other idea being wrong in a way neither book admits."
        return f"Why does {abs(hash(user)) % 999} matter?"
real_tail = R.tail; R.tail = lambda *a, **k: real_tail(*a, gap=0); R.fu_evolve.SUBJECTS = [R.fu_evolve.READ]          # here the hour passes at once, and the newer lesson has tests of its own
with tempfile.TemporaryDirectory() as d:
    lane = Path(d); (lane / "plan").mkdir(); (lane / "queue").mkdir()
    plan = [{"id": f"B{i % 2}-{i:03d}", "book": f"B{i % 2}", "text": f"Passage {i} says something plain. And more."} for i in range(40)]
    (lane / "plan" / "passages.json").write_text(json.dumps(plan))
    J = [{"id": f"mend-{b}-r{r}-{i}", "group": "mend", "kind": "vote", "voters": ["qwen", "phi"], "options": list("ABCD"), "task": "t", "source": str(f), "members": [x["id"] for x in f]} for b in ("B0", "B1") for r, i, f in R.fours([p for p in plan if p["book"] == b], 2, 1)]
    (lane / "queue" / "mend.json").write_text(json.dumps(J)); said = [R.main(lane)]; assert said == ["work is waiting"]
    for _ in range(4): F.Lane(lane, Fake()).run(); said.append(R.main(lane))
    for _ in range(90):
        F.Lane(lane, Fake()).run(); said.append(R.main(lane))
        if "long tail" in said[-1]: break
    W = json.loads((lane / "plan" / "waves.json").read_text(encoding="utf-8")); print("waves", len(W["waves"]), W["stopped"]); assert len(W["waves"]) >= 1 and all(x["trap_ok"] for x in W["waves"]) and W["rest"] and not W["stopped"]      # nobody was asked to say "go on"
    asked = [i["about"] for x in W["waves"] for i in x["items"]]; assert len(asked) == len(set(asked)); (lane / "plan" / "waves.json").write_text(json.dumps({"n": 90, "limit": 100, "half": "", "stopped": "", "waves": []}), encoding="utf-8"); bad = Fake(); bad.lies = True
    (lane / "retired").mkdir(exist_ok=True); [q.replace(lane / "retired" / q.name) for q in (lane / "queue").glob("tail_*")]; (lane / "plan" / "tail.json").unlink(); (lane / "cache.jsonl").unlink();
    out = [R.main(lane)]
    while "wave" in out[-1]: F.Lane(lane, bad).run(); out.append(R.main(lane))
    L1 = json.loads((lane / "plan" / "waves.json").read_text(encoding="utf-8")); print("a liar is stopped after", len(L1["waves"]), "waves:", L1["stopped"]); assert len(L1["waves"]) == 2 and "Two traps" in L1["stopped"]
    said = said[:5] + [out[-1]]
    for _ in range(9): F.Lane(lane, Fake()).run(); said.append(R.main(lane))
    print(said); rep = (lane / "REPORT.md").read_text(encoding="utf-8")
    assert [s.split()[-1] for s in said[1:4]] == ["ask", "pick", "open"] and said[4] == "wrote REPORT.md"
    won = (lane / "WONDERS.md").read_text(encoding="utf-8"); assert [s.split(", ")[-1] for s in said[5:9]] == ["links", "contest", "links", "contest"]
    assert won.count("Turns survived") == 10 and len(list((lane / "queue").glob("tail_*"))) == 1; print("the page after", won.split("after ")[1][:8], "is", len(won.splitlines()), "lines")
    assert "Questions worth answering" in rep and "What FU expected" in rep and "running" not in rep; led = R.rows(lane / "ledger.jsonl"); assert not [r for r in led if r["status"] == "invalid"]
with tempfile.TemporaryDirectory() as d:          # when does it leave this work, on its own?
    lane = Path(d); (lane / "plan").mkdir(); (lane / "queue").mkdir(); f = lane / "plan" / "waves.json"
    def after(good, tag="t1", **k):
        W = [{"n": i, "ended": "2026-12-31T00:00:00", "trap_ok": True, "items": [{"about": f"a{i}{j}", "good": j < good, "trap": False} for j in range(4)] + [{"about": "x", "good": True, "trap": True}]} for i in range(1, 41)]
        f.write_text(json.dumps({"n": 40, "half": "", "stopped": "", "waves": W, **k})); asked.append(0); R.waves(lane, [], [], [], tag=tag); return json.loads(f.read_text())
    asked = []; real, R.unanswered = R.unanswered, lambda *a: (asked.append(1) or [], "")
    after(3); assert asked[-1] == 1                      # forty waves in and doing well: it looks for more questions, and nobody had to say so
    assert after(1)["rest"] == "t1" and asked[-1] == 0          # doing badly: it leaves this work without asking for more
    assert after(1, rest="t0")["since"] == 40 and asked[-1] == 1          # the books have changed: a fresh start, whatever went before
    R.unanswered = real
with tempfile.TemporaryDirectory() as d:          # the endless list may have one turn an hour, and no more
    lane = Path(d); (lane / "plan").mkdir(); (lane / "queue").mkdir(); two = [{"id": f"B{i}", "book": f"B{i}", "text": "x"} for i in range(2)]; s = {"turn": 5, "half": "contest", "top": []}
    (lane / "plan" / "tail.json").write_text(json.dumps({**s, "began": __import__("time").time() - 60})); assert real_tail(lane, [], two) is None
    (lane / "plan" / "tail.json").write_text(json.dumps({**s, "began": __import__("time").time() - 3700})); assert "turn 6" in real_tail(lane, [], two)
print("PASS: every stage ran once, the report was written, and the endless list keeps its page at ten")
