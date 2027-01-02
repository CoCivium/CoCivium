import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from home import Home
T = "# 2027-01-01, in one minute\n\n## What changed\n- **FU** (2): [a page](https://github.com/CoCivium/x)\n- A page was\n  mended.\n\n## Waits for you\n- Change the **password**\n- Say yes or no\n\n## Waits for a shift\n- 9 open\n\n**Not shown:** whether any of this is right.\n"
def test_one_view_with_what_waits_first(tmp_path):
    h = Home(tmp_path / "co"); (tmp_path / "co/wall/TODAY.md").write_text(T, encoding="utf-8"); t = h.today(); assert len(t["made"]) == 5 and t["not"].startswith("whether") and [x["head"] for x in t["parts"]] == ["Waits for you", "What changed"] and t["parts"][0]["lines"] == ["Change the **password**", "Say yes or no"] and t["parts"][1]["lines"][1] == "A page was mended."
def test_nothing_written_shows_nothing(tmp_path): assert Home(tmp_path / "co").today(tmp_path / "none.md")["parts"] == []
def test_the_desk_and_the_switch(tmp_path):
    h = Home(tmp_path / "co"); (tmp_path / "co/wall/TODAY.md").write_text(T + "\n## Chats\n- one can go\n", encoding="utf-8"); d = h.desk(); assert d["place"] == "wall" and [x["head"] for x in d["parts"]] == ["Waits for you", "What changed"] and h.due() == 2
    h.move("chats"); assert h.place() == "chats"; h.move("nonsense"); assert h.place() == "chats"; h.move("wall"); assert h.place() == "wall"
