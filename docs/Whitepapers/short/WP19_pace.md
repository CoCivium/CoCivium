# Pace

## How many helpers can one person keep up with?

rick Ballard, CoSteward the least, CoCivium. WP19, short paper R1, 31 December 2026. **Short paper with a worked model and two forecasts.**

*Not peer-reviewed. [How to assess it](../HOW_TO_ASSESS.md). Labels: [EST] found in the cited work, [HYP] could be wrong and says how, [INT] our reading, [SPEC] a guess.*

---

## In plain words

If a person has to check each piece of work, adding helpers soon stops helping. There is a simple rule for where. **Divide the time it takes to make a piece by the time it takes to check it, and add one.** Past that number of helpers, little more gets finished, and everything waits longer. The arithmetic is old. Using it to decide how many AI agents to start is less common than it should be. We would be wrong if checked output kept rising in step with the number of helpers while the checking stayed as good.

## What is already known

- **The slowest step sets the pace.** Amdahl (1967) showed it for computers. Queueing theory gives the exact form for several machines and one repairer, a problem studied since the 1950s [EST].
- **It seems to be happening.** One analysis of more than 10,000 developers found 98% more changes merged in teams using AI heavily, and review time up 91% (Faros AI, 2025, as reported) [EST as reported].
- **Tired checking is worse than less checking.** Turan (2026) argues, from a simulation, that asking a person too often can make a system less safe [EST for the argument].

## The arithmetic

Suppose a helper needs 60 minutes to make a piece, and a person needs 6 minutes to check it. The bend comes at (60 + 6) / 6 = **11 helpers**.

| Helpers | Checked pieces an hour | If nothing ever queued | Minutes each piece waits | The person is busy |
|---|---|---|---|---|
| 1 | 0.9 | 0.9 | 0 | 9% |
| 5 | 4.4 | 4.5 | 3 | 44% |
| 8 | 6.6 | 7.3 | 7 | 66% |
| **11** | **8.4** | **10.0** | **13** | **84%** |
| 20 | 10.0 | 18.2 | 54 | 100% |
| 30 | 10.0 | 27.3 | 114 | 100% |

Going from 11 helpers to 30 adds 1.6 pieces an hour. It costs the person every free minute of the day.

**If checking takes 15 minutes, the bend is at 5.** This is the point most often missed. Better helpers make longer, subtler work, which takes longer to check, so *improving* the helpers can lower the number a person can keep up with.

The table is exact for the model behind it ([program](../evidence/short/pace_model.py)): one checker, first come first served, times that vary randomly around their average. Real people also slow down, skip and get bored. So these are the *best* numbers to hope for.

## Two forecasts, scored

A pace is a promise, and promises should be scored. FU now says how long each stage will take before it starts. Its first two:

| Stage | Jobs | Forecast | Took | Off by |
|---|---|---|---|---|
| Does the book already answer this? | 4,242 | 64 min | 76 min | 1.2 times |
| Suggest clearer sentences | 101 | 13 min | 72 min | 5.3 times |

The second is a poor forecast, for two reasons. Writing takes longer than voting, and the forecast had learned only from voting. Then one impossible question blocked the queue for about a quarter of an hour. Two forecasts are not a record, and we will publish the rest.

## What this paper adds [INT]

One habit: **work out the bend before starting the helpers**, and write the forecast down. Then there are three ways to move the bend.

1. **Make checking quicker,** not making. Shorter pieces, clear claims, the evidence beside each one.
2. **Let some work go unchecked,** if it can be undone (see [WP15](WP15_who-leads-when-everyone-leads.md)).
3. **Protect the delays that do good.** Sleeping on it, a second signature, a slow release. A pause before something that cannot be undone is part of the work.

## What would prove us wrong

**H1 [HYP].** With a person checking every piece, checked output levels off near the bend.

*Against it:* output keeps rising in proportion well beyond it, and planted mistakes are caught at the same rate.

*A test somebody could run.* Start 2, 5, 11 and 20 helpers on matched tasks. Plant one mistake in every ten pieces. Measure output, waiting, and mistakes caught.

## Limits

- The model has one checker and one kind of work.
- It leaves out the cost of switching between unlike pieces, which is large for people.
- If machines can check machines well, the bend moves. Whether they can is the subject of [WP21](WP21_three-minds-or-one.md), and our own small result there is a warning.

## What remains

1. Time one person's real checking for two weeks, with consent, and put those numbers in the table.
2. Score FU's next fifty forecasts, and publish how far off they are.
3. Run the test above.

**What if?** (1) What if the right number of helpers for most people is three? (2) What if we should choose a team by how well it can wait?

## Sources

- Amdahl, G. M. (1967). Validity of the single processor approach to achieving large scale computing capabilities. *AFIPS Conference Proceedings*, 30, 483–485.
- Turan, E. (2026). Oversight has a capacity: calibrating agent guards to a subjective, fatiguing human. arXiv:2606.08919.
- Dubach, P. (2026). 93% of developers use AI coding tools. Productivity hasn't moved. philippdubach.com (source for the Faros AI figures).
- The machine-repair model and mean-value analysis are in any textbook on queueing.
- Earlier notes: [Human time is not synth time](../../Concepts/HUMAN_TIME_AND_SYNTH_TIME_R0.md).

*Amdahl is cited from general knowledge and must be reread.*

## Who made it

The idea and direction are rick Ballard's. AI systems searched, drafted and ran what was run, and he revises it after. [Nobody types alone any more](../../Credits/WHO_MADE_THIS_R0.md). CC BY 4.0. Corrections are welcome: [open an issue](https://github.com/CoCivium/CoCivium/issues/new).
