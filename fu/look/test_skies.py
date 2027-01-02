import sys, xml.etree.ElementTree as X
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import skies as S
N = [{"t": t, "f": f"docs/Concepts/{t[0]}.md", "c": "Concepts", "p": [i, 2 * i, 3], "d": 1} for i, t in enumerate(['A page <of> "ours"', "Bee", "Cee & co"])]; M = {"nodes": N, "clouds": [{"k": "Concepts"}], "links": [[0, 1, "s", ["CoMap", "CoTail"]]], "words": [[0, 2, "CoHaze", ["CoHaze"]]]}; D = [[2, ["Part", 5]], [0], [1]]
def test_a_sky_is_sound_and_says_what_is_in_it(): s = S.sky(M, D, 0); X.fromstring(s); assert "Bee" in s and "Cee &amp; co" in s and s.count("<polyline") == 3 and "stroke-dasharray" in s and s == S.sky(M, D, 0) and "script" not in s
def test_a_page_without_threads_says_so(): assert "Nothing is joined to it yet" in S.sky({**M, "links": [], "words": []}, D, 1)
def test_the_picture_goes_in_once(): t = "# T\n\nWords.\n"; a = S.put(t, "img/sky/A.svg", S.alt(M, 0, [1]), "docs/Concepts/A.md"); b = S.put(a, "img/sky/A.svg", S.alt(M, 0, [1, 2]), "docs/Concepts/A.md"); assert a.startswith("# T\n\n[![") and a.endswith("\n\nWords.\n") and b.count("img/sky") == 1 and "Cee" in b and S.put("no title", "x", "y", "z") == "no title"
