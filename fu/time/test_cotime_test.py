import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); import cotime_test as C
def test_ignoring_the_age_cannot_win():
    it = C.items(); assert len(it) == 32; flips = [(x, y) for x, y in zip(it[::2], it[1::2]) if x[2] != y[2]]; assert len(flips) == 10 and sum(c for _, _, c in it) == 16
def test_no_time_shows_no_time(): assert C.shown("x", 60, "none") == "THE NOTE: x" and "1 hour ago" in C.shown("x", 60, "age") and "19:00" in C.shown("x", 60, "dates")
