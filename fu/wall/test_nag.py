import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from nag import Nag, DAY
T = 2_000_000_000
def new(p, sent=0, ember=True):
    (p / "wall").mkdir(); (p / "fu_tray").mkdir(); (p / "wall/wall.json").write_text(json.dumps({"strokes": [{"id": str(i), "text": "x", "go": True} for i in range(sent)]}))
    (p / "home").mkdir(); (p / "home/home.json").write_text('{"chats": 2, "read": 1}')
    if ember: (p / "fu_tray/ember_first_seen.txt").write_text("x")
    return Nag(p)
def test_one_at_a_time_and_the_weightiest_first(tmp_path):
    n = new(tmp_path, ember=False); assert n.now(t=T)["kind"] == "here"; assert n.now(True, t=T)["kind"] == "tide"
def test_not_now_gets_quieter(tmp_path):
    n = new(tmp_path); n.answer("here", "later", T); assert not n.now(t=T + .9 * DAY) and n.now(t=T + 1.1 * DAY); n.answer("here", "later", T); assert not n.now(t=T + 2.9 * DAY) and n.now(t=T + 3.1 * DAY); n.answer("here", "later", T); assert not n.now(t=T + 8.9 * DAY)
def test_never_is_never(tmp_path): n = new(tmp_path); n.answer("here", "never", T); assert not n.now(t=T + 9999 * DAY)
def test_silent_when_all_is_well(tmp_path): assert new(tmp_path, sent=3).now(t=T) is None
def test_a_dream_is_told_once(tmp_path):
    n = new(tmp_path, sent=3); (tmp_path / "dream").mkdir(); (tmp_path / "dream/dreams.jsonl").write_text(json.dumps({"t": "2026-12-31T12:59"})); assert n.now(t=T)["kind"] == "dream"; n.answer("dream", "done", T); assert not n.now(t=T + 5 * DAY)
def test_nonsense_and_broken_files_do_no_harm(tmp_path):
    n = new(tmp_path); n.answer("x", "done"); n.answer("here", "buy"); assert not n.f.exists(); (tmp_path / "wall/nags.json").write_text("{"); (tmp_path / "wall/wall.json").write_text("{"); assert n.now(t=T)
def test_an_answer_never_brings_the_next_one(tmp_path):
    n = new(tmp_path, ember=False); n.answer("here", "later", T); assert not n.now(t=T + 3 * 3600) and n.now(t=T + 5 * 3600)["kind"] == "ember"
def test_an_answer_is_waiting_only_if_it_is_on_the_wall(tmp_path):
    n = new(tmp_path, sent=3); (tmp_path / "wall/history.jsonl").write_text(json.dumps({"t": T, "came_home": ["a.md"]})); assert not n.now(t=T)
    w = json.loads((tmp_path / "wall/wall.json").read_text()); w["marks"] = [{"who": "bigger", "t": T}]; (tmp_path / "wall/wall.json").write_text(json.dumps(w)); assert n.now(t=T)["kind"] == "back"
def test_old_chats_are_never_asked_for_and_released_when_read(tmp_path):
    n = new(tmp_path, sent=3); assert not n.now(t=T); h = tmp_path / "home/home.json"; h.write_text('{"chats": 2, "read": 2, "exported": 2}'); assert "archive" in n.now(t=T)["say"]; h.unlink(); assert not n.now(t=T)
