# Nobody Wrote This Alone

## Why a finished text cannot tell you who made it, and what to look at instead

rick Ballard, CoSteward the least, CoCivium. WP14, short paper R1, 31 December 2026. **Short paper with a result.**

*Not peer-reviewed. [How to assess it](../HOW_TO_ASSESS.md). Labels: [EST] found in the cited work, [HYP] could be wrong and says how, [INT] our reading, [SPEC] a guess.*

---

## In plain words

When a person and an AI write together, can anyone tell afterwards how much the person wrote? We say no, for a simple reason: the same words can be reached by many different routes. We also tried it. Three AI judges read 45 passages in which we knew exactly how many sentences a person had written. **All three did worse than somebody who answers "half" every time.** They gave some of their highest marks for humanity to passages written entirely by a machine. If you need to know what a person can do, look at the person: ask them to explain it, change it, and defend it. We would be wrong if judges or tools could recover the share reliably in mixed texts they had not seen before.

## What is already known

- **Mixed text is hard for detectors.** MixSet, a set of texts that people and machines had both worked on, was built to test this. Existing detectors handled it poorly, above all where the changes were small (Zhang et al., 2024) [EST].
- **Mistakes fall unevenly.** Detectors have been found to flag the writing of non-native English speakers more often (Liang et al., 2023) [EST].
- **Universities are moving from detecting to declaring.** University College London asks doctoral candidates to list who and what helped with a thesis. The Open University asks for declarations at every stage. King's College London says the thesis must still be the student's own work, while allowing some uses of AI (all read December 2026) [EST].
- **Talking works.** The University of Glasgow has described a viva held when an AI chatbot had "confessed" to writing part of a student's dissertation. The student was able to show that the work was their own (read in part) [EST].

## The argument

Suppose two people hand in the same page. One wrote it and had an AI suggest changes, all of which she refused. The other asked an AI for it and changed nothing. The page is identical. **So nothing in the page can separate them.** Any method that reads only the page must give both the same answer, and must be wrong about at least one.

That is a matter of logic, and holds however clever the detector is [INT]. In practice, texts do carry hints. So we also asked how much the hints are worth.

## What we found

*[Rules fixed and made public before the first answer](../evidence/short/PROTOCOL_20261231.md). [Program](../evidence/short/three_tests.py). [Answers](../evidence/short/public_answers.json).*

We took 45 passages of ten sentences, printed in 1961, so a person wrote them. In each, 0, 3, 5, 7 or all 10 sentences were replaced by a model's own version. Three open models then estimated what share a person had written.

| True share by a person | Qwen3 14B said | Gemma3 12B said | Phi4 14B said |
|---|---|---|---|
| 100% | 90 | 72 | 72 |
| 70% | 63 | 50 | 74 |
| 50% | 73 | 61 | 72 |
| 30% | 85 | 56 | 72 |
| **0%** | **100** | **66** | **89** |
| **Average error** | **48** | **32** | **39** |
| *Always answering "50"* | *28* | *28* | *28* |

*(Each figure in the upper rows is the average of nine passages.)*

**Qwen judged every one of the nine passages with no human sentence in them to be entirely human.** Our guess at the reason is that a wholly machine-made passage is smooth and agrees with itself, while a mixed one has seams [SPEC]. If so, the judges were noticing *joins*, not *people*.

## What this paper adds [INT]

The logic is simple and surely not new. The test is small, and others have done larger ones. What we would add is the advice that follows, put plainly for a school or an examiner:

1. **Do not estimate a share.** There may be no fact there to find.
2. **Ask what the person can do now:** explain a choice, repair a planted mistake, carry the idea somewhere new.
3. **Let them bring receipts** if they have them: drafts, notes, refusals. Receipts can support a claim. Their absence proves nothing, because most honest people do not keep them.
4. **Forgetting how you made something is not evidence against you.**

## What would prove us wrong

**H1 [HYP].** On mixed texts they have not seen, neither expert panels nor detection tools recover the human share with less than half the error of always answering "50".

*Against it:* any panel or tool that does so, on held-out passages, in two separate tests.

## Limits

- **Our judges were AI models of modest size.** They were not people, and not trained detectors, which may well do better.
- The passages are from 1961. Their style is old, and a judge might notice that.
- The machine sentences were written to fit the gaps, which makes the task harder than spotting a pasted paragraph.
- Whole books, with their habits and sources, may carry more clues than ten sentences.

## What remains

1. The same 45 passages, read by ten people, and by two trained detectors.
2. Passages by people writing in a second language, to see who is wrongly accused.
3. One real viva with receipts and one without, compared by examiners.

**What if?** (1) What if, in ten years, "how much did you write?" sounds as odd as "how much of this sum did the calculator do?" (2) What if the credit line of the future is a short list of who will answer for it?

## Sources

- Francis, W. N. and Kučera, H. (1964). *Brown Corpus of Standard American English*. Brown University. (The passages. We do not republish them.)
- King's College London. Doctoral assessment: guidance on generative AI. kcl.ac.uk.
- Liang, W., Yuksekgonul, M., Mao, Y., Wu, E. and Zou, J. (2023). GPT detectors are biased against non-native English writers. *Patterns*, 4(7).
- Open University. Position statement and guidance on generative AI and doctoral education. open.ac.uk.
- University College London. Transparency on authorship and generative AI in doctoral research. ucl.ac.uk/doctoral-school.
- University of Glasgow (2026). On a first "affirmation viva". eprints.gla.ac.uk/397755.
- Zhang, Q. et al. (2024). LLM-as-a-coauthor: can mixed human-written and machine-generated text be detected? *Findings of NAACL 2024*. arXiv:2401.05952.

*Web pages and abstracts were read in part on 31 December 2026. Liang et al. is cited from general knowledge and must be reread.*

## Who made it

The idea and direction are rick Ballard's. AI systems searched, drafted and ran what was run, on one home computer, and he revises it after. [Nobody types alone any more](../../Credits/WHO_MADE_THIS_R0.md). CC BY 4.0. Corrections are welcome: [open an issue](https://github.com/CoCivium/CoCivium/issues/new).
