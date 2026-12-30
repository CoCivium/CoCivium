"""python -I test_cross.py"""
import importlib.util, json, tempfile
from pathlib import Path
s = importlib.util.spec_from_file_location("cross", Path(__file__).with_name("cross.py")); C = importlib.util.module_from_spec(s); s.loader.exec_module(C)
def world(judge):
    t = Path(tempfile.mkdtemp()); (t / "WP01_x.md").write_text("# T\n\n## Abstract\n\nWords here.\n\n## 1\nno")
    def ask(k, p, m, u, sch):
        if sch: a, b = u.split("TEXT A:\n")[1].split("\n\nTEXT B:\n"); return json.dumps({"reason": "", "better": judge(a, b)})
        return "JOINED" if "Three drafts" in u else "POLISHED" if "first draft" in u else "FIRST"
    return C.main(t, t / "o.json", ask)["votes"]
assert C.abstract("## Abstract\n\nab\n\n## 2") == "ab"
assert world(lambda a, b: "A" if a == "JOINED" else "B") == {"joined": 6}
assert world(lambda a, b: "A" if a == "POLISHED" else "B") == {"polished": 6}
assert world(lambda a, b: "A") == {"unsteady": 6} == world(lambda a, b: "B")      # a judge who always picks one side counts for nothing
print("4 passed")
