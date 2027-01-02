# The wall, now called CoWall

*Named by CoSteward{rick}, 31 December 2026. A quick search found no product of that name, only a near one, GoWall, for meetings. That was a look, and not a trademark check.*

*R0, 31 December 2026. A first sketch that works, on one home PC.*

> "Villages would gather around a fire that lit up a cave wall, and all would finger paint on shared surfaces, with reverence for each other's contributions." CoSteward{rick}, 31 December 2026

A chat box makes you ask, wait, and ask again. This is a surface. You write or talk on it. There is no send button. When you pause, local AIs come up and leave a mark beside your words.

**How the marks work**

- Three small models from three makers each offer one mark. Then each votes, without being told who wrote what, and a vote for your own does not count. The best two stay.
- When nobody is writing, the fire keeps moving: every ten minutes or so, one old mark has to defend its place.
- A mark may say something back more clearly, ask, disagree, or name one small step. It may not flatter.

**What is promised**

- No AI changes the person's words. Rub out any mark, and it stays out unless you change the paragraph.
- Everything stays on the computer. Nothing is sent, and nothing written here is carried out as an order.
- Every change is kept in `history.jsonl`. `WALL.md` is a plain copy that opens in anything.

**The fire is the gauge.** Its size follows how fast FU is really working, and one line says what is left and roughly how long. No scores. A number that can be chased will be chased.

**Where it could go [INT].** One surface in place of many: the ticker as its bottom edge, the orb as the door you open it with, the old bars retired. Other views (a map, a book, a picture) would be other walls behind the same door. First it has to earn its place as one plain wall.

**Find or go** (Ctrl+K) looks through the wall and everything in the folders of `pages.txt`. **Take it to another AI** packs one paragraph that you carry yourself, and puts the answer beside it ([`find.py`](find.py)).

**What it cannot do yet:** more than one computer; pictures. Marks can be wrong, and nobody has checked them.

**It has failed if** the person goes back to a plain text file within a month.

**Before growing it:** many people have built good shared editors, and some are free to use (Etherpad, Yjs). For several computers at once we should borrow one of those, and not write our own.

## FU's home page

The same program serves a home page at `/`. Plain things on top: what FU is doing in one sentence, and lists that people and FU share, from "what FU needs to become" to the shopping. Everything else is one click deeper. The lists are also saved as `LISTS.md`, with ordinary tick boxes, so any notes program can open them.

The shape at the top has no face on purpose. It breathes at FU's real pace, and lies still when FU rests. The small marks by the headings are grown from the words beside them. They are a pattern, not a language.

**The garden** is how we choose what FU does next. Each thing still to do is a bud. Everybody has five petals to give: the person, and each of three AIs. The AIs choose without seeing anyone else's petals, and each reads the list from a different place. Their petals stay hidden until the person has given all five, because a suggestion seen first can sway anybody. Then every petal opens in its owner's colour, with one sentence from each AI. The fullest bloom goes first. It is advice, and a person can overrule it.

From this page a person can pause FU, let it carry on, or allow ten more waves. Nothing else can be started here.

Run: `python wall.py --open` (add `--wall` to go straight to the wall). It needs Python, and Ollama for the marks. Without Ollama it is still a wall. Tests: `python -m pytest test_wall.py`.
