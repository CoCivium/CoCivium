import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); import cotime_test as C
def test_ignoring_the_age_cannot_win():
    it = C.items(); assert len(it) == 32; flips = [(x, y) for x, y in zip(it[::2], it[1::2]) if x[2] != y[2]]; assert len(flips) == 10 and sum(c for _, _, c in it) == 16
def test_no_time_shows_no_time(): assert C.shown("x", 60, "none") == "THE NOTE: x" and "1 hour ago" in C.shown("x", 60, "age") and "19:00" in C.shown("x", 60, "dates")
def test_the_program_does_the_clock():
    import shelf_life as S; assert S.again("a few minutes", 20) and not S.again("a few hours", 20) and not S.again("many years", 500 * 1440); best = {n: next(l for l in S.LIFE if all(S.again(l, a) == c for m, a, c in C.items() if m == n)) for n, _, _ in C.items()}; assert len(best) == 16          # every note can be got right
