# Who Leads When Everyone Leads?

## Share the lead by asking what can be undone

rick Ballard, CoSteward the least, CoCivium. WP15, short paper R1, 31 December 2026. **Position paper with a test. No result yet.**

*Not peer-reviewed. [How to assess it](../HOW_TO_ASSESS.md). Labels: [EST] found in the cited work, [HYP] could be wrong and says how, [INT] our reading, [SPEC] a guess.*

---

## In plain words

When a person and several AI agents work together, who decides? Asking the person to approve every step sounds safe. After the three-hundredth click, it is not. We propose one dividing line: **agents may lead whatever can be undone, and a person decides whatever cannot.** The person is asked rarely, and so can still think. We would be wrong if this let through more mistakes that cannot be undone than approving every step does.

## What is already known

- **Oversight runs out.** A 2026 paper argues that a tired reviewer has a limited capacity, so a policy that asks more often can be *less* safe, and the safest rate of asking lies below "ask about everything" (Turan, 2026). Its results come from a simulation and not from a study of people, as it says itself. **This is the closest work to ours, and it came first.** [EST for the argument]
- **People lean on machines.** In one experiment with 292 people, those able to adjust an automatic recommendation were *less* likely to step in when it made its largest errors (reported by Capgemini, 2026; we have not traced the study itself).
- **Automation has levels.** The idea that a machine can do more or less of the deciding goes back at least to Sheridan and Verplank (1978) and to Parasuraman, Sheridan and Wickens (2000) [EST].
- **Industry is moving the same way.** A 2026 survey of safety priorities describes platforms that ask for confirmation before consequential actions, and notes that approving every action is already under strain (*Singapore Consensus*, 2026) [EST].

## What this paper adds [INT]

The closest paper sends an action to a person when its *risk score* passes a threshold. We found no separate rule in it for whether the action can be undone. A risk score has to be estimated, often by another AI. We sort by *undoing*, which can often simply be tried.

| | Who leads | Example | The proof |
|---|---|---|---|
| **Undone in a moment** | An agent, alone | A draft, a test, a change on a branch | The undo is tried, not assumed |
| **Undone with effort** | An agent, who says so at once | A change to a live page | The way back is written beside it |
| **Cannot be undone** | A person, each time, by name | Sending, publishing to a store, paying, deleting, anything about a child | The person has said yes to this very act |

Three details matter more than the table.

1. **"I approve all" does not cover the third row.** A general yes shows trust, but it does not show that the person pictured this particular act. We follow this rule ourselves.
2. **The agent that wants to act does not judge whether the act can be undone.** Another one does, or a test does.
3. **A person who always agrees should be asked a different question.** "What would make this wrong?" cannot be answered with a click.

## What would prove us wrong

**H1 [HYP].** Leading by undoing takes fewer human minutes than approving every step, and lets through no more mistakes that cannot be undone.

*Against it:* more such mistakes get through, or people click just as blindly on the few questions left.

*A test somebody could run.* Two matched sets of small projects, one under each rule. In each, ten bad proposals are planted, three of which cannot be undone. Count the minutes, the bad proposals caught, and how long each approval took.

## Limits

- Nothing has been measured. Our own use of the rule is one project and one very trusting person.
- "Can be undone" is slippery. A public mistake can be deleted and still have been read. An unkind sentence cannot be unsent.
- Small steps that can each be undone may add up to something that cannot. The rule needs a person to look at the sum, on a schedule.

## What remains

1. Compare the two dividing lines directly, in Turan's own simulation: a risk threshold, against "can it be undone?". If undoing does no better, say so and drop it.
2. Count one month of our own decisions by row.
3. Run the planted-proposal test, with people from outside the project.

**What if?** (1) What if the true measure of a leader is how much they can safely hand back? (2) What if every tool had to show its undo button before its start button?

## Sources

- Turan, E. (2026). Oversight has a capacity: calibrating agent guards to a subjective, fatiguing human. arXiv:2606.08919.
- *The 2026 Singapore Consensus on Global AI Safety Research Priorities* (2026). arXiv:2608.14611.
- Capgemini (2026). Human in the loop, or human clicks approve? capgemini.com/insights.
- Parasuraman, R., Sheridan, T. B. and Wickens, C. D. (2000). A model for types and levels of human interaction with automation. *IEEE Transactions on Systems, Man, and Cybernetics A*, 30(3), 286–297.
- Sheridan, T. B. and Verplank, W. L. (1978). *Human and computer control of undersea teleoperators*. MIT Man-Machine Systems Laboratory.

*The first three were read in part on 31 December 2026. The last two are cited from general knowledge and must be reread.*

## Who made it

The idea and direction are rick Ballard's. AI systems searched, drafted and ran what was run, and he revises it after. [Nobody types alone any more](../../Credits/WHO_MADE_THIS_R0.md). CC BY 4.0. Corrections are welcome: [open an issue](https://github.com/CoCivium/CoCivium/issues/new).
