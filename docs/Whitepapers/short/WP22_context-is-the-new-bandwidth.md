# Context Is the New Bandwidth

## Give a mind everything, or an index first? The one that knew less also bluffed less.

rick Ballard, CoSteward the least, CoCivium. WP22, short paper R1, 31 December 2026. **Short paper with a result partly against us.**

*Not peer-reviewed. [How to assess it](../HOW_TO_ASSESS.md). Labels: [EST] found in the cited work, [HYP] could be wrong and says how, [INT] our reading, [SPEC] a guess.*

---

## In plain words

In December 2026 we handed an AI 86 megabytes of our own work, and most of it could not be read. So we came to think that an index should go first, with the pages fetched as needed. We tested the idea on a made-up register of 40 lighthouses. We had claimed that the index would give more right answers. **It gave fewer: 41%, against 79% for the whole text. Our claim fails.** But look at *how* each way went wrong. With the whole text in front of them, the models gave **50 wrong answers and never once said "I don't know".** With the index, they gave **5 wrong answers, and said "not found" 137 times.** So the choice is not simply about size. It is about whether you would rather be told more, or bluffed less. We would be wrong if other models, given a whole text, admitted gaps as often as they do with an index.

## What is already known

- **More text can make a model worse, even when it finds the right passage.** In one study, length alone cut accuracy by 24% on one set of tasks (Du et al., 2025) [EST]. Tests of eighteen models found that results change with length even on simple tasks, and more so when similar items compete (Hong, Troynikov and Huber, 2025) [EST].
- **Position matters.** Models use the beginning and the end of a long text better than its middle (Liu et al., 2024) [EST].
- **Even so, giving everything can win.** In a 2026 comparison, long texts beat retrieval, 73% to 65%, at 26 times the cost per question (Hamilton et al., 2026, as reported) [EST as reported].

Our result agrees with that last one. Had we read it first, we would have expected to lose.

## What we found

*[Rules fixed and made public before the first answer](../evidence/short/PROTOCOL_20261231.md). [Program](../evidence/short/three_tests.py). [Answers](../evidence/short/public_answers.json).*

The register is about 10,800 words, invented by a program, so no model had met it before. Three open models each answered 80 questions in two ways.

| 240 answers each | Right | Wrong, and sure of it | "Not found" | Words read |
|---|---|---|---|---|
| **Whole text** | 190 (79%) | **50** | **0** | 10,847 |
| **Index first** | 98 (41%) | **5** | **137** | 805 |

**When the index led to the right page, the answer was nearly always right: 98 times in 102.** The trouble was getting there. It failed in two ways.

- **The index did not mention it.** Half of our questions asked about a detail that the index left out. As we had predicted, the index way failed on almost all of them (8% right).
- **The reader did not look.** On questions that *named* the lighthouse, Gemma opened the right page 40 times in 40, and Phi 36 in 40. Qwen opened it only 17 times in 40. In the cases we looked at, it opened nothing at all and said "not found". With the whole text, Qwen was perfect, 80 out of 80.

So for two of the three models, on named questions, the index way was *better* than the whole text (Gemma 100% against 65%, Phi 80% against 62%). For the third it was much worse.

*The counts of "wrong" and "not found", and the reading of Qwen's behaviour, were made after we had seen the results. Treat them as a lead, not a finding.*

## What this paper adds [INT]

Four rules of thumb for sending work to a mind.

1. **If it fits comfortably, send it all,** and ask for the place in the text beside each answer. That is the only guard you will have against bluffing.
2. **If it does not fit, send an index that says what it leaves out.** "This index lists dates and colours only" would have told our models to look further.
3. **Tell the reader to open the page before giving up.**
4. **Know your reader.** The best model for one way was the worst for the other.

## What would prove us wrong

**H1, new, from this result [HYP].** Models given a whole text admit "not found" less often, and bluff more often, than the same models given an index and a few pages, on questions where they fail.

*Against it:* no such difference, on a new register, with rules fixed first.

## Limits

- One invented register, with entries that are alike by design. Real documents have more signposts.
- Three small models. Phi's limit is about 16,000 tokens, and the register came close to it, so some of its text may have been cut without warning. That may explain part of its result.
- Every question had an answer in the text. We did not test questions with no answer at all, and we should.
- We asked for one short answer each time, not for judgement.

## What remains

1. Run H1 on a fresh register, with questions that have no answer mixed in.
2. Test an index that says what it leaves out.
3. Try it on one of our own books, with planted contradictions.

**What if?** (1) What if the most useful thing an AI can tell you is which page it did not open? (2) What if people are the same: surest when they have been handed everything?

## Sources

- Du, Y. et al. (2025). Context length alone hurts LLM performance despite perfect retrieval. arXiv:2510.05381.
- Hamilton et al. (2026). The token tax of epistemic accuracy. arXiv:2606.20898. (Read about, in a December 2026 summary; not opened.)
- Hong, K., Troynikov, A. and Huber, J. (2025). Context rot. Chroma Research.
- Liu, N. F. et al. (2024). Lost in the middle: how language models use long contexts. *Transactions of the ACL*, 12.

*Read as abstracts or summaries on 31 December 2026, not in full.*

## Who made it

The idea and direction are rick Ballard's. AI systems searched, drafted and ran what was run, on one home computer, and he revises it after. [Nobody types alone any more](../../Credits/WHO_MADE_THIS_R0.md). CC BY 4.0. Corrections are welcome: [open an issue](https://github.com/CoCivium/CoCivium/issues/new).
