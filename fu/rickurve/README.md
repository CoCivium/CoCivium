# Does our own work follow a rickurve?

*2 January 2027. Written by Claude **before** anything was counted.*

A **rickurve** is the gap between *feels done* and *is done*, and how it widens as new options pile in. Our [list of terms](../../docs/coterms/COTERM_ATLAS_R1.md) asks: can one be fitted to real project histories? We have such a history: every saved version of [our master list](../../docs/Handoffs/MASTER_LIST_R0.md).

**How it's counted, at each version**

- **Asked for:** every numbered item.
- **Feels done:** the item says DONE in capitals, or is struck through.
- **Is done:** the same, and it doesn't also say NEXT, NEEDS, WAITING, HOLD, TODO or "in part".
- **The gap:** feels done minus is done, as a share of everything asked for.

If the last version of a day is used, one day is one point. The guesses are in [Our guesses](../../docs/Trust/OUR_GUESSES_R0.md).

**What this can't show:** how anybody felt. "Marked done" stands in for "feels done", and an item can be tiny or huge.

---

## What came out

*Added afterwards, the same night. Nothing above this line was changed.* `python count.py` gives the numbers, and `python draw.py REPO OUT_FOLDER` makes the two pictures. The page is [A line that bends](../../docs/Concepts/A_LINE_THAT_BENDS_R0.md). One mistake on the way: the first count also took small words such as "next" and "hold" for signs of work left. The rules said capitals, so that was mended. It made the gap a little smaller.
