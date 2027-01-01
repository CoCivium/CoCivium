import json, os, sys, time, zipfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import fu_drain as D

def gpt(i, msgs, upd=1.7e9, arch=False, title="Soup"):
    m, prev = {"root": {"message": None, "parent": None}}, "root"
    for n, (r, t) in enumerate(msgs): m[f"n{n}"] = {"parent": prev, "message": {"author": {"role": r}, "content": {"content_type": "text", "parts": [t]}}}; prev = f"n{n}"
    m["stray"] = {"parent": "root", "message": {"author": {"role": "user"}, "content": {"parts": ["a branch they left"]}}}
    return {"conversation_id": i, "title": title, "create_time": 1.69e9, "update_time": upd, "is_archived": arch, "mapping": m, "current_node": prev}
CL = {"uuid": "c1", "name": "Boats", "created_at": "2026-05-01T10:00:00Z", "updated_at": "2026-05-02T10:00:00Z", "chat_messages": [{"sender": "human", "text": "", "content": [{"type": "text", "text": "We decided to sell the small boat before winter comes."}]}, {"sender": "assistant", "text": "Good.", "content": []}]}

def pack(p, name, L, extra=()):
    z = p / name
    with zipfile.ZipFile(z, "w") as f:
        f.writestr("conversations.json", json.dumps(L))
        for n, t in extra: f.writestr(n, t)
    os.utime(z, (time.time() - 300,) * 2); return z

def ask(system, user):
    q = "we decided to sell the small boat before winter" if "small boat" in user else "the soup is better on the second day"
    return {"found": [{"kind": "decision", "say": "It is settled.", "quote": q, "who": "person"}, {"kind": "fact", "say": "Made up.", "quote": "words that nobody ever wrote in there", "who": "ai"}], "private": "doctor" in user, "others": True}

def run(tmp, **k): return D.main(tmp / "co", places=[tmp / "dl"], ask=ask, away=lambda P: True, **k)

def test_whole_way(tmp_path):
    d = tmp_path / "dl"; d.mkdir(); pack(d, "a.zip", [gpt("g1", [("user", "The soup is better on the second day."), ("assistant", "So are arguments.")]), gpt("g2", [("user", "The doctor said the soup is better on the second day.")], arch=True)], [("../../evil.txt", "x")]); pack(d, "b.zip", [CL])
    assert "3 came home" in run(tmp_path); H = tmp_path / "co" / "home"; h = json.loads((H / "home.json").read_text()); assert h["chats"] == h["read"] == 3 and h["not_archived_there"] == 2 and h["maybe_for_others"] == 2
    assert not list(tmp_path.rglob("evil.txt")); t = "".join(f.read_text() for f in (H / "chats").rglob("*.md")); assert "small boat" in t and "a branch they left" not in t
    n = [json.loads(f.read_text()) for f in (H / "notes").glob("*.json")]; assert all(len(x["found"]) == 1 and x["dropped"] == 1 for x in n)          # the invented quote is gone
    assert run(tmp_path) == "chats: nothing new"

def test_a_newer_export_only_rereads_what_changed(tmp_path):
    d = tmp_path / "dl"; d.mkdir(); a = gpt("g1", [("user", "The soup is better on the second day.")]); pack(d, "a.zip", [a, CL]); run(tmp_path)
    b = gpt("g1", [("user", "The soup is better on the second day."), ("user", "And on the third?")], upd=1.75e9); pack(d, "z.zip", [b, CL]); assert "0 came home, 1 had changed, 1 read" in run(tmp_path)
    pack(d, "zz.zip", [a]); assert "0 came home, 0 had" in run(tmp_path) or "nothing new" in run(tmp_path)          # an old export cannot undo a new one
    assert "third" in "".join(f.read_text() for f in (tmp_path / "co/home/chats").rglob("*.md"))

def test_goes_on_where_it_stopped(tmp_path, monkeypatch):
    d = tmp_path / "dl"; d.mkdir(); pack(d, "a.zip", [gpt("g1", [("user", "The soup is better on the second day. " * 900)])]); run(tmp_path, minutes=0)
    I = json.loads((tmp_path / "co/home/index.json").read_text()); assert [e["label"] for e in I.values()] == ["landed"]; run(tmp_path); I = json.loads((tmp_path / "co/home/index.json").read_text()); assert [e["label"] for e in I.values()] == ["archive-ready"]

def test_secrets_never_reach_the_model(tmp_path):
    d = tmp_path / "dl"; d.mkdir(); seen = []; pack(d, "a.zip", [gpt("g1", [("user", "my key is sk-" + "a1B2" * 8 + " ok, the soup is better on the second day")])])
    D.main(tmp_path / "co", places=[d], ask=lambda s, u: seen.append(u) or ask(s, u), away=lambda P: True); assert "sk-a1" not in seen[0] and json.loads((tmp_path / "co/home/home.json").read_text())["with_secrets"] == 1

def test_beside_the_person_but_never_while_resting(tmp_path):
    d = tmp_path / "dl"; d.mkdir(); pack(d, "a.zip", [CL]); D.main(tmp_path / "co", places=[d], ask=ask, away=lambda P: False); assert json.loads((tmp_path / "co/home/home.json").read_text())["read"] == 1          # it reads beside the person, in short turns
    (tmp_path / "co/fu_sched").mkdir(); (tmp_path / "co/fu_sched/PAUSE").write_text("x"); assert "resting" in D.main(tmp_path / "co", places=[d], ask=ask)

def test_other_zips_and_broken_ones(tmp_path):
    d = tmp_path / "dl"; d.mkdir(); (d / "bad.zip").write_bytes(b"nope"); z = d / "x.zip"
    with zipfile.ZipFile(z, "w") as f: f.writestr("photo.txt", "x")
    os.utime(z, (1, 1)) if os.name == "nt" else os.utime(z, (time.time() - 300,) * 2); assert run(tmp_path) == "chats: nothing new"


def test_pieces_copied_while_scrolling_become_one_chat(tmp_path):
    L = [f"Line {i}: something was said here about the small boat and the winter." for i in range(40)]; C = tmp_path / "co" / "home" / "copies"; C.mkdir(parents=True)
    def put(n, x, t): (C / n).write_text("\n\n".join(x), encoding="utf-8"); os.utime(C / n, (time.time() - t,) * 2)
    put("a.md", ["Menu"] + L[20:40] + ["Ask anything"], 900); put("b.md", ["Menu"] + L[8:25] + ["Ask anything"], 800); put("c.md", L[0:12], 700); put("d.md", L[0:12], 600); put("z.md", ["Quite another matter, about soup and the doctor.", "It goes on.", "And stops."], 500)
    m = run(tmp_path); H = tmp_path / "co" / "home"; I = json.loads((H / "index.json").read_text()); assert "2 came home" in m and len(I) == 2
    t = (H / next(e["file"] for e in I.values() if e["words"] > 100)).read_text(); assert [l for l in t.splitlines() if l.startswith("Line ")] == L
    assert "is each one whole" in (H / "HOME.md").read_text() and json.loads((H / "home.json").read_text())["exported"] == 0; assert run(tmp_path) == "chats: nothing new"

def test_two_chats_that_only_share_a_footer_stay_two():
    assert len(D.join([("a", "Good morning to all of you here\nYes\nOK\nBye"), ("b", "A different day and a different thing\nYes\nOK\nBye")])) == 2

def test_a_second_look_can_only_add_a_yes(tmp_path):
    d = tmp_path / "dl"; d.mkdir(); pack(d, "a.zip", [CL]); seen = []
    D.main(tmp_path / "co", places=[d], ask=ask, away=lambda P: True, look=lambda t: seen.append(t) or "small boat" in t); H = tmp_path / "co/home"; h = json.loads((H / "home.json").read_text()); assert seen and h["maybe_for_others"] == 0 and "because of:" in (H / "HOME.md").read_text()
    assert len(D.bits("one " * 250)) == 3
