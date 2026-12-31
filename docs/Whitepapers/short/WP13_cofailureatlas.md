# CoFailureAtlas

## What our own failures looked like, and what noticed them

rick Ballard, CoSteward the least, CoCivium. WP13, short paper R1, 31 December 2026. **Short paper with a small case series.**

*Not peer-reviewed. [How to assess it](../HOW_TO_ASSESS.md). Labels: [EST] found in the cited work, [HYP] could be wrong and says how, [INT] our reading, [SPEC] a guess.*

---

## In plain words

We build with several AI systems, and things go wrong. We wrote down twelve failures from six days in December 2026 and asked one question of each: **what noticed it first?** Where our notes say, it was somebody looking at the actual work, a person or an AI. It was not an alarm. Several times an alarm was watching and said that all was well. Twelve cases from one project prove nothing general. They do suggest a cheap habit: for every alarm, ask what it would look like if the alarm were wrong. We would be wrong if teams that used such a list found planted failures no sooner than teams with an ordinary checklist.

## What is already known

- **Teams of AI agents fail in recurring ways.** MAST is a taxonomy built from traces of seven agent frameworks. It has fourteen failure modes in three groups: specification, agents at cross purposes, and checking or stopping (Cemri et al., 2025) [EST]. It is the strongest work on this question, and anyone starting here should start there.
- **Failures can be shared.** Different language models often give the *same* wrong answer (Kim et al., 2025) [EST]. So a second model is not automatically a second opinion.
- **People stop looking.** Automating the easy parts leaves people the hardest parts, with less practice (Bainbridge, 1983) [EST].

Engineering also has long-standing methods for listing failures in advance, such as failure mode and effects analysis. We did not invent the table.

## What we recorded

| # | December | What happened | It looked like | What noticed first |
|---|---|---|---|---|
| 1 | 27 | Overnight drafts were scored and logged, but never saved: two names differed only by a capital letter | Success | A look for the files |
| 2 | 26, 27 | A retired status bar came back three times, because a repair job still listed it as needed | A bug that would not die | Not recorded |
| 3 | 27 | A command to stop programs by name matched itself, and stopped halfway | A normal stop | Not recorded |
| 4 | 26, 27 | A small model reported work "underway", an operating system we do not use, and a "Latched Mode" that never existed | Confident help | Not recorded |
| 5 | 28 | The model server had stopped. The health page said "ok" | A green light | Not recorded |
| 6 | 30 | A checker asked "is there a fault?" and flagged 49 of 57 untouched passages | Diligence | A look at the results |
| 7 | 30 | Two papers claimed something as new. Others had published it first | Originality | A proper search |
| 8 | 31 | A word-checker read "failed 7 of 20" and "only 7 of 20 passed" as the same number | A passed test | Reading by eye |
| 9 | 31 | A page told visitors "a person wrote this down". A program had | A friendly label | Rereading |
| 10 | 31 | One impossible question blocked the whole queue. The health light stayed green, because the queue file kept being touched | A green light | Reading the ledger |
| 11 | 31 | An AI wrote the time on a note without looking at a clock, three times | An ordinary timestamp | Comparing with the clock |
| 12 | 31 | A book still carried old copies of two papers after the papers were corrected | A complete book | A program comparing every text |

Two patterns stand out [INT].

- **The false green.** In cases 1, 5, 8 and 10, a check existed, ran, and passed. It measured something *near* the thing that mattered: that a log line was written, that a page answered, that a number appeared, that a file was fresh.
- **The honest-looking invention.** In cases 4, 9 and 11, a sentence had the *form* of a fact. Nothing about it looked doubtful, and that was the danger.

Case 12 is the encouraging one. It is the only one that a program found, and the program was not an alarm. It was a slow comparison of everything with everything, made because a person asked for a full review.

## What this paper adds

Not a new taxonomy. It adds one column, **what noticed first**, and one question to ask of any alarm:

> *If the thing I care about broke, but the thing I measure did not, would I know?*

## What would prove us wrong

**H1 [HYP].** Teams given the "what noticed first" question find planted failures sooner than teams given a general checklist of the same length.

*Against it:* no difference in time, or enough false alarms to cost more than the time saved.

*A test somebody could run.* Plant ten known failures, five of them false greens, in copies of one small software project. Give twenty pairs one list or the other. Time them.

## Limits

- Twelve cases, one project, six days.
- We chose the cases, so they are the memorable ones. The failures nobody noticed are missing, and they are the ones that matter most.
- An AI that took part in several of these failures also sorted them. Nobody checked its sorting.
- Case 7 involved this series of papers. It could happen again, here.

## What remains

1. A second person sorts the twelve cases without seeing our answers.
2. Every new failure gets a row on the day it happens, including who or what missed it.
3. Our cases are mapped to MAST, to see which ones it already covers. Our guess is most.
4. Then the planted-failure test.

**What if?** (1) What if the best measure of a team is how quickly it finds its own false greens? (2) What if every alarm should be broken on purpose, once a month, to see who notices?

## Sources

- Bainbridge, L. (1983). Ironies of automation. *Automatica*, 19(6), 775–779.
- Cemri, M., Pan, M. Z., Yang, S. et al. (2025). Why do multi-agent LLM systems fail? *NeurIPS 2025, Datasets and Benchmarks*. arXiv:2503.13657.
- Kim, E. M., Garg, A., Peng, K. and Garg, N. (2025). Correlated errors in large language models. *ICML 2025*, PMLR 267, 30038–30066.
- Our own records: [loop patterns](../../Patterns/COLOOP_PATTERNS_R0.md) and the [master list](../../Handoffs/MASTER_LIST_R0.md), items 146, 193 and 224.

*The first three were read as abstracts, not in full.*

## Who made it

The idea and direction are rick Ballard's. AI systems searched, drafted and ran what was run, and he revises it after. [Nobody types alone any more](../../Credits/WHO_MADE_THIS_R0.md). CC BY 4.0. Corrections are welcome: [open an issue](https://github.com/CoCivium/CoCivium/issues/new).
