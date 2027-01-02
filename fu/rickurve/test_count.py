import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import count as C


def test_the_rules():
    t = "# List\n1. **DONE:** the kettle.\n2. **DONE as R0:** a page. NEXT: another.\n3. ~~an old idea~~\n4. Ask Ann. She's done with it.\n5. **DONE in part:** the roof.\n6. **DONE.** The next door, and hold the handle.\n7. **DONE**, a long one\n   that runs on. WAITING for rain.\n\nNot an item. DONE."
    assert C.count(t) == (7, 6, 3)          # asked; 1 2 3 5 6 7 look done; 1 3 6 have nothing left


def test_the_last_version_of_a_day_counts(): assert C.days([("2027-01-01 09:00", 5, 1, 1), ("2027-01-01 21:00", 9, 3, 2), ("2027-01-02 01:00", 9, 4, 2)]) == [("2027-01-01", 9, 3, 2), ("2027-01-02", 9, 4, 2)]
