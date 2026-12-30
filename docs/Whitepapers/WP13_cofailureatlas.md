# CoFailureAtlas

## One atlas for the ways people, AIs and mixed teams go wrong

rick Ballard, CoSteward the least, CoCivium (github.com/CoCivium). WP13, placeholder R0, 30 December 2026.

> **DRAFT PLACEHOLDER. Not a finished paper.** It records a title, a claim and a way to test it, so that the idea can be found, questioned and improved. No study has been run, and the prior work below has not yet been checked. Please do not cite it as a result.

---

**Contribution statement.** The idea and direction come from rick Ballard and CoCivium's working notes. AI systems helped draft this page for his revision; contributing models are credited generically. Credit stays open to all contributors, past and future.

---

## How to assess this paper

This framework is offered beside, not in place of, any university's or journal's criteria. It is open: anyone may use it, adapt it or reject it. It asks six questions. A reviewer may score each 0 (absent), 1 (partial) or 2 (met), with one sentence of reasons. The scores are for discussion, not a pass mark.

1. **Originality relative to the named prior work.** Does the paper name the strongest existing work on its question and say plainly what it adds? A new name for an old idea earns nothing.
2. **Falsifiability.** Does every hypothesis state what observation would count against it, and how someone could make that observation?
3. **Evidence actually presented.** What evidence does the paper itself contain, as distinct from evidence it proposes to gather? A study design is not a result.
4. **Honest labelling.** Is each claim labelled by status ([EST] established in the cited literature, [HYP] a hypothesis with a stated falsifier and test, [INT] an interpretation or way of reading, [SPEC] speculation with no test yet), and does each label match the support given?
5. **Usefulness to others.** Could another researcher use a method, distinction, test or design from this paper without adopting its vocabulary?
6. **Contribution transparency in AI-assisted work.** Does the paper say who or what contributed the ideas, the drafting, the sources and the checking? Can a reader tell where the human contribution lies?

A placeholder should score low on criterion 3 and is not ready to be scored on criterion 1.

---

## Abstract (planned)

Lists of human biases, AI errors and engineering failures sit in separate fields. This paper will propose one atlas with the same five fields for every failure: signature, example, detector, prevention and recovery. It will be seeded with dated failures from CoCivium's own build, among them logs that said "done" when no file existed, an AI crediting the steward with a reading that had not happened, one model grading itself, a small model inventing system states, and a health check that said "ok" while the model server was down.

## The claim to test

- **Claim.** [HYP] A team that uses the atlas's detectors finds planted failures sooner than a matched team using a general checklist.
- **What would count against it.** No difference in time to detection, or more false alarms than the time saved is worth.
- **A first test.** Plant known failures in matched projects; blind the teams; measure time to detection and false alarms.

## Prior work to read first

To be found, read and cited properly before drafting. This list comes from working notes and is **not a reference list**.

- The AI Incident Database
- MAST, a taxonomy of multi-agent failures (Cemri and colleagues, 2025)
- Failure mode and effects analysis (FMEA) and STPA
- Catalogues of human cognitive bias

## Open questions

1. Which failures appear only in mixed teams?
2. When does adding a check cost more than the failure it prevents?
3. How do you record a failure without shaming whoever made it?
4. Do agents that read the atlas avoid the failures, or learn to hide them?

## What must happen before this becomes a paper

1. Read and verify the prior work, then say plainly what is new, if anything.
2. Have the test design reviewed by someone who did not write it.
3. Run it, or say clearly that it has not been run.
4. Get a review from a model of a different lineage and from a human who knows the field.

**Source notes:** COREGROUP item 16(c); docs/Patterns/COLOOP_PATTERNS_R0.md; master list 136, 146 and 156.

**Licence:** CC BY 4.0. Corrections welcome as issues at github.com/CoCivium/CoCivium.
