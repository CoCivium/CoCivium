# One layer for the whole household (R0)

> **Look everywhere. Touch only what is yours.**  
> *A CoCivium line, CoSHAT 2026-12-31*

*31 December 2026. From CoSteward{rick}, in four minutes: FU should tune the open-source programs it stands on, by itself; "same with windows"; "endlessly"; and "eventually become a kind of federated OS for all devices, CivOS perhaps, or betters?" Then the hard question: "we should have built much of that in from the start no?"*

## In one breath

Not a new Windows. A thin layer that lives on top of whatever you already have, looks after itself, remembers your household, and can move house. Each device runs its own copy. None of them is the boss.

## Was it built in from the start?

Partly, and it can be counted. On 31 December 2026 the working parts of FU (lane, wall, nudge, keeper, tuner) held:

| | |
|---|---|
| Fixed addresses on rick's PC | **0** |
| Lines that work only on Windows | about 40 of 1,600, most of them in the tuner, the keeper and the lane |
| Tests that pass on Linux as well as being used on Windows | all but the ones for Windows itself |
| Computers it has actually lived on | **one** |

So it could move. It never has. **If we had built for every device from the start, we would probably have nothing running today.** The usual advice is good: make it work once, make it work twice, and only then make it general. We are at "twice".

## What each part would be, in an ordinary operating system

| An operating system has | FU has | State |
|---|---|---|
| A list of work, and fair turns | the lane and its scheduler | running |
| Something that restarts what falls over | the keeper | running |
| A desktop | the wall, the ember | running |
| Settings that suit the machine | the tuner (`fu/tune`) | running since today: looks always, tries one setting when you are away |
| Improvement of itself | the self-test (`fu/lane/fu_evolve.py`) | running; one small gain so far, which may be luck |
| Permissions | the agreement (`hands`) | written, not switched on |
| Memory of you | FU's memory | **not safe yet**: forgetting still fails some tests |
| Other machines | split and merge (`federate.py`) | written and tested, never used between two homes |
| A way to install it | none | **missing, and the biggest gap** |

## The line between looking and touching

"All settings everywhere" is right for *looking*, and wrong for *touching*. A program that may change anything is what a virus is. So:

1. **It turns only what it was given,** to the values it was given. People add knobs. FU does not.
2. **It measures before and after,** and puts back what did not help.
3. **Security, privacy, accounts, updates and other people's things: never.** It says what it sees, in plain words, and a person decides.
4. **There is no last round.** When something underneath is updated, everything is worth trying again.

The day before, we had measured that the model server does real work more than twice as fast with four questions side by side. Nobody switched it on. That is the best argument for a house that tunes itself: not cleverness, but remembering to.

## The name

**CivOS** is taken in practice: another project has published widely under it. It also promises to run a civilisation, which should worry people. And we had already agreed to hold it back until something was running. Better to name the small thing truthfully. A candidate: **CoHearth**, plain twin *the hearth*: the warm place in one house where the work gets done and people sit down. Many hearths make a village. *Not searched beyond our own records.*

## What is not new

Nearly all of it. Self-hosted home servers, Home Assistant, projects that join spare devices into one home AI, and programs that tune databases by trial have all been here for years. We should borrow from them before writing more. What we would add, if anything, is the household's side of it: the tide, the wall, the nudge, and the rule above.

## Next, in this order

1. **A second machine, with a second person.** It teaches more than any design.
2. An installer that a tired person can use.
3. Forgetting that really forgets.
4. Only then, two homes helping each other.

**H1 [HYP].** FU can be moved to a Linux PC in one day by changing fewer than 100 lines. *Against it:* it takes more, and then the table above flatters us.
