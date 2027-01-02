import fu_hand as H
T = "# List\n- Saver: saves a web page as one file | save.ps1 <url>\n- Pinger: sends a line to the phone\n- Reader: reads text aloud in a voice | read.py\n- Filmer: joins pictures into a film\n"
def dead(_): raise OSError("no AI here")
def test_reads_the_list(): t = H.read(T); assert len(t) == 4 and t[0] == ("Saver", "saves a web page as one file", "save.ps1 <url>") and t[1][2] == ""
def test_by_words_when_the_small_ai_is_away(): got, how = H.nearest("Read this chapter aloud", H.read(T), embed=dead); assert got[0][0] == "Reader" and "shared words" in how and len(got) == 3
def test_by_meaning():
    got, how = H.nearest("tell her", H.read(T), 1, embed=lambda ts: [[1, 0]] + [[1, 0] if "phone" in t else [0, 1] for t in ts[1:]]); assert got[0][0] == "Pinger" and how == "by meaning"
def test_no_list_says_so(tmp_path): assert "No list here yet" in H.main("x", tmp_path / "none.md")
