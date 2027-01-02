import json, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import fu_stim as s
s.FROM = 0

def world(t, asks=(), good=0, ok=True):
    P = t / "P"; [(P / d).mkdir(parents=True, exist_ok=True) for d in ("lane/plan", "wall", "fu_sched")]
    (P / "wall/lists.json").write_text(json.dumps([{"id": "a", "name": s.ASK + " (these lines leave this PC)", "items": [{"id": x, "text": x, "done": False} for x in asks]}, {"id": "b", "name": "Around the house", "items": [{"id": "z", "text": "PRIVATE", "done": False}]}]))
    (P / "wall/wall.json").write_text(json.dumps({"strokes": [{"id": "s1", "text": "WALLWORDS", "go": True}, {"id": "s2", "text": "SECRET"}]} if asks else {}))
    (P / "lane/plan/waves.json").write_text(json.dumps({"waves": [{"items": [{"q": f"q{i}", "answer": "a", "book": "B", "good": True, "trap": False} for i in range(good)] + [{"q": "TRAP", "answer": "x", "book": "B", "good": True, "trap": True}]}]}))
    (P / "fu_sched/health_v2.json").write_text(json.dumps({"observed_epoch": time.time(), "checks": [{"name": "Queue", "ok": ok, "detail": "stuck"}]})); return P

def shared(t):
    g = lambda *a: subprocess.run(["git", *a], check=True, capture_output=True)
    g("init", "-q", "--bare", "-b", "main", str(t / "hub")); g("clone", "-q", str(t / "hub"), str(t / "C")); g("clone", "-q", str(t / "hub"), str(t / "D"))
    (t / "C/x").write_text("x"); id_ = ("-c", "user.name=t", "-c", "user.email=t@t"); g("-C", str(t / "C"), "checkout", "-qB", "main"); g("-C", str(t / "C"), "add", "."); g("-C", str(t / "C"), *id_, "commit", "-qm", "x"); g("-C", str(t / "C"), "push", "-qu", "origin", "main"); return t / "C"

def answer(t, n):
    D = t / "D"; g = lambda *a: subprocess.run(["git", "-C", str(D), *a], check=True, capture_output=True); g("fetch", "-q"); g("checkout", "-qB", "main", "origin/main"); (D / "stim/answers").mkdir(parents=True, exist_ok=True); (D / f"stim/answers/{n}.md").write_text("done"); g("add", "."); g("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "a"); g("push", "-q", "origin", "main")

def test_no_reason_no_note(tmp_path):
    assert "nothing worth" in s.main(world(tmp_path, good=3), shared(tmp_path))

def test_whole_circle_and_privacy(tmp_path):
    P, C, now = world(tmp_path, ["why?"], 13, False), shared(tmp_path), time.time()
    assert "would write" in s.main(P, C, True) and not (C / "stim").exists()
    r = s.main(P, C, now=now); n = r.split("left note ")[1].split(",")[0]; t = (C / f"stim/notes/{n}.md").read_text()
    assert "why?" in t and "WALLWORDS" in t and "SECRET" not in t and "Queue: stuck" in t and "q12" in t and "PRIVATE" not in t and "TRAP" not in t
    assert "waiting" in s.main(P, C, now=now); answer(tmp_path, n); assert "came back" in s.main(P, C, now=now) and (P / f"stim/answers/{n}.md").exists()
    assert "left note" not in s.main(P, C, now=now)                                      # nothing is sent twice
    world(tmp_path, ["why?"], 26); assert "one note a day" in s.main(P, C, now=now)
    (P / "fu_sched/health_v2.json").write_text(json.dumps({"observed_epoch": now + 86400, "checks": []})); assert "left note" in s.main(P, C, now=now + 86400)

def test_shared_folder_gone(tmp_path):
    assert "could not reach" in s.main(world(tmp_path, ["x"]), tmp_path)

def test_waits_for_the_whole_morning(tmp_path, monkeypatch):
    monkeypatch.setattr(s, "FROM", 13 * 60 + 15); P, C = world(tmp_path, good=13), shared(tmp_path); at = lambda h, m: time.mktime((2027, 1, 5, h, m, 0, 0, 0, -1))
    assert "after 13:15" in s.main(P, C, now=at(0, 10)) and "left note" in s.main(P, C, now=at(13, 25))

def test_a_person_need_not_wait_for_the_afternoon(tmp_path, monkeypatch):
    monkeypatch.setattr(s, "FROM", 13 * 60 + 15); C = shared(tmp_path); at = lambda m: time.mktime((2027, 1, 5, 2, m, 0, 0, 0, -1)); asked = []
    for i in range(s.ASKS + 1):
        asked.append(f"ask{i}"); P = world(tmp_path, asked, 13, False); r = s.main(P, C, now=at(i))
        if i == s.ASKS: assert "left note" not in r; break
        n = r.split("left note ")[1].split(",")[0]; t = (C / f"stim/notes/{n}.md").read_text(); assert f"ask{i}" in t and "q1" not in t and "stuck" not in t; answer(tmp_path, n)

def test_words_still_being_written_stay_home(tmp_path):
    P, C, now = world(tmp_path, ["x"]), shared(tmp_path), time.time(); (P / "wall/wall.json").write_text(json.dumps({"strokes": [{"id": "s1", "text": "HALF A THOUGHT", "go": True, "t": now - 60}]}))
    r = s.main(P, C, now=now); n = r.split("left note ")[1].split(",")[0]; assert "HALF" not in (C / f"stim/notes/{n}.md").read_text()
