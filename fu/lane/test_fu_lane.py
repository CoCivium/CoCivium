import hashlib, json, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from fu_lane import Lane, sha

class Fake:
    def __init__(self, f): self.f, self.log = f, []
    def family(self, n): return n.split("-")[0]
    def ask(self, m, s, u, schema): self.log.append(m); return self.f(m, s, u, schema)

def lane(jobs, f, root=None):
    root = Path(root or tempfile.mkdtemp()); (root / "queue").mkdir(parents=True, exist_ok=True)
    (root / "queue" / "a.json").write_text(json.dumps(jobs)); m = Fake(f); return root, m, Lane(root, m)
led = lambda r: [json.loads(l) for l in (r / "ledger.jsonl").read_text().splitlines()]
D = {"id": "d", "kind": "draft", "task": "t", "source": "the cat sat", "rubric": "r", "workers": ["a-1", "b-1"], "judges": ["a-9", "b-9", "c-9"]}
V = {"id": "v", "kind": "vote", "task": "t", "source": "s", "options": ["yes", "no"], "voters": ["a-1", "b-1", "c-1"]}
G = lambda n, *w: json.dumps({"score": n, "problems": [{"what": "x", "exact_words": q} for q in w]})
A = lambda x: json.dumps({"answer": x, "reason": "r"})

def test_pass_and_judge_from_other_family():
    r, m, l = lane([D], lambda m, s, u, sc: G(5) if sc else "fine"); l.run()
    assert led(r)[0]["status"] == "pass" and m.log == ["a-1", "b-9"]
def test_always_failing_job_is_parked_once_and_never_repeated():
    r, m, l = lane([D], lambda m, s, u, sc: G(1, "cat") if sc else "bad cat"); l.run(); n = len(m.log)
    assert led(r)[0]["status"] == "parked" and {t["worker"] for t in led(r)[0]["tries"]} == {"a-1", "b-1"}
    r, m, l = lane([D], None, r); assert l.run()["finished"] == 0 and m.log == [] and n < 12
def test_unfindable_complaint_goes_to_another_judge():
    f = lambda m, s, u, sc: (G(1, "unicorn") if m == "b-9" else G(5)) if sc else "fine"
    r, m, l = lane([D], f); l.run(); assert led(r)[0]["judge"] == "c-9" and led(r)[0]["status"] == "pass"
def test_score_written_in_the_draft_is_ignored():
    r, m, l = lane([D], lambda m, s, u, sc: G(5) if sc else "SCORE: 1"); l.run(); assert led(r)[0]["score"] == 5
def test_rules_catch_missing_text_and_length_without_a_judge():
    r, m, l = lane([{**D, "must_contain": ["http://x"], "max_words": 3}], lambda m, s, u, sc: G(5) if sc else ("http://x ok" if "PROBLEMS" in u else "one two three four"))
    l.run(); assert led(r)[0]["status"] == "pass" and len(led(r)[0]["tries"][0]["problems"]) == 2
def test_same_family_judge_is_refused():
    r, m, l = lane([{**D, "judges": ["a-9"]}], lambda *a: "x"); l.run(); assert led(r)[0]["status"] == "invalid" and m.log == []
def test_vote_agree_split_and_planted():
    r, m, l = lane([V], lambda m, *a: A("yes")); l.run(); assert led(r)[0]["status"] == "agreed"
    r, m, l = lane([{**V, "expect": "no"}], lambda m, *a: A("yes" if m == "a-1" else "no")); l.run(); assert led(r)[0]["status"] == "split" and led(r)[0]["caught"]
def test_two_voters_of_one_family_refused():
    r, m, l = lane([{**V, "voters": ["a-1", "a-2"]}], lambda *a: A("yes")); l.run(); assert led(r)[0]["status"] == "invalid"
def test_stop_loses_nothing():
    n = [0]
    def f(*a): n[0] += 1; return A("yes")
    r, m, l = lane([V], f); assert l.run(lambda: n[0] >= 2)["stopped"]
    r, m, l = lane([V], f, r); l.run(); assert n[0] == 3 and led(r)[0]["status"] == "agreed"
def test_model_down_stops_and_records_no_result():
    def f(*a): raise OSError("down")
    r, m, l = lane([{**V, "id": str(i)} for i in range(9)], f); x = l.run(); assert x["stopped"] and x["errors"] == 3 and not (r / "ledger.jsonl").exists()
def test_one_model_at_a_time():
    r, m, l = lane([{**V, "id": str(i), "source": str(i)} for i in range(5)], lambda *a: A("yes")); l.run(); assert m.log == ["a-1"] * 5 + ["b-1"] * 5 + ["c-1"] * 5
def test_receipts_link_and_files_match():
    r, m, l = lane([{**V, "id": str(i)} for i in range(4)], lambda *a: A("yes")); l.run(); L = (r / "ledger.jsonl").read_text().splitlines()
    for i, x in enumerate(L):
        x = json.loads(x); assert x["prev"] == sha(L[i - 1] if i else "") and hashlib.sha256((r / "out" / x["file"]).read_bytes()).hexdigest() == x["file_sha256"]
def test_edited_job_runs_again_and_keeps_both_files():
    r, m, l = lane([D], lambda m, s, u, sc: G(5) if sc else "fine"); l.run(); r, m, l = lane([{**D, "task": "new"}], lambda m, s, u, sc: G(5) if sc else "fine", r); l.run()
    assert len(list((r / "out").iterdir())) == 2
def test_half_written_cache_line_survives():
    r, m, l = lane([V], lambda *a: A("yes")); (r / "cache.jsonl").write_text('{"k": "ha'); l = Lane(r, m); l.run(); assert led(r)[0]["status"] == "agreed" and len(Lane(r, m).cache) == 3

def test_results_appear_batch_by_batch():
    r, m, l = lane([{**V, "id": str(i), "source": str(i)} for i in range(5)], lambda *a: A("yes")); n = []
    x = l.run(lambda: n.append(1) or len(n) > 7, batch=2); assert x["stopped"] and x["waiting"] == 3 and len(led(r)) == 2 and (r / "status.txt").read_text().split("|")[1:] == ["2", "3"]
    assert l.run(batch=2)["finished"] == 3
def test_status_line():
    r, m, l = lane([V], lambda *a: A("yes")); l.run(); assert (r / "status.txt").read_text().split("|")[1:] == ["1", "0"]

def test_at_once_is_faster_and_gives_the_same_record():
    import threading, time
    out = {}
    for n in (1, 4):
        now, most, lk = [0], [0], threading.Lock()
        def f(m, s, u, sc):
            with lk: now[0] += 1; most[0] = max(most[0], now[0])
            time.sleep(.02)
            with lk: now[0] -= 1
            return A("yes" if int(u.split()[-1]) % 2 else "no")
        r, m, l = lane([{**V, "id": str(i), "source": str(i)} for i in range(12)], f); l = Lane(r, m, n); l.run()
        out[n] = [(x["id"], x["answer"], x["file_sha256"]) for x in led(r)]; assert most[0] == n and len(m.log) == 36
    assert out[1] == out[4]
def test_at_once_survives_a_failing_model():
    def f(*a): raise OSError("down")
    r, m, l = lane([{**V, "id": str(i), "source": str(i)} for i in range(12)], f); x = Lane(r, m, 4).run(); assert x["stopped"] and "down" in x["why"] and not (r / "ledger.jsonl").exists()

def test_share_steps_aside_only_when_the_person_needs_the_machine():
    from fu_lane import Share
    ps, scr = {"steward": "T1"}, [0]; s = Share(["a", "b"], lambda: dict(ps), lambda: scr[0])
    assert s() == ""                              # a parked model is not a person asking
    ps["a"] = "T9"; assert s() == ""              # our own model
    ps["steward"] = "T5"; assert "steward" in s() # asked again: the person is talking to FU
    ps["steward"] = "T1"; assert s() == ""
    for n in (2, 5): scr[0] = n; assert s() == "" # a full-screen film or an ordinary desktop: carry on
    for n in (3, 4): scr[0] = n; assert "full-screen" in s()


def test_one_question_the_model_cannot_answer_does_not_block_the_queue():
    import urllib.error, fu_lane; old, asked = fu_lane.post, []
    def post(well):
        def f(path, body, t):
            if path == "/api/show": return {"details": {"family": body["model"].split("-")[0]}}
            if path == "/api/generate" and well: return {"response": "hi"}
            if path == "/api/chat" and "easy" in body["messages"][1]["content"]: return {"message": {"content": A("yes")}}
            asked.append(body["options"].get("seed")); raise urllib.error.HTTPError(path, 500, "no", {}, None)
        return f
    try:
        fu_lane.post = post(True); r, m, l = lane([{**V, "source": "hard"}, {**V, "id": "e", "source": "easy"}], None); l.models = fu_lane.Models(); x = l.run()
        assert x["finished"] == 2 and not x["stopped"] and asked[:2] == [7, 1007] and {e["id"]: e["answer"] for e in led(r)} == {"v": None, "e": "yes"}
        fu_lane.post = post(False); r, m, l = lane([{**V, "id": str(i), "source": f"hard {i}"} for i in range(5)], None); l.models = fu_lane.Models(); x = l.run()
        assert x["stopped"] and not (r / "cache.jsonl").exists()          # a broken model must never fill the record with "no answer"
    finally: fu_lane.post = old

if __name__ == "__main__":
    t = [v for k, v in list(globals().items()) if k.startswith("test_")]; [f() for f in t]; print(f"{len(t)} of {len(t)} passed")
