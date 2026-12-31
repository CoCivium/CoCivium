import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from fu_swap import swap
def test_finds_the_copy():
    r = swap({f: f"The idea that {f} should turn to a new field overlooks a great deal." for f in ("history", "biology", "medicine", "engineering")})
    assert all(s == 1 for s, _ in r.values())
def test_leaves_the_real_ones_alone():
    r = swap({"history": "Whose hand wrote this letter, and who paid for the ink?", "biology": "A frog will not wait until the grant arrives in spring.", "medicine": "She held the scan up to the window and said nothing yet."})
    assert all(s == 0 for s, _ in r.values())
def test_empty(): assert swap({"a": "", "b": "x"}) == {"a": (0.0, ""), "b": (0.0, "")}
