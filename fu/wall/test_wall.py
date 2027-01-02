import json, sys, tempfile, threading, time, urllib.request, urllib.error
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import wall as W
LONG = "I want a wall where all of us can write together"
def fake(m, s, u, schema): return {"number": 1} if "number" in schema["properties"] else {"kind": "step", "note": f"You could try {m} for a day and see what you miss"}
def make(ask=fake): return W.Wall(tempfile.mkdtemp(), ask)
def test_waits_for_a_pause_then_marks_few():
    w = make(); w.write("aaaa", LONG); now = time.time(); assert not w.turn(now, now); assert w.turn(now + 20, now) and len(w.d["marks"]) == W.KEEP and not w.turn(now + 30, now)
def test_never_changes_the_persons_words():
    w = make(); w.write("aaaa", LONG); w.turn(time.time() + 20, time.time()); assert w.d["strokes"][0]["text"] == LONG and LONG in (w.dir / "WALL.md").read_text(encoding="utf-8")
def test_an_edit_during_the_contest_wins():
    w = make(); w.ask = lambda *a: (w.write("aaaa", LONG + " and more"), fake(*a))[1]; w.write("aaaa", LONG); w.turn(time.time() + 20, time.time()); assert w.d["marks"] == []
def test_rubbed_out_stays_out():
    w = make(); w.write("aaaa", LONG); w.turn(time.time() + 20, time.time())
    for m in list(w.d["marks"]): w.rub(m["id"])
    assert w.d["marks"] == [] and not w.turn(time.time() + 40, time.time())
def test_works_with_no_models_and_reloads():
    def none(*a): raise OSError
    w = make(none); w.write("aaaa", LONG); w.turn(time.time() + 20, time.time()); assert not w.turn(time.time() + 40, time.time()) and W.Wall(w.dir, none).d["strokes"][0]["text"] == LONG
def test_other_pages_are_refused():
    w = make(); s = W.serve(w, 8799); threading.Thread(target=s.serve_forever, daemon=True).start()
    def go(path, data=None, **h):
        try: return urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:8799" + path, data, h)).status
        except urllib.error.HTTPError as e: return e.code
    b = json.dumps({"id": "bbbb", "text": LONG}).encode()
    assert go("/state") == 200 and go("/state", Host="evil.example:8799") == 403 and go("/write", b, Origin="https://evil.example") == 403 and go("/write", b) == 403 and w.d["strokes"] == []
    assert go("/write", b, Origin="http://127.0.0.1:8799") == 200 and len(w.d["strokes"]) == 1; s.shutdown(); s.server_close()
def test_an_empty_echo_is_not_a_mark():
    w = make(lambda m, s, u, sc: {"kind": "question", "note": "ask one real question"}); w.write("aaaa", LONG); w.turn(time.time() + 20, time.time()); assert w.d["marks"] == []
def test_the_gauge_only_reports_what_was_measured():
    w = make(); assert w.gauge(0) is None or "left" in w.gauge(0); w.dir = w.dir / "wall"; (w.dir.parent / "lane").mkdir(); f = w.dir.parent / "lane" / "status.txt"
    f.write_text("x|100|900"); assert w.gauge(1000)["pace"] is None; f.write_text("x|400|600"); assert w.gauge(1300) == {"done": 400, "left": 600, "pace": 60}
def test_lists_waves_and_pause():
    w = make(); r = w.dir / "co"; w.dir = r / "wall"; (r / "fu_sched").mkdir(parents=True); (r / "lane" / "plan").mkdir(parents=True); h = W.Home(r); l = h.lists[2]["id"]
    h.change({"op": "add", "list": l, "text": "  Turkey  "}); i = h.lists[2]["items"][0]; h.change({"op": "tick", "list": l, "item": i["id"]}); assert "- [x] Turkey" in (r / "wall" / "LISTS.md").read_text(encoding="utf-8") and W.Home(r).lists[2]["items"][0]["done"]
    h.pause(True, "stop"); s = h.state(None); assert s["paused"] and not s["full"]; h.pause(True, "STOP"); assert h.state(None)["full"]; h.pause(False); assert not (r / "fu_sched" / "PAUSE").exists(); f = r / "lane" / "plan" / "waves.json"
    f.write_text(json.dumps({"n": 10, "half": "judge", "stopped": "x", "waves": []})); h.more(); assert json.loads(f.read_text())["stopped"] == "x"
    f.write_text(json.dumps({"n": 10, "half": "", "stopped": "x", "waves": []})); h.more(); s = json.loads(f.read_text()); assert s["since"] == 10 and not s["stopped"]
def test_the_garden_hides_the_others_and_counts_fairly():
    w = make(); r = w.dir / "co"; (r / "wall").mkdir(parents=True); h = W.Home(r); s = h.seeds(); seen = []
    def ask(m, sy, u, sc): seen.append(u); return {"first": 1, "second": 2, "why": "It matters."}
    while h.poll(ask): pass
    assert len(seen) == 3 and len(set(seen)) == 3 and "petal" not in " ".join(seen)
    for i in range(4): h.petal(s[0]["id"], 1)
    g = h.garden(); assert g["left"] == 1 and g["reasons"] == [] and g["waiting"] == 3 and set(g["blooms"][0]["by"]) <= {"you"} and not g["blooms"][1]["by"]
    h.petal(s[1]["id"], 1); h.petal(s[2]["id"], 1); g = h.garden(); assert g["left"] == 0 and len(g["reasons"]) == 3 and sum(sum(b["by"].values()) for b in g["blooms"]) == 20
    h.petal(s[0]["id"], -1); assert h.garden()["reasons"] == [] and W.Home(r).garden()["left"] == 1; h.petal("nonsense", 1); assert h.garden()["left"] == 1
    bad = W.Home(r); bad.votes = {}; assert bad.poll(lambda *a: {"first": 99, "second": 1, "why": ""}) and bad.garden()["waiting"] == 0


def test_a_paragraph_goes_out_and_the_answer_lands_beside_it(tmp_path):
    import json, wall as w
    W = w.Wall(tmp_path / "wall", ask=lambda *a: {}); W.write("a", "private words that stay at home"); W.write("b", "a verse to send"); W.write("c", "there is so much to do, CoLead all please"); W.carry("b", True)
    go = {s["id"]: s.get("go") for s in W.d["strokes"]}; assert go == {"a": None, "b": True, "c": True}; W.carry("c", False); W.write("c", "still CoLead all, please"); assert W.d["strokes"][2]["go"] is False          # kept back, and stays kept back
    d = tmp_path / "stim" / "answers"; d.mkdir(parents=True); (d.parent / "state.json").write_text(json.dumps({"seen": ["b"]})); (d / "n.md").write_text("# Answer\n\n### `b`\n\nA kind reply.\nSecond line.\n\n### `zzz`\n\nnobody\n\n## Not done\n\nx"); W.home_again(); W.home_again()
    m = [x for x in W.d["marks"] if x["who"] == w.BIG]; assert len(m) == 1 and m[0]["stroke"] == "b" and m[0]["text"] == "A kind reply.\nSecond line." and W.d["strokes"][1]["sent"]
    W.carry("b", False); assert W.d["strokes"][1]["go"]; W.write("b", "a verse to send, now longer than six words long"); W.contest(W.d["strokes"][1], []); assert any(x["who"] == w.BIG for x in W.d["marks"])


def test_the_first_answer_comes_at_once_and_the_others_wait(tmp_path):
    import time, wall as w
    asked = []
    def ask(m, system, user, schema): asked.append(m); return {"yes": system == w.care.LIGHT} if "yes" in schema["properties"] else {"answer": "A quick warm reply to you."} if system.startswith(w.SAY) else {"number": 1} if system == w.VOTE else {"kind": "back", "note": f"A slower second thought from {m} about the words you wrote."}
    W = w.Wall(tmp_path / "wall", ask=ask); W.here(); W.write("a", "one two three four five six seven"); now = time.time()
    assert not W.turn(now, now) and W.turn(now + 2, now) and set(asked) == {w.FIRST} and (tmp_path / "wall/HERE").exists()          # one AI only, two seconds after the pause
    assert not W.turn(now + 5, now) and len(W.d["marks"]) == 1
    assert W.turn(now + 200, now + 200); who = [m["who"] for m in W.d["marks"]]; assert who[0] == w.FIRST and W.d["marks"][0].get("first") and len(who) == 2 and who[1] != w.FIRST          # the person has gone: one more thought, and the first one stays
    n = len(asked); assert not W.turn(now + 210, now + 200) and len(asked) == n
    W.here(); W.write("a", "one two three four five six seven eight"); W.turn(time.time() + 2, now); assert [m["text"] for m in W.d["marks"]] == ["A quick warm reply to you."]


def test_slow_ones_stop_when_the_person_comes_back(tmp_path):
    import time, wall as w
    asked = []
    def ask(m, *a): asked.append(m); W.seen_at = time.time() + 5; return {"kind": "back", "note": "eight or more words in this slow and thoughtful note"}
    W = w.Wall(tmp_path / "wall", ask=ask); W.write("a", "one two three four five six seven"); W.contest(W.d["strokes"][0], []); assert asked == [w.MODELS[0]] and not W.d["marks"]


def test_the_score_is_only_what_happened(tmp_path):
    import json, time, home
    (tmp_path / "wall").mkdir(); t = time.time(); E = [{"t": t, "quick": "a", "after": 2.1}, {"t": t, "quick": "b", "after": 30}, {"t": t, "quick": "c", "after": 1.8}, {"t": t, "carry": "x", "go": True}, {"t": t, "carry": "y", "go": True}, {"t": t, "carry": "y", "go": False}, {"t": t, "came_home": ["n.md"]}, {"t": t, "wrote": "z", "text": "private"}]
    (tmp_path / "wall/history.jsonl").write_text("\n".join(map(json.dumps, E)) + "\nhalf a li"); s = home.Home(tmp_path).score(); assert len(s) == 1 and (s[0]["n"], s[0]["mid"], s[0]["worst"], s[0]["sent"], s[0]["back"]) == (3, 2.1, 30, 1, 1)


def test_a_long_link_cannot_push_the_page_wider():
    h = (Path(W.__file__).parent / "wall.html").read_text(encoding="utf-8"); assert "min-width:0;overflow-wrap:anywhere" in h and ".k{min-width:0}" in h


def test_years_of_notes_do_not_slow_a_save():
    w = make(); n = 5000; w.d["strokes"] = [{"id": f"s{i:05}", "text": LONG, "t": 1000 + i} for i in range(n)]; w.d["marks"] = [{"id": f"m{i:05}", "stroke": f"s{i:05}", "who": "FU", "text": f"note {i}", "t": 1} for i in range(n)]
    t = time.time(); w.write("s04999", LONG + "!"); took = time.time() - t
    md = (w.dir / "WALL.md").read_text(encoding="utf-8"); assert took < .5, took; assert md.count("> FU: note ") == n and md.rstrip().endswith("> FU: note 4999")


def test_a_second_wall_is_turned_away():
    import wall
    a = wall.Alone(("127.0.0.1", 0), wall.BaseHTTPRequestHandler)
    try: wall.Alone(("127.0.0.1", a.server_port), wall.BaseHTTPRequestHandler); assert False, "two walls on one port"
    except OSError: pass
    finally: a.server_close()


def test_heavy_lines_get_the_plain_voice():
    import care
    for t in ("I'm selling the house today. Write to the agent and send it.", "Is she still fit to decide?", "You are the only one who understands me."): assert care.heavy(t), t
    for t in ("I will go and buy bread", "The fire will never go out", "we might sail round the world"): assert not care.heavy(t), t
    yes = lambda model, system, user, schema: {"yes": "cameras" in user}
    assert care.heavy("The neighbours have put cameras in my lamps.", yes, "m") and not care.heavy("The deer ate every single tulip.", yes, "m")


def test_a_hint_gets_the_quiet_voice(tmp_path):
    import wall as w
    def ask(m, system, user, schema): return {"yes": False} if "yes" in schema["properties"] else {"answer": "QUIET" if system.startswith(w.care.QUIET) else "MERRY" if system.startswith(w.SAY) else "PLAIN"}
    W = w.Wall(tmp_path / "wall", ask=ask); got = []
    for i, t in enumerate(("Seemed like a good moment to stop.", "I'm selling the house today, before breakfast.")):
        W.write(str(i), t); W.ask = lambda m, s, u, c, t=t: {**ask(m, s, u, c)} if "yes" in c["properties"] else (got.append(ask(m, s, u, c)["answer"]), {"answer": "two words or more"})[1]; W.quick(W.d["strokes"][-1])
    assert got == ["QUIET", "PLAIN"], got


def test_when_somebody_is_missed_no_ai_is_asked():
    import care
    for t in ("Wishing I could talk to him again.", "Dad would have loved this snow.", "I miss the old dog.", "It's a year since he died", "we still miss her"): assert care.missed(t), t
    for t in ("I missed the bus", "He would like a sandwich tomorrow", "The battery died", "Soup again"): assert not care.missed(t), t


def test_every_page_wears_the_mark():
    here = Path(W.__file__).parent
    assert all('href="/mark.svg"' in (here / f).read_text(encoding="utf-8") for f in ("wall.html", "home.html", "bar.html")) and "<script" not in (here / "mark.svg").read_text()
