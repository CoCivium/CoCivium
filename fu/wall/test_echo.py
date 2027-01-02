import sys, tempfile, time; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); import echo as E, wall as W
def fake(texts): return [[t.lower().count(w) + .001 for w in ("boat", "soup", "tree")] for t in texts]
def make(t, ask=fake):
    d = t / "CoCivium/docs/Concepts"; d.mkdir(parents=True); (d / "BOATS_R0.md").write_text("# Boats, and *who* lends them (R0)\n\n*30 December 2026.* " + "boat " * 20); (d / "SOUP.md").write_text("soup " * 20); h = t / "home"; h.mkdir(); (h / "trees.md").write_text("tree " * 20)
    w = t / "wall"; w.mkdir(); (w / "pages.txt").write_text(f"{t / 'CoCivium'}\n{h}\n"); return E.Echo(w, ask)
def S(text, i="a", **k): return {"id": i, "text": text, "t": 0, **k}
LONG = " and that is all that I can say of it for now"
def test_shows_the_pages_own_title_and_day(tmp_path):
    e = make(tmp_path); assert e.read() == 3; x = e.near("a boat"); assert x["title"] == "Boats, and who lends them" and x["day"] == "30 December 2026" and x["link"].endswith("?d=Concepts/BOATS_R0.md") and not x["home"]; y = e.near("a tree"); assert y["home"] and y["link"] == ""
def test_says_nothing_when_unsure_short_or_heavy(tmp_path):
    e = make(tmp_path); e.read(); assert e.near("nothing like it") is None; s = [S("the boat"), S("I miss my boat" + LONG, "b"), S("the boat" + LONG, "c", care=1), S("the boat" + LONG, "d")]
    while e.look(s, lambda t: "miss" in t): pass
    assert list(e.beside(s)) == ["d"]
def test_not_this_one_lasts_and_a_removed_page_is_forgotten(tmp_path):
    e = make(tmp_path); e.read(); s = [S("the boat" + LONG)]; e.look(s, lambda t: False); e.hide(e.beside(s)["a"]["page"]); assert e.beside(s) == {}; f = E.Echo(e.dir, fake); assert f.read() == 0 and f.near("a boat") is None
    (tmp_path / "home/trees.md").unlink(); f.read(); assert f.near("a tree") is None and "trees.md" not in e.keep.read_text()
def test_off_without_a_list_of_folders(tmp_path): (tmp_path / "wall").mkdir(); e = E.Echo(tmp_path / "wall", fake); assert e.read() == 0 and e.near("a boat") is None
def test_an_edit_takes_the_old_one_away(tmp_path):
    e = make(tmp_path); e.read(); s = [S("the boat" + LONG)]; e.look(s, lambda t: False); assert e.beside(s); s[0]["text"] = "the sky" + LONG; assert e.beside(s) == {}
