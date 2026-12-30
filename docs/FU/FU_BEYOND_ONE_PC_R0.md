# FU beyond one PC (R0)

*30 December 2026. From rick Ballard's questions this afternoon. Drafted by Claude. Everything under "Measured" was run today on one home PC with one graphics card. The rest is design.*

## The short answer

FU still runs on **one** computer. Before adding a second, we found that the first was mostly waiting. The code can now use the idle part, and the code for sharing work between computers is written and tested. What is missing is a second computer that stays awake.

## Measured

**1. Asking more at once did nothing, because the model server had one counter open.** The answers were tiny sums, so this measures the queue and not the thinking.

| Questions sent at once | One counter (as we had it) | Eight counters, smaller workspace |
|---|---|---|
| 1 | 172 answers a minute | 421 |
| 4 | 200 | 950 |
| 8 | 194 | **1,230** |
| 16 | 196 | 971 |
| 32 | not run | 854 |

No wrong answers and no failures at any step. We did not break it: past eight, answers only got slower. The card stayed below 70 °C.

**2. Real work gains less.** Forty real checking jobs (120 answers from three models) took 134 seconds the way we had it, and 55 seconds with four counters. Much of the rest is changing models. The verdict was the same on 39 of the 40.

**3. It stalled once.** With two questions out, answers took about a minute instead of a third of a second. We think another program asked for a different model at that moment, and have not proved it.

**4. The best speed was also the cheapest.** Electricity for the card alone fell from about 11 watt-hours per thousand tiny answers to about 3. Idle hardware is the expensive kind.

## Sharing work between computers

`fu/lane/federate.py` does three things:

- **Split.** Each job goes to one computer, and about one in ten goes to two.
- **Work.** Each computer runs the same lane on its share, and needs no contact with home until it is done.
- **Merge.** Every receipt and file is checked. One altered file, and the whole share is refused. Where two computers did the same job, their answers are compared.

A perfect receipt chain shows that a record is unbroken. It does not show that a computer was honest or well. Doing some work twice is what tests that.

**Which computers?** Only ones whose owner has agreed, and only for jobs with nothing private in them. A storage box can hold copies, but it is not a worker.

## What GitHub gives us, and what it leaves out

rick's remark: GitHub does not enable all that evolution can. True, and it is worth being exact.

| Evolution needs | GitHub | What FU tries |
|---|---|---|
| Copies that differ | Yes: forks and branches | Uses it |
| Memory of descent | Yes: history | Uses it |
| Many variants **alive and tested at once** | Partly: branches mostly wait | Lanes on several computers |
| Selection by results | Partly: tests pass or fail, then a person picks | Panels, planted errors, blind comparisons in both orders |
| **Joining unlike parents** | Only line by line, in text | Join by meaning. First trial below |
| A record of what died, and why | Weak: failed branches get deleted | Parked jobs keep their reasons |
| Members that are not people | Accounts and bots | Continuity records |
| Living without the centre | Copies survive, but issues and reviews stay on one company's servers | Local first; the store keeps its own second record |

**The biggest gap is the joining.** Git can merge two edits to one page. It cannot merge two good ideas.

### First trial: does joining rivals beat polishing alone?

Three models from different families each wrote an opening for all eleven white papers. Then each wrote again in two ways: joining all three drafts, or polishing only its own. The other two models chose between the two results without being told which was which, once in each order.

| Outcome | Of 66 comparisons |
|---|---|
| Judge changed its mind when the order was swapped | **42** |
| Preferred the joined text both times | 15 |
| Preferred the polished text both times | 9 |

**Verdict: not shown.** Fifteen against nine could easily be luck (about a one in three chance). The larger finding is about the judges: nearly two times in three, they were choosing a position on the page and not a text. **A single AI saying "this version is better" is worth very little.** FU should never pick a winner that way without swapping the order.

Next: harder texts, where the parents differ more, and people as judges. Code: `fu/evolve/cross.py`. Counts: `fu/evolve/first_trial_20261230.json`.

## A budget for thinking (CoBudget)

Four things run out, and money is only one of them:

1. **A person's attention.** The scarcest. Limit: one review a day, everything in it.
2. **Rented AI time.** Runs out without warning. Keep it for judgement, and give the queue to FU.
3. **The card's hours.** Free when the owner is away, zero when they are not.
4. **Electricity.** Small on one PC. Count it anyway.

**Rule:** before adding more workers, check that the ones you have are not waiting.

## FU and the data centres

FU will not beat a data centre at what data centres do. They hold larger models and use their machines more fully. FU can win where they cannot: your files stay home, it works when the line is down, nobody can switch it off or change its price, and you may read every part.

If that ever costs somebody real money, some pushback is likely. Most would be ordinary: price cuts, free tiers, features copied, clauses in contracts. Some might be worse, and none of it needs a villain. We have no evidence that anybody is acting against us now.

| Possible trouble | What helps, starting now |
|---|---|
| A poisoned update or a helpful stranger's bad code | Two readers on every change; updates people can delay and undo; pinned copies |
| A company closes an account or a service | Copies in several places, and a rehearsal of restoring from them |
| A bad node joins and returns junk | Work done twice; refuse whole shares; nothing private leaves home |
| Someone copies the name to fool people | One published list of real addresses; a weekly check of each |
| Flooding with fake issues or praise | Slow down; people before numbers |
| Rumours | Publish our own failures first. It is hard to expose people who already have |
| One steward falls ill or gives up | A second steward. **This is the largest risk today, and no code fixes it** |

FU should defend by being easy to restore, never by striking back.

## Charm

rick suggested a charm offensive, led by CoCivia, perhaps from inside FU. We like the charm more than the offensive. CoCivia can be the voice that FU speaks with: friendly, curious, and always declared as an AI. She does not write to strangers first, never pretends to be a person, and is no kinder to people who might be useful. **The most charming thing FU can do is work, and then say what it got wrong.**

*CC BY 4.0. Corrections welcome.*
