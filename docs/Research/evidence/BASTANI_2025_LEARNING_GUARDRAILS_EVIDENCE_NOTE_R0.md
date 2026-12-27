# Evidence note R0: Bastani et al. (2025), PNAS

**Evidence class:** Direct inspection of publisher-hosted article text on 2026-12-08; not an independent replication or full supplementary-material audit.  
**Primary source:** https://www.pnas.org/doi/10.1073/pnas.2422633122  
**Article:** *Generative AI without guardrails can harm learning: Evidence from high school mathematics*. Published June 25, 2025. Publisher notes a correction dated August 20, 2025. The correction was checked against its published one-page text on 2026-12-08: it changes Osbert Bastani's affiliation only, not the study's reported results. Supplementary appendices have **not** been independently evaluated here.

## Design directly reported by the article

- Classroom-randomized trial in a Turkish high school, Fall 2023–24, approximately 1,000 students, four 90-minute sessions and approximately 50 classes across grades 9–11.
- Three conditions: conventional study resources; GPT-4-based standard-answer interface (GPT Base); and teacher-informed hint-oriented interface (GPT Tutor).
- Outcomes: AI-assisted practice followed by an unassisted exam. Grading used independent graders; authors report preregistration and classroom-clustered standard errors.
- The hint-oriented tutor also had teacher-provided correct solutions and known errors. Consequently the contrast is **not solely** 'hints versus direct answers'; content reliability and teacher labor differ.

## Results reported by authors, not generalized beyond this study

| Outcome | GPT Base versus control | GPT Tutor versus control |
| --- | --- | --- |
| Assisted practice | +0.137 normalized score points; authors report +48% relative to control | +0.361 points; +127% relative |
| Subsequent unassisted exam | -0.054 normalized points; -17% relative, reported statistically significant | -0.004 points; statistically indistinguishable from control |

Authors report that perceived learning was more optimistic than measured unaided performance, and propose answer-copying or reduced active engagement as the principal mechanism. These are **authors' interpretations**, not established universal causal mechanisms.

## Implications for a CoCivium challenge bench

1. **Never use assisted task completion as the sole benefit measure.** Include unaided delayed performance and transfer.
2. Compare a conventional assistant, a permissioned recoverable assistant, and a safeguarded explanation/hint design; do not assume the latter preserves learning without testing.
3. Report the human cost of curating verified examples, hints and corrections. The safeguarded condition in the source was labor-intensive.
4. Separate user confidence from actual comprehension and from independently graded outcomes.
5. Distinguish the high-school mathematics context from adult research, long-term collaboration and multiagent autonomy. Transfer is a hypothesis, not a finding.
6. The published correction is affiliation-only; still inspect supplementary analysis and statistical specifications before formal quantitative reuse.

## Outstanding evidence

The other three suggested works remain **unreviewed in full** for this branch. The PNAS correction was checked and concerns Osbert Bastani's affiliation only; the appendices remain unchecked. Correction DOI: https://doi.org/10.1073/pnas.2518204122 ; accessible one-page full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC12403119/pdf/ . No CoCivium experiment, participant study, or verified benefit has been conducted as a result of this note.
