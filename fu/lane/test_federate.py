"""python -I test_federate.py   Uses stand-in models, so it needs no GPU."""
import importlib.util, json, tempfile
from pathlib import Path
_s = importlib.util.spec_from_file_location("federate", Path(__file__).with_name("federate.py")); F = importlib.util.module_from_spec(_s); _s.loader.exec_module(F); L = F.L

class Fake:
    def __init__(self, ans): self.ans = ans
    def family(self, n): return n
    def ask(self, *a): return json.dumps({"reason": "r", "answer": self.ans})

def setup(n=40, both=0.25, nodes=("a", "b", "c")):
    t = Path(tempfile.mkdtemp()); home = t / "home"; (home / "queue").mkdir(parents=True)
    (home / "queue" / "j.json").write_text(json.dumps([{"id": f"j{i}", "kind": "vote", "task": "t", "source": str(i), "options": ["yes", "no"], "voters": ["x", "y"]} for i in range(n)]))
    return t, home, F.split(home, t / "s", list(nodes), both), [t / "s" / x for x in nodes]
def run(s, ans="yes"): L.Lane(s, Fake(ans)).run()

def test_everything_comes_home_once():
    t, home, rep, sh = setup(); [run(s) for s in sh]; m = F.merge(home, sh)
    assert m["added"] == 40 and m["same_job_twice"] == rep["done_twice"] > 0 and m["agreed"] == rep["done_twice"] and not m["refused"], m
    assert F.check(home)[1] is None and L.Lane(home, Fake("yes")).run()["finished"] == 0
def test_merging_again_changes_nothing():
    t, home, rep, sh = setup(); [run(s) for s in sh]; F.merge(home, sh); b = (home / "ledger.jsonl").read_bytes(); m = F.merge(home, sh)
    assert m["added"] == 0 and (home / "ledger.jsonl").read_bytes() == b
def test_a_node_that_answers_wrongly_shows_up():
    t, home, rep, sh = setup(); run(sh[0]); run(sh[1], "no"); run(sh[2]); assert F.merge(home, sh)["differed"]
def test_changed_file_is_refused_whole():
    t, home, rep, sh = setup(); [run(s) for s in sh]; next((sh[1] / "out").iterdir()).write_text("better answer")
    m = F.merge(home, sh); assert list(m["refused"]) == ["b"] and not any(r.get("node") == "b" for r in L.Lane(home, None)._read(home / "ledger.jsonl"))
def test_changed_receipt_is_refused():
    t, home, rep, sh = setup(); [run(s) for s in sh]; f = sh[0] / "ledger.jsonl"; f.write_text(f.read_text().replace("agreed", "passed", 1)); assert "a" in F.merge(home, sh)["refused"]
def test_receipt_cannot_reach_outside_its_folder():
    t, home, rep, sh = setup(); run(sh[0]); f = sh[0] / "ledger.jsonl"; r = json.loads(f.read_text().splitlines()[0]); r["file"] = "../../secret.txt"; f.write_text(json.dumps(r) + "\n"); assert "outside" in F.merge(home, sh[:1])["refused"]["a"]
def test_unknown_jobs_are_left_out():
    t, home, rep, sh = setup(); (sh[0] / "queue" / "x.json").write_text(json.dumps({"id": "extra", "kind": "vote", "task": "t", "source": "z", "options": ["yes", "no"], "voters": ["x", "y"]})); run(sh[0]); assert F.merge(home, sh[:1])["not_our_job"] == 1
def test_half_finished_node_is_fine():
    t, home, rep, sh = setup(); run(sh[0]); m = F.merge(home, sh); assert m["added"] and not m["refused"]
def test_bad_names_refused():
    t, home, rep, sh = setup()
    for bad in (["a", "a"], ["../x"]):
        try: F.split(home, t / "z", bad); assert False
        except ValueError: pass

if __name__ == "__main__":
    ts = [(k, v) for k, v in sorted(globals().items()) if k.startswith("test_")]
    for k, v in ts: v(); print("ok", k)
    print(len(ts), "passed")
