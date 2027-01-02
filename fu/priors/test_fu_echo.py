import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); import fu_echo as E
def fake(texts, model): return [[t.lower().count(w) + .01 for w in ("boat", "soup", "tree")] for t in texts]
def test_finds_remembers_and_forgets(tmp_path):
    d = tmp_path / "d"; d.mkdir(); (d / "a.md").write_text("boat " * 20); (d / "b.md").write_text("soup " * 20); k = tmp_path / "k.json"
    e = E.Echo([d], k, ask=fake); assert e.read == 2 and e.near("a boat")[0][1].endswith("a.md"); assert E.Echo([d], k, ask=fake).read == 0
    (d / "a.md").unlink(); e = E.Echo([d], k, ask=fake); assert e.read == 0 and "a.md" not in k.read_text() and e.near("a boat")[0][1].endswith("b.md")
