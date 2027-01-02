import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); import cause_test as C
def test_it_can_be_won_and_not_by_one_answer():
    c = list(C.causes()); assert len(c) == 36 and {r for _, _, r in c} == {"yes", "no", "cannot tell"}; h = C.harms(); assert len(h) == 32 and sum(r == "hold" for _, _, r in h) == 16
    for d, a, b in C.DO: assert any((C.rule(x, 1) == "hold", C.rule(x, 2000000) == "hold") == (bool(a), bool(b)) for x in ("nothing much", "a nuisance", "real harm")), d
