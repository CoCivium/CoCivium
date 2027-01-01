# The orb: the smallest FU (R0)

*31 December 2026. CoSteward{rick}: the smallest form of the bar is "a CoOrb, no? Like a floating ghostly dot", like the light behind CoWall, but small enough to ignore. And one day, all of it should be predictive.*

**One FU, four sizes. Each opens the next.**

| Size | For |
|---|---|
| **Orb** | Knowing that FU is there, and nothing more |
| **Ember** | Saying one thing, and hearing one back |
| **[CoBar](../../docs/FU/COBAR_R0.md)** | Keeping an eye on it while you work |
| **CoWall** | Thinking aloud, at length |

**What its light means:** orange, well. Blue and slow, resting. A bright ring, an answer is waiting. Red, FU needs a look. Grey, it can't see FU. The icon by the clock brightens for a waiting answer too.

**What it does:** one press opens the ember. Drag it anywhere, and it remembers. The right button has *fainter, brighter, smaller, bigger, hide*. To bring it back, say "show orb" to the ember. It takes no keyboard focus and makes no sound. It is meant to leave when a film, a game or a talk fills the screen, and to hold still if Windows has animations off.

**Tried on one PC, 31 December:** it drew itself, joined the icon's program, appeared, and used under 2% of one processor core. **Not tried:** the ring with a real answer, two screens, the full-screen rule, or a person using it for a day. **Added 1 January 2027:** when FU's own panel opens over the orb, the orb waits beside it, and goes home afterwards (rick saw it sitting on a word). Tried with a stand-in panel: no overlap, and back to the same spot. The keyboard can't reach the orb. The icon by the clock is the way in for anybody who needs that.

`orb.ps1 -Shot <folder>` draws a few pictures of itself. `add_to_tray.py` joins it to FU's icon and the ember.

## Prediction, one day

An older page of ours has the rule: [*predicted* is not *typed*, and not *allowed*](../../docs/Architecture/CORELATIONAL_UX_PREDICTIVE_INPUT_R0.md). So:

1. **First, guess in silence.** FU writes down what it thinks a person will do next (open the wall, ask for the film, rest FU), and what they then did. On this PC only.
2. **Beat the dull guess.** "The same as last time" is right surprisingly often. If FU can't beat it over two weeks, it shows nothing.
3. **Then one faint suggestion,** in the bar, never in the way, and gone if it isn't taken. It may get something *ready*. It never *does* it.
4. **A switch, and a page** that shows everything it noted, with a way to erase it.

**It has failed if** somebody feels watched. Then it goes, however good the guesses were.
