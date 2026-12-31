# Three Minds, or One?

## We expected a mixed panel of AIs to beat one AI asked three times. It lost.

rick Ballard, CoSteward the least, CoCivium. WP21, short paper R1, 31 December 2026. **Short paper with a result against us.**

*Not peer-reviewed. [How to assess it](../HOW_TO_ASSESS.md). Labels: [EST] found in the cited work, [HYP] could be wrong and says how, [INT] our reading, [SPEC] a guess.*

---

## In plain words

CoCivium advises people to ask several different minds, and not one mind several times. It sounds wise, so we tested it. Three different AI models voted on 115 questions with known answers. **The mixed panel got 73% right. The best single model, asked three times, got 83%.** The panel's mistakes *were* more varied. It lost because two weaker members can outvote a stronger one. So our advice needs a condition: a mixed panel protects you when you do **not** know which mind to trust, or when no one mind is clearly better. It is no substitute for finding out. We would be glad to be shown a case where the panel wins fairly.

## What is already known

- **AI models share their mistakes.** Across more than 350 language models, two that are both wrong agree on the same wrong answer far more often than chance would allow. On one leaderboard it was 60% of the time. Better models share *more* (Kim et al., 2025) [EST].
- **Panels of AIs are smaller than they look.** On 1,404 papers sent to conferences, eight models from different families scored about as well as 2.4 to 3 human reviewers. Their errors were two to four times more alike than people's. After the models had discussed a paper, two different families agreed in their errors about as much as one model asked twice (Wei et al., 2026) [EST]. **This is the strongest work on our question. It came out this month, and is far larger than ours.**
- **People are different from each other** in ways that help a crowd, as long as they answer before hearing one another (Lorenz et al., 2011) [EST].

## What we found

*[Rules fixed and made public before the first answer](../evidence/short/PROTOCOL_20261231.md). [Program](../evidence/short/three_tests.py). [Answers](../evidence/short/public_answers.json).*

| Who answered | Right, of 115 |
|---|---|
| Qwen3 14B, once | 81.7% |
| **Qwen3 14B, three times, majority** | **82.6%** |
| Phi4 14B, three times | 75.7% |
| Gemma3 12B, three times | 53.9% |
| *Average of the three models* | *70.7%* |
| **All three once, majority** | **73.0%** |

The panel was between 4 and 16 points worse than the best single model (95% interval). **By the rule we had fixed, our claim fails.**

Two details explain it.

- **The panel really was more independent.** When two answers were both wrong, they were the *same* wrong answer 81% of the time within one model (68 of 84), and 65% of the time between models (33 of 51).
- **It rarely mattered.** There was exactly **one** question on which Qwen's majority was wrong while both other models were right. Overall the panel finished eleven questions behind (84 right against 95).

Asking one model three times barely helped either: 82.6% against 81.7%.

## What this means for our advice [INT]

| You know | Do this |
|---|---|
| **One mind is clearly better at this** | Ask it. Use the others to *challenge* it, not to outvote it |
| **They are about equally good** | A mixed panel should help, if their mistakes differ |
| **You do not know who is good** | A mixed panel was a little better than the average member here (73% against 71%). First, though, test them on questions you can check |
| **The answer matters to people** | Ask people, including those it will happen to. Three machines are not a public |

The old version of this paper proposed that every institution ask its own people, an AI, and an independent AI, without letting them see each other's answers. We keep the part about people, the part about not peeking, and the rule that the decision stays human. **We withdraw the suggestion that adding AI models is, by itself, a safeguard.**

It also counts, a little, against a claim in one of our longer papers: that independence, and not number, is what drives the gain ([WP10](../WP10_coscience.md), H2).

## What would prove this wrong

**H1, revised [HYP].** A mixed panel beats its best member only when the members are close in ability and differ in their mistakes.

*Against it:* a panel that beats a clearly better member, on questions fixed in advance, twice.

## Limits

- 115 questions, most about small faults planted in our own books. Three small models. One afternoon's worth of asking.
- We already knew that Qwen was the best of the three on one type of question here (32 of the 115). That tilts the comparison towards it.
- Majority voting is a blunt rule. Weighing each voice by its record might rescue the panel, and we did not try it.
- Two of the 1,035 answers were unreadable and counted as wrong. Both were Qwen's.

## What remains

1. The same test with three models of *similar* skill.
2. A panel weighted by each member's record on earlier questions.
3. A panel with people in it. That is the case we care about most, and we have no data on it at all.

**What if?** (1) What if the best use of a second mind is to ask, "what would make the first one wrong?" (2) What if a parliament of machines is still only one voter?

## Sources

- Kim, E. M., Garg, A., Peng, K. and Garg, N. (2025). Correlated errors in large language models. *ICML 2025*, PMLR 267, 30038–30066.
- Lorenz, J., Rauhut, H., Schweitzer, F. and Helbing, D. (2011). How social influence can undermine the wisdom of crowd effect. *PNAS*, 108(22), 9020–9025.
- Wei, Y., Ruan, S., Mueller, J., Jiang, L. and Lan, Q. (2026). Second opinions or echoes? Measuring shared errors across LLM peer review stages. arXiv:2612.05742.

*Read as abstracts or summaries on 31 December 2026, not in full.*

## Who made it

The idea and direction are rick Ballard's. AI systems searched, drafted and ran what was run, on one home computer, and he revises it after. [Nobody types alone any more](../../Credits/WHO_MADE_THIS_R0.md). CC BY 4.0. Corrections are welcome: [open an issue](https://github.com/CoCivium/CoCivium/issues/new).
