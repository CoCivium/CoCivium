import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); import fu_priors as P
def make(t):
    for n, x in {"BOATS": "The ferry crosses the harbour. Ropes, tides and a patient ferryman.", "TIDES": "Tides and harbour walls: how a ferryman reads the water.", "SOUP": "Onions, stock, pepper, and a long simmer.", "MASTER_LIST": "ferry harbour tides ferryman soup", "NEW": "A ferryman reads tides at the harbour. See [boats](BOATS.md)."}.items(): (t / f"{n}.md").write_text(x)
    return P.shelf(t)
def test_finds_what_was_not_mentioned_and_no_lists(tmp_path):
    s = make(tmp_path); d = [f.name for _, f, _ in s.dropped(tmp_path / "NEW.md", 2)]; assert d[0] == "TIDES.md" and "BOATS.md" not in d and "MASTER_LIST.md" not in d
def test_says_why_and_measures_itself(tmp_path):
    s = make(tmp_path); assert "tides" in s.near(tmp_path / "NEW.md")[0][2] or "ferryman" in s.near(tmp_path / "NEW.md")[0][2]; assert P.how_good(s, 2)[:2] == (1, 1)
