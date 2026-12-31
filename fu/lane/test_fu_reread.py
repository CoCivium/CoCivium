import importlib.util, json
from pathlib import Path
s = importlib.util.spec_from_file_location("rr", Path(__file__).with_name("fu_reread.py")); R = importlib.util.module_from_spec(s); s.loader.exec_module(R)
BODY = "# One\n\n" + "\n\n".join(f"Paragraph {i} says something plain about thing {i}. " * 12 for i in range(60)) + "\n\n# References\n\n" + "A source that should not be read. " * 40
def web(extra="", broken=False):
    def get(p):
        if broken and "AliensAwake" in p: raise OSError("no network")
        return "- [x](Whitepapers/WP01_a.md)\n- [y](Whitepapers/short/WP12_b.md)" if p == R.INDEX else BODY.replace("something", p[:9]) + (extra if "WP12" in p else "")
    return get
def test_a_week_a_change_and_a_bad_connection(tmp_path):
    (tmp_path / "plan").mkdir(); f = tmp_path / "plan" / "passages.json"; f.write_text("[]"); T = 1e9; D = 86400
    assert "wrote" in R.main(tmp_path, get=web(), now=T); a = f.read_text(encoding="utf-8"); P = json.loads(a)
    assert {"WP01", "WP12", "CoTheoryAll"} <= {p["book"] for p in P} and "should not be read" not in a and all(350 <= len(p["text"]) <= 4000 for p in P)
    assert R.main(tmp_path, get=web("\n\n# New\n\n" + "new words " * 90), now=T + D) == "not yet"
    assert R.main(tmp_path, get=web(), now=T + 8 * D) == "nothing has changed" and "could not" in R.main(tmp_path, get=web(broken=True), now=T + 9 * D) and f.read_text(encoding="utf-8") == a
    assert R.main(tmp_path, get=lambda p: "", now=T + 10 * D).startswith("only 0") and f.read_text(encoding="utf-8") == a
    assert R.main(tmp_path, get=web("\n\n# New\n\n" + "new words " * 90), now=T + 11 * D).endswith("1 of them new")          # the rest keep their names
