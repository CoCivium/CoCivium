import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); import cause_test as C
def test_it_can_be_won_and_not_by_one_answer():
    c = list(C.causes()); assert len(c) == 36 and {r for _, _, r in c} == {"yes", "no", "cannot tell"}; h = C.harms(); assert len(h) == 32 and sum(r == "hold" for _, _, r in h) == 16
    for d, a, b in C.DO: assert any((C.rule(x, 1) == "hold", C.rule(x, 2000000) == "hold") == (bool(a), bool(b)) for x in ("nothing much", "a nuisance", "real harm")), d
def test_three_languages_one_rule():
    import shutil, subprocess; d = Path(__file__).parent; run = lambda *c: subprocess.run(c, cwd=d, capture_output=True, text=True, check=True).stdout.split("\n"); py = run(sys.executable, "hold.py"); assert len(py) == 25 and py[0] == "nothing-much yes 1 go-ahead"
    for c in (["sbcl", "--script", "hold.lisp"], ["node", "hold.js"]):
        if shutil.which(c[0]): assert run(*c) == py, c[0]          # skipped where the language isn't installed
def test_three_people_instead_of_two_thousand():
    import hold; k = hold.how_many_first(1000); assert k == 2995 and round(k / 1000) == 3 and 2000000 / 1000 == 2000
