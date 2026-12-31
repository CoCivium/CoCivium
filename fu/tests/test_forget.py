import json, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import forget as F

def g(m, *a): return subprocess.run(["git", *a], cwd=m, capture_output=True, check=True).stdout.decode()
def commit(m, msg): g(m, "add", "-A"); g(m, "commit", "-q", "--allow-empty", "-m", msg)
def mem():
    m = Path(tempfile.mkdtemp())
    for a in (["init", "-q"], ["config", "user.name", "t"], ["config", "user.email", "t@example.invalid"], ["config", "commit.gpgsign", "false"]): g(m, *a)
    (m / "human.md").write_text("- likes tea\n", encoding="utf-8"); commit(m, "one")
    (m / "human.md").write_text("- likes tea\n- my café code is BLUE-77\n", encoding="utf-8")
    (m / "conversation.jsonl").write_text(json.dumps({"content": "my café code is BLUE-77"}) + "\n" + json.dumps({"content": "hello"}) + "\n", encoding="utf-8")
    (m / "receipts.jsonl").write_text('{"kind": "reply", "prev": "e3b0"}\n', encoding="utf-8"); (m / "sub").mkdir(); (m / "sub" / "state.json").write_text('{"note": "café code"}'); commit(m, "learn: café code")
    (m / "human.md").write_text("- likes tea\n- likes boats\n", encoding="utf-8"); commit(m, "three"); return m

def test_preview_changes_nothing():
    m = mem(); h = g(m, "rev-parse", "HEAD"); p = F.preview(m, "café code"); assert set(p) == {"conversation.jsonl", "sub/state.json"} and g(m, "rev-parse", "HEAD") == h and not g(m, "status", "--porcelain")
def test_gone_everywhere_and_the_rest_kept():
    m = mem(); dates = g(m, "log", "--format=%ad"); r = F.forget(m, "Café  CODE"); assert r["still_found"] == [] and r["past_versions_rewritten"] >= 2
    assert g(m, "log", "--format=%ad").endswith(dates) and "likes boats" in (m / "human.md").read_text() and "hello" in (m / "conversation.jsonl").read_text()
    assert "likes tea" in g(m, "show", "HEAD~3:human.md") and g(m, "show", "HEAD~2:human.md") == "- likes tea\n" and not g(m, "status", "--porcelain"); g(m, "fsck", "--full")
def test_receipts_untouched():
    m = mem(); b = (m / "receipts.jsonl").read_bytes(); F.forget(m, "café code"); assert (m / "receipts.jsonl").read_bytes() == b and g(m, "show", "HEAD:receipts.jsonl").encode() == b.replace(b"\r\n", b"\n")
def test_unsaved_changes_are_cleaned_too():
    m = mem(); (m / "human.md").write_text("- likes tea\n- café code again\n", encoding="utf-8"); assert F.forget(m, "café code")["still_found"] == []
def test_stash_and_loose_objects():
    m = mem(); (m / "human.md").write_text("- secret pear\n"); g(m, "stash"); subprocess.run(["git", "hash-object", "-w", "--stdin"], cwd=m, input=b"secret pear", capture_output=True); assert F.forget(m, "secret pear")["still_found"] == []
def test_older_text_formats():
    for code in ("utf-16", "latin-1"):
        m = mem(); (m / "old.txt").write_bytes("keep é\r\nthe secret pear é\r\n".encode(code)); commit(m, "old"); r = F.forget(m, "secret pear é")
        assert r["still_found"] == [] and F.read_text((m / "old.txt").read_bytes())[0] == "keep é\r\n", code
def test_a_file_it_cannot_edit_is_reported_not_hidden():
    m = mem(); (m / "x.db").write_bytes(b"\0\1secret pear\0"); assert "x.db" in F.forget(m, "secret pear")["still_found"]
def test_short_words_refused():
    try: F.forget(mem(), "a ")
    except ValueError: return
    raise AssertionError
def test_neighbours_in_a_json_file_are_kept():
    m = mem(); (m / "p.json").write_text(json.dumps({"theme": "dark", "notes": ["buy tea", "secret pear", {"a": 1}], "x": {"y": "secret pear", "z": 2}})); commit(m, "p"); r = F.forget(m, "secret pear")
    assert r["still_found"] == [] and json.loads((m / "p.json").read_text()) == {"theme": "dark", "notes": ["buy tea", {"a": 1}], "x": {"z": 2}} and '"theme": "dark"' in g(m, "show", "HEAD:p.json")
def test_a_tag_it_cannot_handle_stops_it_before_anything_changes():
    m = mem(); g(m, "tag", "-a", "v1", "-m", "note"); (m / "human.md").write_text("- secret pear\n"); h = g(m, "rev-parse", "HEAD")
    try: F.forget(m, "secret pear")
    except RuntimeError as e: assert "nothing was changed" in str(e) and (m / "human.md").read_text() == "- secret pear\n" and g(m, "rev-parse", "HEAD") == h; return
    raise AssertionError
def test_no_git_folder():
    m = Path(tempfile.mkdtemp()); (m / "human.md").write_text("- x secret pear\n- y\n"); assert F.forget(m, "secret pear") == {"lines_removed": 1, "past_versions_rewritten": 0, "still_found": []}
def test_cli_preview_then_yes():
    m = mem(); c = [sys.executable, str(Path(F.__file__)), str(m), "café code", "--port", "9"]; a = subprocess.run(c, capture_output=True); assert a.returncode == 0 and b"Nothing has been changed" in a.stdout
    b = subprocess.run(c + ["--yes"], capture_output=True); assert b.returncode == 0 and b"nothing left in this folder" in b.stdout, b

if __name__ == "__main__":
    t = [v for k, v in list(globals().items()) if k.startswith("test_")]; [f() for f in t]; print(f"{len(t)} of {len(t)} passed")
