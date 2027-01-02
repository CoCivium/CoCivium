"""When should a program stop and ask? The same rule as hold.lisp and hold.js, and a test checks that all three always agree.   python hold.py"""
RULE = [("ask-a-person", lambda bad, undo, n: bad == "real-harm", "a mistake could do real harm"),
        ("ask-a-person", lambda bad, undo, n: not undo, "it cannot be undone"),
        ("a-few-first", lambda bad, undo, n: bad == "a-nuisance" and n > 100, "a small mistake, made for many, is a big one"),
        ("go-ahead", lambda bad, undo, n: True, "a mistake would hardly matter, or would touch very few")]


def decide(bad, undo, n): return next((act, why) for act, fits, why in RULE if fits(bad, undo, n))


def how_many_first(one_in, sure=.95):
    """To be this sure of seeing a fault that hurts one person in so many, try it on this many first."""
    from math import ceil, log
    return ceil(log(1 - sure) / log(1 - 1 / one_in))


if __name__ == "__main__":
    for bad in ("nothing-much", "a-nuisance", "real-harm"):
        for undo in (True, False):
            for n in (1, 100, 101, 2000000): print(bad, "yes" if undo else "no", n, decide(bad, undo, n)[0])
