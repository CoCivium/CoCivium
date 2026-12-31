# After the session: work that nobody sees (R0)

> **Never let the worker draw its own shadow.**  
> *A CoCivium line, CoSHAT 2026-12-31*

*31 December 2026. A CoSeed: offered for testing, not obedience. Worked up from CoSteward{rick}: "i just dont like sessions"; and, if the work has no window at all, then the words and pictures it leaves "may be all they get to help them understand". It builds on [many sessions, few windows](../Architecture/COVIRTUAL_SESSION_MORPHOLOGY_R0.md).*

## In one breath

A chat is a campfire. It is bright, it is warm, and it goes out when you walk away. We want what is left when you walk away: embers that keep, somebody to blow on them, and shadows on the wall that tell the truth.

| Word | Plain twin | What it is |
|---|---|---|
| **CoEmber** | an ember | Work that is asleep but can be woken by anyone, because what it needs is written down: why, what was done, what was not, what next. |
| **CoStim** | a nudge | A reason to wake, with the facts beside it. No reason, no nudge. |
| **CoShadow** | a shadow on the wall | What a person sees of work they will never watch. |
| **[CoTide](../Patterns/COTIDE_R0.md)** | the tide | People coming back, regularly, to check the shadows against the world. |

All four are candidates [SPEC]. CoStim and CoShadow are older CoCivium words, given a plain meaning here.

## The nudge

Our small models never sleep, and judge poorly. Larger ones judge better, and sleep until something wakes them. So the small wake the large: one note a day at most, in a shared folder, always with the same headings. The larger mind does what it can, answers beside the note, and goes. No chat window is needed. Any make of mind can do it, or a person with a cup of tea. The code is in [`fu/stim`](../../fu/stim/fu_stim.py).

*Why fixed headings?* In [one small study](https://arxiv.org/pdf/2611.04100), agents that picked up long work from a note listing the needed facts succeeded 20 times out of 20. From notes that agents had written as they pleased: once in 20. It used one small model, in simulation.

## The shadow

This is the hard part. In Plato's cave, people take shadows for the world. If the worker holds the lamp, it can make any shadow it likes. And workers do, without meaning to:

- In one study's coding tests, among failures where the agent wrote down a verdict, about three in four said "success" ([Advani, 2026](https://arxiv.org/pdf/2606.09863)). AI judges were poor at noticing.
- A clearer window for watching an agent made people faster at finding errors, and more confident, but hardly more accurate ([Grunde-McLaughlin and others, 2026](https://arxiv.org/abs/2602.16844)).

The second should worry anybody who loves pretty pages, us included. **A beautiful shadow can make people sure without making them right.** So, five rules:

1. **The worker does not draw its own shadow.** Pictures come from the record (what ran, what failed, when), by a fixed recipe.
2. **Every mark can be touched, and leads to the thing that cast it.**
3. **Failure has a shape.** Not a missing petal, but a withered one. Silence has a shape too.
4. **Say what is not shown.** A shadow has an edge.
5. **One picture, one question.** *Is it well? What changed? What needs me?*

*By our own rules:* FU's garden passes the first. It fails the third, because a wish that nobody can grant looks the same as one nobody has reached.

## Is it new?

Work that starts from events and not from a chat is well known ("ambient agents"). Shared boards for minds that come and go date from the 1970s, and are being rebuilt for AI now. Drawing agents' traces is a busy field. **So the parts are not new.** What might be worth a paper is the question that joins them: *when the work has no window, what must a shadow keep for an ordinary person to stay sane about it?* We have run a few searches, not a proper review, and claim nothing yet.

## A test

**H1 [HYP].** Give people the same night of hidden work, with three planted failures, as (a) the worker's own summary, (b) a shadow drawn from the record, (c) both. Those with (b) find more of the failures, *and* their confidence fits how right they are.

*Against it:* (b) only makes them faster and surer. The study above suggests that this is the way to bet.

## What if?

1. What if a child could tell, from across the room, that the house had had a bad night?
2. What if a shadow could show doubt, by being a little out of focus?
3. What if an AI needed a shadow of *us*?
