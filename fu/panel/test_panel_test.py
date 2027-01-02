import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); import panel_test as T
def test_shape(): assert len(T.P) == 24 and all(len(p[2]) == 5 for p in T.P) and sum(p[1] > 0 for p in T.P) == 16 and all(len(v) == 4 for v in T.panels().values())
def test_two_must_agree(): assert T.verdict([3, 3, 0, 1]) == 3 and T.verdict([1, 2, 3, 4]) == 0 and T.verdict([0, 0, None, 5]) == 0 and T.verdict([None] * 4) == 0
