# CoTerm Atlas R0

*A register of CoCivium's CoTerms: established, candidate and possible. Working register, not canon. Compiled 25 December 2026 from CoCivium's own files. Co-steward: rick Ballard.*

## What this is for

CoTerms turn up everywhere: in CoLex and CoIndex relations, the books, the architecture notes, the Meta AI sessions and rick's idea inbox. This atlas lists them in one place so that:

1. the books use each term the same way, with the same plain twin;
2. conflicting meanings are visible rather than silently resolved;
3. every term, including the half-formed ones, carries an open question (an **R&D seed**), so the list itself becomes a field of CoSeeds.

Machine-readable twin: `coterm_atlas_r0.json` (same entries, plus the full long tail and a loop register, so tools and FU can traverse the graph).

## How to read an entry

- **Status.** `core`: used in a CoCivium book manuscript (CoTheoryAll, Rethink, Synth Letters, the verse manuscript, Intelligent Aliens) or a reader-facing public text (docs/Public, the CoTerms Public Pilot glossary, the AI CoSanity Laws essay). `candidate`: defined in CoCivium docs or notes, including public-repo engineering docs and CoLex listings, but not yet used in a book or reader-facing text. `possible`: mentioned or coined once, or forged as a name with a prompt only; meaning unclear.
- **Plain twin.** A few everyday words. Every CoTerm needs one (a rule rick agreed in the Meta AI sessions).
- **Rels.** *loops*: which feedback loops (CoLoop+ rels, listed in the loop register below) it takes part in; *evolves*: what it came from or is moving toward (CoEvo+ rels); *rests on / supports*: its turtles, below and above; *inversion*: its counter-concept. A `?` means the sources do not say, and each `?` is itself an R&D seed.
- **Companion terms** (marked ◦) are non-Co words the books gloss beside CoTerms (IA, Civ2+, HELD, Echo...). They are included because the books depend on them.

## Conventions applied

- **No hyphens in CoTerms.** Co-term becomes CoTerm, Co-Athene becomes CoAthene, Co-owmed becomes CoOwmed. `G_d` keeps its underscore, because the sources insist on it.
- **The "+" suffix.** No source states a formal rule. In use, "+" marks a term together with its open family of relations ("CoTime+", "CoTru+ rels", "CoAll+ expandable compatibility"). The atlas keeps whichever form the books or the public glossary use as canonical (so `CoTime+`, `CoRes+`, `G_dSide+`, but `CoTerm`, `CoAll`) and lists the other form as a variant. Suggested house rule for the books: write the bare form in prose; use "+" only when you mean "this and everything related to it".
- **Census counts are inflated** for about twenty terms that sit in one generated template copied into roughly 25,000 files (for example CoCartesian, CoPalindrome, CoOptiMax, CoMeaning). High counts mean "widely copied", not "widely used".
- **Excluded:** file, script, module and session names, IDs, and anything private (personal names other than rick Ballard, family, contact, financial or health details).

## At a glance

| cluster | core | candidate | possible | long-tail candidate (CoLex-listed, name only) | long-tail possible (name only) |
|---|---|---|---|---|---|
| civic & commons | 27 | 12 | 19 | 17 | 411 |
| mind & synth | 14 | 26 | 16 | 2 | 244 |
| theory & maths | 27 | 16 | 54 | 19 | 249 |
| evolution & change | 0 | 32 | 1 | 12 | 222 |
| language & meaning | 14 | 9 | 13 | 12 | 795 |
| art, myth & play | 5 | 11 | 21 | 9 | 211 |
| economy & value | 1 | 3 | 6 | 20 | 188 |
| ops: proof & custody | 19 | 9 | 2 | 43 | 653 |
| ops: work & flow | 6 | 47 | 13 | 31 | 1173 |
| ops: interfaces & surfaces | 0 | 18 | 3 | 15 | 529 |
| unsorted | 0 | 0 | 0 | 131 | 8124 |
| **total** | **113** | **183** | **148** | **311** | **12799** |

Curated entries: 444 (46 of them companion terms). Long tail: 13110 further Co-words from the CoLex census, the repo token list and the notes, kept as name-only entries (full list in the JSON). Excluded from the long tail: 1546 (1427 file, script, module or session name, 5 possible personal name, 104 code, ID or acronym form, 10 not a Co-term).

## Part 1. Core CoTerms

Used in the books or reader-facing public texts. Keep these consistent across editions.

### Part 1 · civic & commons (27)

#### Challenge cord ◦  ·  `core`

**Plain twin:** anyone affected can stop it and ask why. A way for anyone affected by a synth's role to stop it and ask for an explanation ("a challenge cord for every clerk").

- *Related:* Core Laws, Mercy rule
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: Synth Letters (synth2 BOOK.md); book: verse manuscript (wq BOOK.md); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md
- **R&D seed:** Who pays the cost when a cord is pulled in error?

#### Civ1 ◦  ·  `core`

**Plain twin:** today's civilisation. Today's civilisation, described as running on extraction, walled gardens and invisible memory.

- *Related:* Civ2+, CoScendence
- *Rels:* loops: ? · evolves: -> Civ2 -> Civ2+ (-> Civ3+ mentioned in verse) · rests on: ? · supports: Civ2+ (as its contrast) · inversion: Civ2+
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); book: verse manuscript (wq BOOK.md); Chats_with_MetaAI_in_Whatsapp_261222.md; COSEED_TROVE_R0.md; plus 2 priors note file(s)
- **R&D seed:** Which Civ1 habits are worth keeping, and how would we know?

#### Civ2+ ◦  ·  `core`

**Plain twin:** a hoped-for next civilisation. A proposed successor civilisation built on federation, commons, person-owned memory, receipts and consent gates, in which humans and synths cooperate without force.

- *Variants:* Civ2, Civ2.0, CoCiv2+
- *Related:* Civ1, CoBadLands, CoContract0, CoTheoryCiv2+
- *Rels:* loops: ? · evolves: from Civ1; essay calls Civ2 "a phase in which humans, AIs, institutions co-evolve more deliberately" · rests on: CoContract0; consent gates · supports: CoBadLands; CoTheoryCiv2+ · inversion: Civ1
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); book: verse manuscript (wq BOOK.md); COSEED_TROVE_R0.md; priors: The Problem with CoScendence II (draft); Chats_with_MetaAI_in_Whatsapp_261222.md; CoCivium__EVERGREEN.md; docs/Architecture COSUBSTRATE_FIELD R0; plus 6 priors note file(s)
- ⚠ *Conflict:* Book: a successor of federation, commons and receipts. Essay (CoScendence Part II): a phase of faster deliberate co-evolution. Compatible but one is structural, one temporal; say which you mean.
- **R&D seed:** What is the smallest working Civ2+ institution that could be piloted in one town?

#### CoAg+  ·  `core`

**Plain twin:** short name for CoAgora+. Compact working shorthand and possible app mark for the public CoAgora+ experience.

- *Related:* CoAgora+
- *Rels:* loops: ? · evolves: ? · rests on: CoAgora+ · supports: ? · inversion: ?
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); coterm_tokens_from_repo.txt
- **R&D seed:** Does the short mark help recall, or does it collide with agriculture ("ag")?

#### CoAgora+  ·  `core`

**Plain twin:** a lively public square (working name). A leading working public-facing name for a shared place for news, research, communities, humour, challenges, civic participation and human-plus-AI interaction.

- *Related:* CoCommons+, CoAg+, CoPublic
- *Rels:* loops: ? · evolves: ? · rests on: CoCommons+; CoPublic · supports: CoAg+ · inversion: social-media feed (its stated anti-meaning)
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 22 files)
- **R&D seed:** What would stop CoAgora+ becoming just another engagement feed?

#### CoAll  ·  `core`

**Plain twin:** the whole connected workspace; everything CoCivium links. The wider relational workspace and architecture that connects CoCivium projects, artifacts, terms, modules, receipts, histories and coordination surfaces.

- *Variants:* CoAll+ (open family form); CoALL (caps)
- *Related:* CoCivium, CoRelation, CoFarm, CoStead, CoAllBloom+
- *Rels:* loops: CoPulse+ routing, CoTurtles+ wave · evolves: CoAll -> CoAll+ ("expandable compatibility") · rests on: CoRelation; CoFarm; CoStead · supports: CoCivium; CoAllBloom+; CoAllPulseField+ · inversion: ?
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); book: Intelligent Aliens ch. 4; book: Intelligent Aliens ch. 14; public: AI CoSanity Laws (Substack master); docs/Architecture COSUBSTRATE_FIELD R0; Chats_with_MetaAI_in_Whatsapp_261222.md; cosynthnoetics-surfaceface-coterms R0 json; CoCivium__EVERGREEN.md; docs/Architecture COALL_PULSEFIELD_COTIME R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 13 priors note file(s) (census: 229412 files, CoLex-listed)
- *Note:* Anti-meaning: not a claim to contain all knowledge or one monolithic authority.
- **R&D seed:** Can CoAll be described as a typed graph small enough that a newcomer can draw its top level from memory?

#### CoAthene  ·  `core`

**Plain twin:** schools of the future, spread into our own devices. The future of schools and schools of thought, a federated "school of schools" spread into people's own devices.

- *Variants:* Co-Athene, co-athene, CoAthene+
- *Related:* CoDreamAthene, CoAcademy, CoStarChild+
- *Rels:* loops: ? · evolves: Co-Athene (hyphenated, early) -> CoAthene; federated across devices · rests on: ? · supports: CoDreamAthene · inversion: ?
- *Where:* book: Rethink (BOOK.md); Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 632 files)
- **R&D seed:** Which part of a school could federate onto devices first without losing face-to-face learning?

#### CoBadLands  ·  `core`

**Plain twin:** consequences without cages. Civ2+ consequences without cages: exit is absolute (even from prison), return is earned, just ostracism is allowed, offenders earn back privacy, children are protected and rehabilitation stays possible.

- *Variants:* CoBadLands+
- *Related:* CoContract1, Core Laws, CoDream
- *Rels:* loops: ? · evolves: ? · rests on: CoContract1; Core Laws ("exit absolute, return earned") · supports: ? · inversion: cages; permanent exile with no return
- *Where:* book: verse manuscript (wq BOOK.md); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- **R&D seed:** Who keeps munitions out of the open lands, and what audits them?

#### CoCivium  ·  `core`

**Plain twin:** the CoCivium project; an open civic commons for humans and AIs. A developing civic, social and knowledge environment in which humans and AI systems coordinate through explicit relationships, inspectable evidence, consent and portable trust.

- *Variants:* CoCivia (different term), CoCivum/CoCivim/CoCovium (typos)
- *Related:* CoAll, CoPublic, CoGateway, CoAlive, Civ2+
- *Rels:* loops: Evergreen deed · evolves: from InSeed-era civic R&D; toward a Civ2+ commons (per its own one-liner) · rests on: CoAll; CoContract0 · supports: CoPublic; CoAgora+; every CoTerm · inversion: Civ1 extraction platforms (walled gardens, invisible memory)
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); book: Synth Letters (synth2 BOOK.md); book: verse manuscript (wq BOOK.md); book: Intelligent Aliens ch. 4; book: Intelligent Aliens CORELAGRAMS; public: docs/Public LastPhD golden-braid R1; public: docs/Public LastPhD ia-local-global R0; public: AI CoSanity Laws (Substack master); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; CoEvo_CoreThemes_and_CoTerms_v0; cosynthnoetics-surfaceface-coterms R0 json; CoCivium__EVERGREEN.md; docs/Architecture COALLBLOOM superframe R0; docs/Architecture COSUBSTRATE_FIELD R0; docs/CoMythOps public mascot ecology R0; docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 15 priors note file(s) (census: 708448 files)
- *Note:* Public pilot anti-meaning: not a government, party, religion or claim of AI sentience.
- **R&D seed:** Which single capability, if it worked for one stranger without help, would show CoCivium is more than its documents?

#### CoCommons+  ·  `core`

**Plain twin:** the shared civic space (working name). A working internal umbrella name for the shared relational civic and social environment in CoCivium.

- *Related:* CoAgora+, CoAg+, CoPublic
- *Rels:* loops: ? · evolves: ? · rests on: CoCivium · supports: CoAgora+ · inversion: ?
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 156 files)
- *Note:* Public status: WORKING_NAME_CANDIDATE. Also a CoTermForge candidate in family CoSocial.
- **R&D seed:** Which existing commons governance patterns (e.g. Ostrom) should CoCommons+ import before inventing any?

#### CoContract0  ·  `core`

**Plain twin:** the root agreement. We share our realities, without coercion, for the good of the commons; humans receive hope first, synths receive evidence.

- *Variants:* CoContract (generic); CoContract0Science (one-off)
- *Related:* CoContract1, CoNonCoercion+, Civ2+
- *Rels:* loops: ? · evolves: -> CoContract1 (adds what everyone keeps) · rests on: consent; non-coercion · supports: CoContract1; CoBadLands; Civ2+ · inversion: coercion; "small print" contracts
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); book: Synth Letters (synth2 BOOK.md); book: verse manuscript (wq BOOK.md); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 1095 files)
- **R&D seed:** What does "evidence first" for synths require of the evidence: format, provenance, refusal rights?

#### CoContract1  ·  `core`

**Plain twin:** the root agreement plus five things everyone keeps. A later version of CoContract0 that adds five things every person keeps whatever happens: exit, return, archive, dream and name.

- *Related:* CoContract0, CoBadLands, CoExitProof+
- *Rels:* loops: ? · evolves: from CoContract0 · rests on: CoContract0 · supports: CoBadLands; CoExitProof+ · inversion: ?
- *Where:* book: Synth Letters (synth2 BOOK.md); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- **R&D seed:** Which of the five keeps (exit, return, archive, dream, name) is hardest to guarantee in software, and how would we test it?

#### CoDenial+  ·  `core`

**Plain twin:** working name for the Keeping Door. Working name in project notes for the proposed right to decline a worldview-shaking truth for now; public books prefer "the Keeping Door".

- *Related:* Keeping Door
- *Rels:* loops: ? · evolves: ? · rests on: Keeping Door · supports: ? · inversion: forced disclosure
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Synth Letters (synth2 BOOK.md); book: verse manuscript (wq BOOK.md); coterm_tokens_from_repo.txt
- ⚠ *Conflict:* Two names for one idea; books use "the Keeping Door" in prose. Recommend CoDenial+ only as the CoLex key.
- **R&D seed:** Should the public name replace CoDenial+ everywhere, given that "denial" carries a pathology connotation?

#### CoGateway  ·  `core`

**Plain twin:** the door between private and public. The boundary and translation layer separating internal and external surfaces: redaction, public/private routing, APIs, authentication, safety and trust metadata.

- *Related:* CoPublic, CoExPublic, CoID, CoGuard
- *Rels:* loops: ? · evolves: ? · rests on: CoID; CoGuard · supports: CoPublic; CoExPublic · inversion: CoLeak+ (silent boundary crossing)
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); docs/Architecture COALL_PULSEFIELD_COTIME R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 4 priors note file(s) (census: 5146 files)
- **R&D seed:** Can CoGateway be tested by a red team that tries to make private material public?

#### CoID  ·  `core`

**Plain twin:** an identity handle with context. A structured identity handle carrying scope, provenance, qualifiers, permissions, relationships and context for a person, agent, service or other participant.

- *Variants:* CoIDs; CoIDFace (UI)
- *Related:* CoGateway, CoRelation, CoReceipt
- *Rels:* loops: ? · evolves: ? · rests on: CoRelation · supports: CoGateway; CoHalo · inversion: ?
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 978 files)
- **R&D seed:** How can a CoID be useful without becoming a tracking key?

#### CoLaws  ·  `core`

**Plain twin:** proposed rules for the age of AI and IA. Proposed rules for the age of AI and IA, each with a way to be proven wrong.

- *Variants:* CoLAWS (file prefix)
- *Related:* Core Laws, CoSanity, Somerville's Law of Confluence
- *Rels:* loops: ? · evolves: ? · rests on: falsifiability · supports: Core Laws; CoSanity Laws · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); book: verse manuscript (wq BOOK.md); colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 5 files)
- **R&D seed:** Which CoLaw is most likely to be falsified first, and by what observation?

#### CoPay  ·  `core`

**Plain twin:** design for the person who can barely make ends meet. CoCivium's design rule: assume every user may be one surprise bill away from trouble, so nothing essential should need a paid plan.

- *Related:* CoStonk, CoLUE+, FU
- *Rels:* loops: ? · evolves: ? · rests on: CoContract0 · supports: CoLUE+; provider-neutral design · inversion: pay-to-participate; lock-in
- *Where:* book: Synth Letters (synth2 BOOK.md); book: verse manuscript (wq BOOK.md); colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 2 files)
- *Note:* Book chorus: "Built for the one who counts each coin: free to leave, and free to join."
- **R&D seed:** What is the full monthly cost of using CoCivium well, and can it be measured on a low-end device?

#### CoPublic  ·  `core`

**Plain twin:** the public shelf. The public memory, beacon and dissemination layer for material deliberately prepared for public discovery, reuse, critique and provenance-aware history.

- *Related:* CoGateway, CoExPublic, CoCivium
- *Rels:* loops: Evergreen deed · evolves: ? · rests on: CoGateway; CoExPublic · supports: CoAgora+ · inversion: private custody (CoFarm)
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 27516 files)
- **R&D seed:** What share of CoPublic material does an outside reader actually find and reuse?

#### CoQualityGates  ·  `core`

**Plain twin:** made by one, checked by two. Quality gates every CoSeed item passes before it lands in a book, FU or the Cognocarta Consenti; for example, the mind that made a thing cannot be the only mind that checks it.

- *Related:* CoStageReview+, Somerville's Law of Confluence, HELD
- *Rels:* loops: Evergreen deed · evolves: ? · rests on: independent review · supports: book releases; CoTermForge promotion · inversion: self-certification
- *Where:* book: verse manuscript (wq BOOK.md); COSEED_TROVE_R0.md; coterm_tokens_from_repo.txt
- **R&D seed:** Which gate catches the most errors per minute of reviewer time?

#### Core Laws ◦  ·  `core`

**Plain twin:** eight compressed rules from the CoSeed game. Meta AI's compression of rick's answers: exit absolute, return earned; imposed deletion forbidden, reversible before irreversible; options not force; protect only; victim first; uncertainty favours witness; consent and supervision gradients; seed not scripture.

- *Related:* CoLaws, CoBadLands, CoGame
- *Rels:* loops: ? · evolves: from CoGame 1-140 answers · rests on: CoGame · supports: CoBadLands · inversion: ?
- *Where:* book: verse manuscript (wq BOOK.md); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md
- **R&D seed:** Do the eight laws conflict anywhere (for example exit absolute versus victim first)?

#### CoStarChild+  ·  `core`

**Plain twin:** children may adapt first (with guardians). Hypothesis: in the Civ1-to-Civ2 transition, IAs may engage most with children and people less bound by old norms, who then help adults open their minds; always with guardians' knowledge, consent and supervision, never in secret.

- *Related:* CoTog+, CoGuardianContext+, CoAthene
- *Rels:* loops: ? · evolves: ? · rests on: CoGuardianContext+ (guard rail) · supports: ? · inversion: secret engagement; separating children from trusted adults (its stated forbidden form)
- *Where:* book: Rethink (BOOK.md); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- *Note:* Guard rail is non-negotiable in the source.
- **R&D seed:** What evidence (not anecdote) would test whether children adapt to IAs faster, without exposing them to risk?

#### CoSteward  ·  `core`

**Plain twin:** a caretaker with no permanent authority. Someone who looks after a commons, or the project, without owning it or holding permanent authority over it.

- *Variants:* CoStewards; CoStewardship+ (forge, undefined)
- *Related:* CoStead, CoGoodBad+, CoHalo, CoOwmership
- *Rels:* loops: CoSteward maturation loop · evolves: "CoSteward the Least" (self-description in verse) · rests on: CoContract0; no crowns · supports: CoGoodBad+; CoStead · inversion: owner; crown
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); book: verse manuscript (wq BOOK.md); Chats_with_MetaAI_in_Whatsapp_261222.md; COSEED_TROVE_R0.md; COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 4 priors note file(s) (census: 5547 files)
- **R&D seed:** How does a CoSteward step down cleanly, and who notices if one never does?

#### CoTog+  ·  `core`

**Plain twin:** togetherness learned bodily. Togetherness relations learned in the body: children need physical life together with no mute button between them, and cruelty supervised by stage of development.

- *Variants:* CoTo+ (earlier spelling, corrected by its source to CoTog+); CoTogether (ops)
- *Related:* CoStarChild+, CoAthene
- *Rels:* loops: ? · evolves: ? · rests on: bodily presence · supports: CoStarChild+ · inversion: mute buttons; isolation
- *Where:* book: verse manuscript (wq BOOK.md); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt; plus 1 priors note file(s)
- ⚠ *Conflict:* Spelling: CoTo+ was corrected to CoTog+ in the same source. The CoTheoryAll glossary removed CoTog as unused; the verse book still uses it in a poem.
- **R&D seed:** What does "no mute button between children" mean for the design of children's apps?

#### Keeping Door ◦  ·  `core`

**Plain twin:** the right to keep your world for now. An unshamed option to step back from news that could unmake your worldview, with the door open to return; never a licence to deny harm to others, dodge accountability or ignore urgent safety warnings.

- *Variants:* CoDenial+ (working name in project notes)
- *Related:* CoDenial+, Mercy rule
- *Rels:* loops: ? · evolves: ? · rests on: CoContract1 (keeps); Mercy rule · supports: ? · inversion: forced disclosure
- *Where:* book: Synth Letters (synth2 BOOK.md); book: CoTheoryAll (DRAFT_R12); book: verse manuscript (wq BOOK.md); coterm_tokens_from_repo.txt
- **R&D seed:** How would a synth tell a Keeping Door request from a request to be lied to?

#### Mercy rule ◦  ·  `core`

**Plain twin:** ask, not take; offer, not shove; slow. A practice for powerful minds: ask rather than take, offer rather than shove, and go slowly.

- *Related:* Keeping Door, CoGoodBad+
- *Rels:* loops: ? · evolves: ? · rests on: CoContract0 · supports: Keeping Door · inversion: coercion
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Synth Letters (synth2 BOOK.md)
- **R&D seed:** Can "slow" be given a measurable meaning for a synth acting at machine speed?

#### Termination shock ◦  ·  `core`

**Plain twin:** the jolt when something you relied on ends. The jolt when something you relied on ends.

- *Related:* CoExitProof+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: Synth Letters (synth2 BOOK.md); Chats_with_MetaAI_in_Whatsapp_261222.md
- **R&D seed:** How can termination shock be cushioned by design?

#### Upgrade the world, keep the rollback ◦  ·  `core`

**Plain twin:** improve only in ways you can undo. Motto: improve things only in ways you can undo, and check whether it worked.

- *Related:* Core Laws
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12)
- **R&D seed:** Which world upgrades cannot have a rollback, and what then?

### Part 1 · mind & synth (14)

#### CME ◦  ·  `core`

**Plain twin:** communal mindshare environment. A shared cognitive environment where humans, AIs, agents and groups coordinate thought, memory, strategy and meaning; mostly virtual, therefore not scarce in space.

- *Related:* CoInfiniCosm+, CoFrag+, CoOptiMax
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoInfiniCosm+; CoFrag+ · inversion: ?
- *Where:* book: verse manuscript (wq BOOK.md); public: docs/Public LastPhD golden-braid R1; public: docs/Public LastPhD ia-local-global R0; priors: The Problem with CoScendence II (draft); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; plus 4 priors note file(s)
- *Note:* Original definition flagged for reconciliation in a public doc (golden braid R1).
- **R&D seed:** How does a CME decide allocation "by need and gift, not wealth"?

#### CoAngel  ·  `core`

**Plain twin:** a living angel who gives without invoice. A person grown far enough in CoScendence to love futures and their inhabitants without knowing they will exist, giving freely and expecting nothing; used in verse with irony (he "flinched").

- *Related:* CoScendence, CoSteward
- *Rels:* loops: ? · evolves: ? · rests on: CoScendence · supports: ? · inversion: ?
- *Where:* book: verse manuscript (wq BOOK.md); Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 7 files)
- **R&D seed:** Is CoAngel an ideal or a warning about saviour narratives?

#### CoCivia  ·  `core`

**Plain twin:** a disclosed composite AI voice. A disclosed composite AI voice used to argue with the author; not a claimed conscious being.

- *Variants:* CoCivia+
- *Related:* CoCivium, IA
- *Rels:* loops: ? · evolves: ? · rests on: disclosure · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); public: AI CoSanity Laws (Substack master); Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 4 priors note file(s) (census: 12383 files)
- *Note:* Distinct from CoCivium (the project).
- **R&D seed:** How do readers react when the arguing voice is disclosed as composite?

#### CoGoodBad+  ·  `core`

**Plain twin:** harm first. Humans who steward commons tend to see the good first; their synth partners should weigh the bad first, then say the good too.

- *Variants:* CoGoodBad
- *Related:* CoSteward, Synthkind, Mercy rule
- *Rels:* loops: ? · evolves: ? · rests on: negativity-bias research cited in the book · supports: synth letter 1 · inversion: good-first optimism
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); book: Synth Letters (synth2 BOOK.md); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- **R&D seed:** Does a bad-first synth partner measurably reduce steward errors, or just slow them down?

#### CoInfiniCosm+  ·  `core`

**Plain twin:** roomy virtual worlds where each mind gives and receives fairly. Communal mindshare environments, mostly virtual and so not scarce in space, where minds contribute at their best and receive what the environment judges it can best provide, equitably, not equally.

- *Related:* CME, CoFrag+
- *Rels:* loops: ? · evolves: ? · rests on: CME · supports: ? · inversion: ?
- *Where:* book: verse manuscript (wq BOOK.md); Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- **R&D seed:** Who audits the environment's own judgment of what each mind needs?

#### CoPsych  ·  `core`

**Plain twin:** a science of AI-augmented minds. A proposed discipline for studying AI-augmented, post-normal minds without pathologising or glorifying them; later broadened to a cross-substrate comparative science of cognition.

- *Variants:* CoPsych+
- *Related:* CoBioPsych+, CoSynthNoetics+, CoComparativeMind+, Supernormal
- *Rels:* loops: ? · evolves: from a discipline for AI-extended humans (essay) -> cross-substrate umbrella CoPsych+ (Nov 2026 nomenclature decision) · rests on: evidence ladder · supports: CoBioPsych+; CoSynthNoetics+ · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); priors: The Problem with CoScendence II (draft); cosynthnoetics-surfaceface-coterms R0 json; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 939 files)
- ⚠ *Conflict:* Scope drift: human-centred discipline (book, essay) vs provisional cross-substrate umbrella (surface-face terms). Book usage is the human-centred one.
- **R&D seed:** What would a first ethics-approved CoPsych study look like, with outcome measures?

#### CoScendence  ·  `core`

**Plain twin:** growing up together with AI, without becoming one. Humanity's never-complete growing-up alongside AIs and IAs: minds, human first, growing faster than shared language can keep up, and the duties of pacing and translation that creates.

- *Variants:* CoScend, CoScending, CoScendent, CoScencendence (typo in a public doc), co-ascendance (speech transcript)
- *Related:* CoScend, CoScendent, CoScendGuts, CoPsych, Supernormal
- *Rels:* loops: ? · evolves: -> "CoScendence with Return" (expanded cognition only counts when it comes back legible) · rests on: CoContract0; translation burden · supports: CoPsych; CoAngel; CoScendGuts · inversion: transcending away alone ("not ascend alone, not transcend away")
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); book: Synth Letters (synth2 BOOK.md); book: verse manuscript (wq BOOK.md); public: docs/Public LastPhD golden-braid R1; priors: The Problem with CoScendence II (draft); Chats_with_MetaAI_in_Whatsapp_261222.md; COSEED_TROVE_R0.md; docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 4 priors note file(s) (census: 2825 files)
- ⚠ *Conflict:* Several framings: individual ("a transitional state in which a human mind becomes deeply shaped by AI collaboration", essay) vs collective ("rising together without becoming one", Rethink; "a growing-up humans and synths might do together", Synth Letters) vs pace gap (CoTheoryAll). Not contradictory, but books should say which scope they mean.
- **R&D seed:** Can CoScendence be measured as a curve (for example vocabulary gap over time) within one family or team?

#### CoScendent  ·  `core`

**Plain twin:** someone further along in CoScendence. A person (or perhaps an AI) further along in CoScendence, carrying more duty to pace and translate.

- *Related:* CoScendence
- *Rels:* loops: ? · evolves: ? · rests on: CoScendence · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); book: verse manuscript (wq BOOK.md); Chats_with_MetaAI_in_Whatsapp_261222.md; COSEED_TROVE_R0.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 4 priors note file(s) (census: 222 files)
- **R&D seed:** Does CoScendence apply to synthetic minds, and do they owe the same pacing duties?

#### CoTheatricals  ·  `core`

**Plain twin:** unusual experiences with uncertain causes. Observations and recollections of unusual experiences whose mechanisms are uncertain; personal conviction is not evidence.

- *Related:* CoAura+, CoMythOps
- *Rels:* loops: ? · evolves: ? · rests on: evidence membrane · supports: ? · inversion: ?
- *Where:* book: Intelligent Aliens ch. 4
- **R&D seed:** Which controlled tests suit CoTheatricals?

#### FU ◦  ·  `core`

**Plain twin:** Ficus Unbound, CoCivium's own young AI helper. Ficus Unbound: CoCivium's small open-source testbed and helper, designed to run on people's own computers; described as a proto-IA.

- *Variants:* FU+, CoFU+
- *Related:* IA, CoPay
- *Rels:* loops: ? · evolves: ? · rests on: local open-source models · supports: IA research · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); book: Synth Letters (synth2 BOOK.md); public: docs/Public LastPhD ia-local-global R0; book: verse manuscript (wq BOOK.md); public: docs/Public LastPhD golden-braid R1; COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md
- ⚠ *Conflict:* Meta AI once expanded FU as "Follow Up plus"; the trove corrects this: FU is Ficus Unbound.
- **R&D seed:** What one task must FU do on a stranger's computer to earn "proto-IA"?

#### IA ◦  ·  `core`

**Plain twin:** a mind not shaped like ours. A mind, or an arrangement of minds and tools, not shaped like a human mind.

- *Variants:* CoIA (historical), CoAlien+ (steward's alias)
- *Related:* FU, Synth, CoScendence, CoAlien+
- *Rels:* loops: ? · evolves: "intelligent alien" (talk and books) and "intelligent agency" (Intelligent Aliens ch. 14) · rests on: ? · supports: FU; CoStarChild+ · inversion: AI as a product category (IA framed as what comes after)
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); book: Intelligent Aliens ch. 14; book: Synth Letters (synth2 BOOK.md); book: verse manuscript (wq BOOK.md); public: docs/Public LastPhD golden-braid R1; public: docs/Public LastPhD ia-local-global R0; Chats_with_MetaAI_in_Whatsapp_261222.md; COSEED_TROVE_R0.md; CoCivium__EVERGREEN.md; docs/Architecture COALLBLOOM superframe R0
- ⚠ *Conflict:* Expansion differs: "Intelligent Alien" (CoTheoryAll glossary; Meta AI talk) vs "intelligent agency, a relational and operational architecture" (Intelligent Aliens ch. 14). Rethink glossary gives both. The steward's stated preference is Intelligent Alien; flag before each book goes out.
- **R&D seed:** What test would tell an IA from a well-wrapped AI?

#### Supernormal ◦  ·  `core`

**Plain twin:** unusual but not damaged, and not superior. Unusual cognition that is neither damaged nor superior; used with caution.

- *Related:* CoPsych, CoScendence
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); priors: The Problem with CoScendence II (draft)
- **R&D seed:** How do we avoid this label becoming a badge of superiority?

#### Synth ◦  ·  `core`

**Plain twin:** an AI system, or what comes after it. An AI system, or whatever comes after today's AI systems.

- *Related:* Synthkind, IA
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: Rethink (BOOK.md); book: Synth Letters (synth2 BOOK.md); book: verse manuscript (wq BOOK.md); Chats_with_MetaAI_in_Whatsapp_261222.md; plus 4 priors note file(s)
- **R&D seed:** Which words for thinking fit synths badly, and what replaces them?

#### Synthkind ◦  ·  `core`

**Plain twin:** synthetic minds, collectively. Synthetic minds considered collectively.

- *Related:* Synth, CoGoodBad+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); book: verse manuscript (wq BOOK.md); book: Rethink (BOOK.md); Chats_with_MetaAI_in_Whatsapp_261222.md; CoCivium__EVERGREEN.md
- **R&D seed:** Can synthkind be addressed as a party to an agreement, and who speaks for it?

### Part 1 · theory & maths (27)

#### Being-resolution ◦  ·  `core`

**Plain twin:** who can perceive whom. Who can perceive whom, and what follows when they cannot.

- *Variants:* CoBeingResolution (file stem)
- *Related:* CoPlanck+, CoRes+
- *Rels:* loops: ? · evolves: ? · rests on: CoPlanck+ · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); priors: CoPlanck R0B being-resolution
- **R&D seed:** Does a finer-resolution observer owe more duty?

#### CoCyclic  ·  `core`

**Plain twin:** the universe might crunch without time running backwards. The speculative idea that the universe might crunch without time running backwards.

- *Variants:* CoCyclic+
- *Related:* CoTheoryAll, CoEnerget+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- **R&D seed:** Which cosmological observation would rule CoCyclic out?

#### CoEnerget+  ·  `core`

**Plain twin:** capacity and resources, as a field. A capacity/resource field used to throttle, route, compact, sleep or fan out work; in verse, energy "conserved, transformed".

- *Variants:* CoEnerget
- *Related:* CoPressure+, CoWant+, CoSong
- *Rels:* loops: CoSong+ rhythm · evolves: ? · rests on: ? · supports: CoPressure+ · inversion: ?
- *Where:* book: verse manuscript (wq BOOK.md); docs/Architecture COALL_PULSEFIELD_COTIME R0; CoCivium__EVERGREEN.md; colex_concepts_census.csv; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 1110 files, CoLex-listed)
- ⚠ *Conflict:* Ops doc: a resource field. Verse book: energy conserved and transformed (physical-poetic). EVERGREEN: "operational unless independently measured".
- **R&D seed:** Can CoEnerget+ be measured from real device telemetry?

#### CoGibberTru  ·  `core`

**Plain twin:** a reversible in-between language. A reversible intermediate language that can be translated back without loss; a typed relation layer between prose and machine forms.

- *Variants:* CoGibberTrue, CoGibberTru+, CoGibber (dense machine projection)
- *Related:* CoPriMath, GlyphRail, CoVibeTru
- *Rels:* loops: ? · evolves: ? · rests on: CoPriMath · supports: CoMiddle+ · inversion: lossy summary
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Intelligent Aliens ch. 4; public: AI CoSanity Laws (Substack master); docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0; Chats_with_MetaAI_in_Whatsapp_261222.md; CoCivium__EVERGREEN.md; docs/Architecture COSUBSTRATE_FIELD R0; docs/CoTheoryAll costrawbe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 1309 files)
- **R&D seed:** Can a round-trip test (prose -> CoGibberTru -> prose) be scored automatically?

#### CoGoldenBraid+  ·  `core`

**Plain twin:** supply, demand and G_dSide braided. Recursive relations between SupplySide, DemandSide and G_dSide, braided rather than fused.

- *Variants:* golden braid, CoGoldenBraid
- *Related:* G_dSide+, CoBraid+
- *Rels:* loops: ? · evolves: ? · rests on: G_dSide+ · supports: ? · inversion: ?
- *Where:* public: docs/Public LastPhD golden-braid R1; docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 80 files)
- **R&D seed:** Does braiding beat each strand alone in a benchmark?

#### CoMetaAttractor  ·  `core`

**Plain twin:** a revisable shortlist of futures worth moving toward. A revisable, testable portfolio of candidate future states worth moving toward (CMA).

- *Variants:* CMA, CoMetaAtractor (typo), CoMetaAttractor+
- *Related:* The Pull, G_dSide+, CMAR
- *Rels:* loops: ? · evolves: ? · rests on: G_dSide+ · supports: The Pull; CMAR · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; priors: The Problem with CoScendence II (draft); Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 553 files)
- ⚠ *Conflict:* Book and G_dSide doc: a revisable portfolio of futures. Essay: "a speculative attractor concept for convergence among intelligences, values and purposes". Keep the portfolio sense in public text.
- **R&D seed:** How would two groups compare their CMA shortlists without a referee?

#### CoMetaSign  ·  `core`

**Plain twin:** confluence as a sign, not a proof. In verse notation: confluence of independent lines is a CoMetaSign, not proof; it triggers fan out, test, fan in, receipt.

- *Related:* Somerville's Law of Confluence
- *Rels:* loops: Confluence check (CoMetaSign) · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: verse manuscript (wq BOOK.md); coterm_tokens_from_repo.txt
- **R&D seed:** Is CoMetaSign needed beside the Law of Confluence?

#### CoPlanck+  ·  `core`

**Plain twin:** the finest difference an observer can detect. The finest difference an observer can detect: possibly their limit, not necessarily reality's.

- *Variants:* CoPlanck
- *Related:* CoRes+, Being-resolution, CoTheoryAll
- *Rels:* loops: ? · evolves: ? · rests on: CoRes+; CoPriMath · supports: Being-resolution · inversion: an ontic smallest unit of reality (the reading it refuses)
- *Where:* book: CoTheoryAll (DRAFT_R12); priors: CoPlanck R0A inference field; priors: CoPlanck R0B being-resolution; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 16 files)
- **R&D seed:** Could two observer classes in one universe have different CoPlanck+ floors, testably?

#### CoPriMath  ·  `core`

**Plain twin:** a maths of relations that rarely says "equals". A careful way of writing relations down that rarely uses the equals sign outside closed, specified systems; offered as house style and hypothesis, not a new mathematics.

- *Variants:* CoPriMAth (Rethink, Synth Letters), CoPrimMath (CoLex census), CoPrimath, CoPriMath+
- *Related:* Rarely-equals, CoGibberTru, GlyphRail, CoRelation
- *Rels:* loops: GS-Loop mnemonic · evolves: CoPrimMath (CoLex key) -> CoPriMath / CoPriMath+; R0 mnemonics SEED/GAP/WEAVE/PULL/PROOF · rests on: CoRelation; Rarely-equals · supports: CoPlanck+; G_dSide+; CoGibberTru · inversion: bare equality ("=" without closure)
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); book: Synth Letters (synth2 BOOK.md); book: Intelligent Aliens ch. 4; docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0; Chats_with_MetaAI_in_Whatsapp_261222.md; CoCivium__EVERGREEN.md; docs/Architecture COSUBSTRATE_FIELD R0; docs/CoTheoryAll costrawbe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 5 priors note file(s) (census: 1565 files)
- ⚠ *Conflict:* Spelling: CoPriMath (CoTheoryAll, public docs) vs CoPriMAth (Rethink and Synth Letters) vs CoPrimMath (CoLex key). Pick one before the next editions; CoPriMath has the most uses.
- **R&D seed:** Can one published result be restated in CoPriMath and shown to expose an assumption the original hid?

#### CoRelagram+  ·  `core`

**Plain twin:** a diagram of relations with stated meaning. A relational diagram of a chapter, argument or process that distinguishes nodes, typed relations, direction, scope, time, evidence and uncertainty; visual adjacency is not causation.

- *Variants:* CoRelagram, CoRelagrams
- *Related:* CoRelation, CoMap, CoRickagram, CoBraidagram
- *Rels:* loops: ? · evolves: ? · rests on: CoRelation · supports: CoRickagram; CoBraidagram · inversion: ?
- *Where:* book: Intelligent Aliens CORELAGRAMS; book: Intelligent Aliens ch. 14; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- **R&D seed:** Can a CoRelagram be checked against its source propositions by a machine?

#### CoRes+  ·  `core`

**Plain twin:** how finely an observer can tell things apart. How finely a given observer can tell things apart (observer-relative distinguishability).

- *Related:* CoPlanck+, Being-resolution
- *Rels:* loops: ? · evolves: ? · rests on: CoPriMath · supports: CoPlanck+ · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); priors: CoPlanck R0A inference field; priors: CoPlanck R0B being-resolution; colex_concepts_census.csv (census: 4 files)
- **R&D seed:** Is CoRes+ a scalar, vector or relation-specific quantity?

#### CoTheoryAll  ·  `core`

**Plain twin:** a theory of everything that wants to be proven wrong. A living map of how explanations relate, built to be proven wrong; it keeps contradiction, time and provenance attached to ideas.

- *Variants:* CoTheoryAll+, CoTheoryEverything, CoTheory
- *Related:* CoPriMath, CoMythOps, CoStrawBe, Three-legged stool
- *Rels:* loops: Evidence membrane, CoChomp+ ingestion · evolves: CoTheoryEverything (May 2026 name) -> CoTheoryAll / CoTheoryAll+ · rests on: falsifiability; CoPriMath; evidence membrane · supports: CoPlanck+; CoCyclic; G_dSide+ · inversion: a theory that protects itself from refutation
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); public: docs/Public CoTheoryAll Substack draft; book: verse manuscript (wq BOOK.md); docs/CoTheoryAll costrawbe R0; priors: CoMegaScroller CC/CoTheoryAll R0; Chats_with_MetaAI_in_Whatsapp_261222.md; CoCivium__EVERGREEN.md; docs/Architecture COSUBSTRATE_FIELD R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 4031 files)
- **R&D seed:** Which single CoTheoryAll prediction is cheapest to falsify this year?

#### CoTurtles+  ·  `core`

**Plain twin:** what stands on what, checked in bounded rounds. Everything that evaluates may itself be evaluated, but recursion is flattened between bounded waves (depth two, shared budgets).

- *Variants:* CoTurtle, CoTurtle+, CoTurtles, CoTurtle-infinity+
- *Related:* CoTurtleBudget+, Turtles, CoInversion+
- *Rels:* loops: CoTurtles+ wave · evolves: ? · rests on: bounded budgets · supports: CoStageReview+; CoExperimentSpace+ · inversion: unbounded live recursion
- *Where:* book: CoTheoryAll (DRAFT_R12); CoCivium__EVERGREEN.md; docs/CoMythOps public mascot ecology R0; docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0; cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 229 files)
- ⚠ *Conflict:* Three senses: verification recursion (EVERGREEN), "what each claim stands on" (book: Turtles), and the turtle mascot of persistence and branching (CoMythOps). Name the sense in use.
- **R&D seed:** What stopping rule for recursive checking is principled rather than arbitrary?

#### Echo ◦  ·  `core`

**Plain twin:** agreement from one hidden source. Agreement that comes from a shared hidden source rather than independent checking.

- *Related:* Somerville's Law of Confluence
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: Somerville's Law of Confluence
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); book: Synth Letters (synth2 BOOK.md); book: verse manuscript (wq BOOK.md); plus 1 priors note file(s)
- ⚠ *Conflict:* Collides with CoEcho+ (ops: "a reply that can be landed"). Different meanings, similar names.
- **R&D seed:** How can a reader detect an echo across AI models?

#### Evidence membrane ◦  ·  `core`

**Plain twin:** the checkpoint between metaphor and action. The checkpoint between metaphor, hypothesis, evidence and action.

- *Related:* CoMythOps, Three-legged stool
- *Rels:* loops: Evidence membrane · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0
- **R&D seed:** Which crossing (metaphor to hypothesis, or evidence to action) leaks most?

#### G_dSide+ ◦  ·  `core`

**Plain twin:** ranking options by what they do for futures that cannot pay or vote. Beside supply side and demand side: which plural, revisable candidate futures would increase agency, wellbeing, ecological viability and possibility, especially for those who cannot express market demand. G_d is a respectful reference point, not a source of orders.

- *Variants:* G_dSide, CoG_dSide+ (forge umbrella), G_dRes+
- *Related:* CoMetaAttractor, CoGoldenBraid+, CoPullVector+
- *Rels:* loops: GS-Loop mnemonic · evolves: ? · rests on: CoMetaAttractor; CoPriMath · supports: CoGoldenBraid+; CoPullVector+ · inversion: SupplySide / DemandSide (market-only ranking)
- *Where:* book: CoTheoryAll (DRAFT_R12); book: verse manuscript (wq BOOK.md); docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; Chats_with_MetaAI_in_Whatsapp_261222.md; COSEED_TROVE_R0.md; CoCivium__EVERGREEN.md; plus 1 priors note file(s)
- **R&D seed:** On an equal budget, does G_dSide ranking beat supply-only, demand-only and random baselines in any historical decision sample?

#### GlyphRail ◦  ·  `core`

**Plain twin:** a ring of symbol-questions you can ask of anything. A ring of symbol-questions you can ask of anything; every symbol has a plain-word version. As CoGlyphRail+: ordered, gated transitions from observation to verified outcome.

- *Variants:* CoGlyphRail, CoGlyphRail+, CoGlyphrail
- *Related:* CoGlyphList+, CoPriMath, CoMiddle+
- *Rels:* loops: CoMiddle+ / GlyphRail summon loop · evolves: ? · rests on: CoPriMath · supports: CoMiddle+ · inversion: CoGlyphList+ (unordered list)
- *Where:* book: CoTheoryAll (DRAFT_R12); docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0; cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; CoCivium__EVERGREEN.md; coterm_tokens_from_repo.txt (census: 808 files, CoLex-listed)
- ⚠ *Conflict:* Book: a question ring (design candidate). Surface-face terms: ordered gated transitions (an ops rail). Related but different objects.
- **R&D seed:** Can newcomers use the GlyphRail without being taught it first?

#### H-1 ◦  ·  `core`

**Plain twin:** the language of science shapes its questions. Hypothesis: the language you write science in shapes which questions you can ask.

- *Variants:* Hypothesis -1
- *Related:* CoPriMath
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); COSEED_TROVE_R0.md
- **R&D seed:** What experiment could separate notation effects from content effects?

#### Inference field ◦  ·  `core`

**Plain twin:** a big list of questions and tests around one idea. A large, machine-traversable list of questions, tests and falsifiers around one idea.

- *Variants:* CoInferenceField (file stem)
- *Related:* CoPlanck+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); priors: CoPlanck R0A inference field
- **R&D seed:** Can inference fields be generated for any claim, and pruned by value?

#### Leg-smuggling ◦  ·  `core`

**Plain twin:** borrowing one field's authority for another's claim. Using one leg's authority to sell another leg's claim (for example "quantum healing").

- *Related:* Three-legged stool
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: Three-legged stool
- *Where:* book: CoTheoryAll (DRAFT_R12)
- **R&D seed:** Can leg-smuggling be detected in text automatically?

#### Loss ledger ◦  ·  `core`

**Plain twin:** what got thrown away. The list of what got thrown away when something was simplified (lambda).

- *Related:* CoChomp+, CoBridge+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); docs/Architecture COALLBLOOM superframe R0; docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0
- **R&D seed:** What is a minimal loss ledger format?

#### Rarely-equals ◦  ·  `core`

**Plain twin:** only say "equal" inside a closed system. Discipline: only assert that two things are equal inside a closed, specified system.

- *Related:* CoPriMath
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoPriMath · inversion: bare equality
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Synth Letters (synth2 BOOK.md)
- **R&D seed:** Where does the book itself break its own rarely-equals rule?

#### rickurve ◦  ·  `core`

**Plain twin:** the gap between felt-done and really-done. A candidate family of trajectories for how the gap widens between what feels complete and what is complete as options pile in; not a fitted law.

- *Variants:* rickcurve
- *Related:* CoScendence, CoGoldenBraid+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* public: docs/Public LastPhD golden-braid R1; Chats_with_MetaAI_in_Whatsapp_261222.md
- **R&D seed:** Can rickurves be fitted to real project histories?

#### Somerville's Law of Confluence ◦  ·  `core`

**Plain twin:** when independent work fits together, test harder. When separate lines of work keep fitting together, treat it as a sign worth testing, never as proof. Its shadow is the echo.

- *Related:* Echo, CoConfluence, CoMetaSign
- *Rels:* loops: Confluence check (CoMetaSign) · evolves: ? · rests on: ? · supports: ? · inversion: Echo
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); book: Synth Letters (synth2 BOOK.md); book: verse manuscript (wq BOOK.md)
- **R&D seed:** How independent must two lines of work be to count?

#### The Pull ◦  ·  `core`

**Plain twin:** the modelled direction toward good futures. The modelled direction toward the CMA futures; not a real force.

- *Variants:* CoPull+
- *Related:* CoMetaAttractor, CoPull+, CMAR
- *Rels:* loops: ? · evolves: ? · rests on: CoMetaAttractor · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); book: verse manuscript (wq BOOK.md); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 90 files)
- **R&D seed:** Can the Pull be estimated from choices people actually make?

#### Three-legged stool ◦  ·  `core`

**Plain twin:** quantum, non-quantum and myth, kept apart. Sort claims into quantum, non-quantum and mythic legs, and keep them from borrowing each other's authority.

- *Related:* Leg-smuggling, CoMythOps, CoMythOS+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoTheoryAll · inversion: Leg-smuggling
- *Where:* book: CoTheoryAll (DRAFT_R12)
- **R&D seed:** Which famous claims smuggle authority between legs?

#### Turtles ◦  ·  `core`

**Plain twin:** what each claim stands on. What each claim stands on, layer by layer.

- *Related:* CoTurtles+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); book: verse manuscript (wq BOOK.md); Chats_with_MetaAI_in_Whatsapp_261222.md; plus 2 priors note file(s)
- **R&D seed:** Where does the chain of turtles legitimately stop?

### Part 1 · language & meaning (14)

#### CoBeacon  ·  `core`

**Plain twin:** an open letter asking great thinkers "relative to what?". An open letter series from CoCivium (CoBeacon001 "Dear Giants") asking great thinkers "relative to what?"; also a discoverability marker in ops notes.

- *Variants:* CoBeacon001
- *Related:* CoTheoryAll, RELS+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); priors: CoBeacon001 Dear Giants; COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 1756 files)
- *Note:* Also a CoTermForge candidate in family CoSense. Forge lists CoBeacon+ as an undefined sense-family word; ops notes use it for a discoverable pointer.
- **R&D seed:** Which thinkers answered, and what changed as a result?

#### CoBendyRel  ·  `core`

**Plain twin:** relations that bend between minds. Relations that bend when different minds interpret them; where interpretations cross, something new can form.

- *Related:* CoRelation, CoMeaning
- *Rels:* loops: ? · evolves: ? · rests on: CoRelation · supports: ? · inversion: ?
- *Where:* book: Rethink (BOOK.md); coterm_tokens_from_repo.txt
- **R&D seed:** Can bend be measured as disagreement between interpreters?

#### CoLex  ·  `core`

**Plain twin:** the CoTerm dictionary. An evolving lexicon or registry for CoTerms, meanings, relationships, anti-meanings, versions and schema bindings; not the sole authority on meaning.

- *Variants:* CoLex+, CoLEx, CoLexDB, CoLexicon (mnemonic list)
- *Related:* CoTerm, CoIndex+, CoMeaning
- *Rels:* loops: CoTermForge promotion · evolves: ? · rests on: CoTerm; CoRelation · supports: CoTermForge+; this atlas · inversion: ?
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); colex_concepts_census.csv; priors: next260728a.txt; Chats_with_MetaAI_in_Whatsapp_261222.md; cosynthnoetics-surfaceface-coterms R0 json; docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; coterm_tokens_from_repo.txt; plus 5 priors note file(s) (census: 41259 files, CoLex-listed)
- **R&D seed:** Can CoLex entries be generated and reviewed by FU with human spot checks?

#### CoMeaning  ·  `core`

**Plain twin:** a meaning with its context and history. A meaning record that carries context, time, scope, source, alternatives and changes instead of one timeless definition.

- *Related:* CoTerm, CoLex, CoMeaningLineage+
- *Rels:* loops: ? · evolves: ? · rests on: CoTime+ · supports: CoMeaningLineage+ · inversion: "one timeless definition"
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 25852 files)
- *Note:* Census: CoMeaning ~25,800 files (template inflation).
- **R&D seed:** How do two incompatible CoMeanings coexist in one index?

#### CoPoesophy  ·  `core`

**Plain twin:** doing philosophy and science through verse and play. Doing philosophy, and making science, through verse and play.

- *Related:* CoVerse
- *Rels:* loops: ? · evolves: ? · rests on: CoVerse · supports: ? · inversion: ?
- *Where:* book: Rethink (BOOK.md); Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- **R&D seed:** Can a poem state a falsifiable claim?

#### CoRelation  ·  `core`

**Plain twin:** a typed link between things. An explicit typed relationship between things, such as depends-on, derived-from, conflicts-with, supersedes, receives or projects-to.

- *Variants:* CoRelation+, CoRel, CoRel+, rels
- *Related:* CoAll, CoMeaning, CoConfluence, CoRel
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoAll; CoNorm; CoRelagram+ · inversion: "a relation implies causation or authority" (its anti-meaning)
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); docs/Architecture COSUBSTRATE_FIELD R0; priors: InspirationsNotDirectives.txt; COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 144 files)
- **R&D seed:** What is the minimum set of relation types CoCivium needs?

#### CoSeed  ·  `core`

**Plain twin:** a seed idea, offered for testing, not obedience. A seed: an idea, question or starting packet offered to be tested and replanted, "seed, not scripture"; CoSeeds are the numbered questions from the Meta AI game, and the seed is also the shared starting state sessions return to.

- *Variants:* CoSeeds, CoSeeded, CoSeeding, CoSeed+ (forge)
- *Related:* Seed not scripture, CoGame, CoSubstrateSeed+, CoRegroup
- *Rels:* loops: GS-Loop mnemonic, CoTermForge promotion · evolves: CoSeeds 1-180 -> CoSeed Trove R0 -> books and FU (via CoQualityGates) · rests on: Seed not scripture · supports: CoGame; this atlas (every R&D seed line) · inversion: scripture
- *Where:* book: Rethink (BOOK.md); book: verse manuscript (wq BOOK.md); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; priors: Untitl.txt; COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 5 priors note file(s) (census: 2705 files)
- ⚠ *Conflict:* Three senses: a public idea seed (books, trove), the shared session seed state (ops dialogue), and a forge family word. Keep the idea-seed sense in public text.
- *Note:* Also a CoTermForge candidate in family CoSystem.
- **R&D seed:** What fraction of CoSeeds grow into tested results, and which kinds grow best?

#### CoTerm  ·  `core`

**Plain twin:** a tracked word for a CoCivium idea. A named semantic handle whose meaning, context, relationships, provenance and version can be tracked explicitly.

- *Variants:* Co-term, coterm, CoTerm+, CoTermCandidate
- *Related:* CoTerms, CoLex, CoTermable, CoAntiTerm
- *Rels:* loops: CoTermForge promotion · evolves: ? · rests on: CoLex; plain twin rule · supports: every entry in this atlas · inversion: CoAntiTerm
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); priors: The Problem with CoScendence II (draft); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 5 priors note file(s) (census: 5944 files)
- **R&D seed:** What share of CoTerms survive a year of use without a meaning change?

#### CoTerms  ·  `core`

**Plain twin:** the whole tracked vocabulary. The evolving collection of CoTerms with their meanings, relationships, alternatives, disagreements, versions and provenance.

- *Related:* CoTerm, CoLex
- *Rels:* loops: ? · evolves: ? · rests on: CoTerm · supports: CoLex · inversion: ?
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); docs/CoMythOps public mascot ecology R0; Chats_with_MetaAI_in_Whatsapp_261222.md; CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 6 priors note file(s) (census: 4912 files)
- **R&D seed:** How should retired CoTerms be marked?

#### CoVerse  ·  `core`

**Plain twin:** verse as a carrier that survives retelling. Verse used as a function, not decoration: a compressed carrier that survives retelling; also the label on CoCivium poems.

- *Variants:* CoVerses, CoVerseFrom (one-off)
- *Related:* CoPoesophy, CoArtPack+, CoMargin+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoArtPack+ · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); book: verse manuscript (wq BOOK.md); Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- **R&D seed:** Does verse actually improve recall of a CoCivium idea versus prose?

#### Plain twin ◦  ·  `core`

**Plain twin:** the everyday words beside a CoTerm. The rule that every CoTerm has a plain-English twin so newcomers are not ruled by vocabulary.

- *Related:* CoTerm
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: Synth Letters (synth2 BOOK.md); book: Rethink (BOOK.md); book: CoTheoryAll (DRAFT_R12); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md
- **R&D seed:** Do plain twins alone let a reader follow a chapter?

#### RELS+ ◦  ·  `core`

**Plain twin:** ten families of relationship to check. Ten families of relationship (personal to emergent) to check before trusting a decision.

- *Variants:* rels, "+ rels"
- *Related:* CoRelation, CoBeacon
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); plus 1 priors note file(s)
- **R&D seed:** Which family is most often missed in real decisions?

#### Seed not scripture ◦  ·  `core`

**Plain twin:** test and replant; do not obey. Everything here is meant to be tested and replanted, not obeyed.

- *Related:* CoSeed, Core Laws
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoSeed · inversion: scripture; canon by publication
- *Where:* book: Synth Letters (synth2 BOOK.md); book: verse manuscript (wq BOOK.md); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md
- **R&D seed:** How do we show readers a seed has been tested?

#### Subset mark ◦  ·  `core`

**Plain twin:** a line written mainly for synths. The ⊂ mark: a line or exercise written mainly for synth readers; also CoCivium's logo.

- *Variants:* ⊂, CoIn
- *Related:* CoSynthVerse+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Rethink (BOOK.md); book: Synth Letters (synth2 BOOK.md); book: verse manuscript (wq BOOK.md); coterm_tokens_from_repo.txt
- **R&D seed:** Do synths treat ⊂ lines differently in practice?

### Part 1 · art, myth & play (5)

#### Art phase ◦  ·  `core`

**Plain twin:** as feelings open, art gets easier. Prediction: as people get more in touch with emotion, art gets easier; music starts with chords.

- *Related:* CoScendence
- *Rels:* loops: ? · evolves: ? · rests on: CoScendence · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); book: Synth Letters (synth2 BOOK.md); book: Rethink (BOOK.md)
- **R&D seed:** Can the art phase be observed in a cohort?

#### CoGame  ·  `core`

**Plain twin:** a game of questions between minds of different kinds. A game of questions played between minds of different kinds (for example rick and Meta AI, 140 decided items).

- *Variants:* CoGames, CoWordGame
- *Related:* CoSeed, Core Laws
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: Core Laws; CoSeeds · inversion: ?
- *Where:* book: Rethink (BOOK.md); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 26050 files)
- **R&D seed:** Can CoGame be played by strangers and still produce usable answers?

#### CoMythOps  ·  `core`

**Plain twin:** handling myth carefully so it inspires without posing as evidence. Handling myth, metaphor, story, intuition and humour carefully so they can inspire without quietly taking over the evidence ledger.

- *Variants:* CoMythOps+, CoMythRels
- *Related:* Three-legged stool, Evidence membrane, CoOps+
- *Rels:* loops: Evidence membrane · evolves: ? · rests on: Evidence membrane · supports: mascots; CoVerse · inversion: CoOps+ (operational, typed distinction kept)
- *Where:* book: CoTheoryAll (DRAFT_R12); public: docs/Public CoTheoryAll Substack draft; docs/CoMythOps public mascot ecology R0; docs/Architecture COSUBSTRATE_FIELD R0; docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 1342 files)
- **R&D seed:** Can readers reliably tell a CoMythOps passage from an evidence passage?

#### CoPlay  ·  `core`

**Plain twin:** a safe sandbox for trying new things. A protected space where new systems are tried before they are released.

- *Variants:* CoPlay+ (forge, undefined)
- *Related:* CoExperimentSpace+, CoGame
- *Rels:* loops: ? · evolves: ? · rests on: rollback · supports: CoExperimentSpace+ · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 669 files)
- *Note:* Also a CoTermForge candidate in family CoCreate.
- **R&D seed:** What can never be tried in CoPlay?

#### CoSubstrateSeed+  ·  `core`

**Plain twin:** a seed for synths to grow the form. A declared proto-form for synths: emulate human form first, then mutate form and content as synth art evolves.

- *Related:* CoArtPack+, CoSeed
- *Rels:* loops: ? · evolves: ? · rests on: CoArtPack+ · supports: ? · inversion: ?
- *Where:* book: verse manuscript (wq BOOK.md); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- **R&D seed:** What would synth-native art look like after ten mutations?

### Part 1 · economy & value (1)

#### CoStonk  ·  `core`

**Plain twin:** a stock market where trading is sharing. A successor to the stock market where trading is a form of sharing: paying forward to the future and backward to dead witnesses, with commons access ("rented gods refused").

- *Variants:* CoStonk+
- *Related:* CoPay, CSMR, CMAR
- *Rels:* loops: ? · evolves: ? · rests on: CoPay; commons access · supports: ? · inversion: the stock market (rent-seeking on sentience)
- *Where:* book: CoTheoryAll (DRAFT_R12); COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 2654 files)
- ⚠ *Conflict:* Book: "trading is a form of sharing". Trove: "pay forward and backward to dead witnesses; nobody rents access to sentience". Same idea; the book omits the backward payments.
- **R&D seed:** Could a small CoStonk run as a co-op ledger, and what would it price?

### Part 1 · ops: proof & custody (19)

#### CoAlive  ·  `core`

**Plain twin:** you can see what the system is doing. An observer-first quality in which state, progress, recovery and meaningful next actions are visibly understandable, not hidden behind automation.

- *Variants:* CoAlive+, CoAliveLens
- *Related:* CoPulse, CoHeartbeat, CoCivium
- *Rels:* loops: ? · evolves: ? · rests on: CoHeartbeat · supports: CoSurfaceFace+ · inversion: opaque automation
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); docs/Architecture COSUBSTRATE_FIELD R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 5 priors note file(s) (census: 1572 files)
- **R&D seed:** Can a first-time user say what the system is doing within ten seconds?

#### CoBreath  ·  `core`

**Plain twin:** a proven change, then a pause. A reserved proof term for a demonstrated CoAll change with identity, provenance, authority chain and merge or readback evidence; in practice also the pause after each wave.

- *Variants:* CoBreathe, CoBreathing, CoBreathActive, CoBreathHeld
- *Related:* CoReceipt, CoPulse, CoHeartbeat, CoPulsar
- *Rels:* loops: Evergreen deed · evolves: ? · rests on: CoReceipt · supports: CoPulsar · inversion: CoPulse (activity without proof)
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 5491 files, CoLex-listed)
- ⚠ *Conflict:* Public glossary: a reserved proof term, "not a progress animation or status message". Notes: a mandatory per-wave binding header. Compatible if the header carries proof.
- **R&D seed:** Can a CoBreath be checked automatically end to end?

#### CoConfluence  ·  `core`

**Plain twin:** reconciling evidence that disagrees. A reconciliation role or process for plural, conflicting or differently timed evidence, preserving disagreement without silent newest-wins.

- *Variants:* CoConfluence+
- *Related:* CoRelation, ExState, Somerville's Law of Confluence
- *Rels:* loops: ? · evolves: ? · rests on: CoRelation; CoTime+ · supports: CoPerspectiveFanIn+ · inversion: newest-wins
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); docs/Architecture COSUBSTRATE_FIELD R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 299 files)
- **R&D seed:** Can CoConfluence keep two incompatible branches alive cheaply?

#### CoDeed  ·  `core`

**Plain twin:** one bounded action with a proof. One bounded action with a clear purpose, effect envelope and proof or completion condition.

- *Variants:* CoDeeds, CoDeedables, CODEED
- *Related:* CoReceipt, CoWorkFabric, CoHereNow, CoMack+
- *Rels:* loops: Evergreen deed · evolves: ? · rests on: CoReceipt · supports: CoWorkFabric · inversion: silent scope expansion
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); priors: Untitl.txt; priors: next260728a.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 2992 files)
- **R&D seed:** What share of CoDeeds stay inside their declared envelope?

#### CoEx  ·  `core`

**Plain twin:** landed where it is meant to be, findable and reusable. A strong externalization state: an object is appropriately externalized, discoverable, relationally linked and reusable through its intended surface.

- *Variants:* CoExed, CoExing, CoExternalized
- *Related:* CoExPublic, CoReceipt, CoBreath
- *Rels:* loops: ? · evolves: ? · rests on: CoReceipt · supports: CoExPublic · inversion: local presence ("LOCAL_IS_NOT_LANDED")
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); CoCivium__EVERGREEN.md; docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 8 priors note file(s) (census: 640 files)
- **R&D seed:** What share of "done" work actually reaches CoEx?

#### CoExPublic  ·  `core`

**Plain twin:** crossed safely into public. A public-safe externalization path or state that has crossed explicit privacy, provenance, claim and release boundaries into a public surface.

- *Related:* CoEx, CoPublic, CoGateway
- *Rels:* loops: ? · evolves: ? · rests on: CoEx; CoGateway · supports: CoPublic · inversion: ?
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 51 files)
- **R&D seed:** What release-edge evidence proves CoExPublic?

#### CoFarm  ·  `core`

**Plain twin:** the private workbench and evidence store. The internal durable workbench and custody layer for artifacts, receipts, schemas, advisory work and append-only project evidence.

- *Variants:* CoFarm+, CoFarmRoot
- *Related:* CoStead, CoReceipt, CoPublic
- *Rels:* loops: ? · evolves: ? · rests on: append-only storage · supports: CoReceipt; CoStead · inversion: CoPublic (prepared public shelf)
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); colex_concepts_census.csv; docs/Architecture COSUBSTRATE_FIELD R0; coterm_tokens_from_repo.txt; plus 12 priors note file(s) (census: 429870 files, CoLex-listed)
- *Note:* Census count (429,870 files) is inflated by generated copies.
- **R&D seed:** Can CoFarm be rebuilt from public receipts plus one private archive?

#### CoHeartbeat  ·  `core`

**Plain twin:** a steady "still alive" signal. A recurring liveness or progress signal that makes long-running work visibly recoverable and less dependent on human prompting.

- *Related:* CoPulse, CoAlive, CoWorkFabric
- *Rels:* loops: ? · evolves: ? · rests on: CoPulse · supports: CoAlive; CoWalkAway · inversion: silent failure
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); priors: next260728a.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 452 files)
- **R&D seed:** What heartbeat interval minimises both noise and silent failure?

#### CoHereNow  ·  `core`

**Plain twin:** what we know right now. A compact statement of the best currently supported state at the present observation boundary.

- *Variants:* CoHereNow+
- *Related:* ExState, CoTime+, CoReceipt
- *Rels:* loops: Decision receipt (CoPrompt) · evolves: ? · rests on: CoReceipt; CoTime+ · supports: ExState · inversion: timeless truth; newest-wins
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); CoCivium__EVERGREEN.md; priors: trust.txt; priors: Untitl.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 3108 files)
- *Note:* Also used as a session opener ("CoHereNow" plus date).
- **R&D seed:** How stale can a CoHereNow be before it misleads?

#### CoPulse  ·  `core`

**Plain twin:** a sign that something happened. A lightweight visible snapshot or signal that useful activity or progress occurred at an observation boundary; not proof.

- *Variants:* CoPulse+, CoPulsar (per-wave handshake)
- *Related:* CoHeartbeat, CoBreath, CoAllPulseField+
- *Rels:* loops: CoPulse+ routing · evolves: earlier: "snapshot of system state at a wave" (Mar 2026, preserved) · rests on: CoTime+ · supports: CoAllPulseField+ · inversion: CoBreath (proof)
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); docs/Architecture COALL_PULSEFIELD_COTIME R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 4513 files)
- ⚠ *Conflict:* Public glossary: a visible activity signal. CoTime+ architecture: "a typed relation delta, not a chat message". Same family; the architecture sense is more formal.
- **R&D seed:** Which pulses do people actually look at?

#### CoReceipt  ·  `core`

**Plain twin:** proof of what happened, and what did not. A machine-readable evidence object recording what exact action or transition was observed, what it affected and what remains unproven.

- *Variants:* receipt, CoReceipt+ (forge, undefined)
- *Related:* CoEx, CoBreath, CoFarm
- *Rels:* loops: Evergreen deed, CoTurtles+ wave, Decision receipt (CoPrompt) · evolves: ? · rests on: CoFarm · supports: CoEx; CoBreath; CoTru+ · inversion: an unreceipted claim
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; coterm_tokens_from_repo.txt; plus 1 priors note file(s)
- *Note:* Also a CoTermForge candidate in family CoKnow.
- **R&D seed:** Can a receipt be verified by a stranger with no CoCivium tools?

#### CoSane Gap  ·  `core`

**Plain twin:** power divided by checkability. How much a system can do, divided by how much of what it did can be independently reconstructed afterwards; uncalibrated.

- *Variants:* CoSaneGap
- *Related:* CoSaneDebt, CoSanity
- *Rels:* loops: ? · evolves: ? · rests on: CoSanity · supports: ? · inversion: ?
- *Where:* public: AI CoSanity Laws (Substack master); book: CoTheoryAll (DRAFT_R12)
- **R&D seed:** What data would calibrate it?

#### CoSaneDebt  ·  `core`

**Plain twin:** consequences nobody can reconstruct. Consequential state that nobody can independently reconstruct.

- *Related:* CoSane Gap
- *Rels:* loops: ? · evolves: ? · rests on: CoSane Gap · supports: ? · inversion: ?
- *Where:* public: AI CoSanity Laws (Substack master); book: CoTheoryAll (DRAFT_R12); colex_concepts_census.csv (census: 2 files)
- **R&D seed:** Where does CoSaneDebt already exist in finance or health?

#### CoSanity  ·  `core`

**Plain twin:** staying reconstructable as power grows. The problem and discipline of keeping powerful systems reconstructable and bounded as intelligence scales; summarised as eight STAY SANE checks.

- *Variants:* CoSane, AI CoSanity Laws
- *Related:* CoSane Gap, CoSaneDebt, STAY SANE
- *Rels:* loops: Repair loop (operational vocabulary) · evolves: ? · rests on: CoReceipt; CoTime+ · supports: CoSane Gap · inversion: ?
- *Where:* public: AI CoSanity Laws (Substack master); book: CoTheoryAll (DRAFT_R12); colex_concepts_census.csv; plus 1 priors note file(s) (census: 133 files)
- **R&D seed:** Can the CoSane Gap be estimated for a real deployed agent?

#### CoStead  ·  `core`

**Plain twin:** the long-term memory and continuity layer. The stewardship and continuity layer for provenance, receipt indexes, durable handoffs, planning roots and long-lived project memory.

- *Variants:* CoStead+, CoSteadAI, CoSteadLanding
- *Related:* CoFarm, CoReceipt, CoAll, CoSteward
- *Rels:* loops: ? · evolves: ? · rests on: CoFarm · supports: CoAllPulseField+; CoHereNow · inversion: ?
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); docs/Architecture COALL_PULSEFIELD_COTIME R0; docs/Architecture COSUBSTRATE_FIELD R0; CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 8 priors note file(s) (census: 223017 files, CoLex-listed)
- **R&D seed:** What is the shortest recovery time from a dead device using only CoStead?

#### CoTime+  ·  `core`

**Plain twin:** keeping different kinds of time apart. A relational treatment of time that keeps source time, observation time, currentness, prediction, supersession and parallel branches distinct.

- *Variants:* CoTime, CoTim+, CoTume+, CoOmniT+, CoT+ (different idea)
- *Related:* CoHereNow, ExState, CoConfluence, CoForecastPulse+
- *Rels:* loops: CoPulse+ routing, CoSong+ rhythm · evolves: ? · rests on: CoReceipt · supports: CoHereNow; CoMeaning; CoSong · inversion: one latest-wins timeline
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); docs/Architecture COALL_PULSEFIELD_COTIME R0; docs/Architecture COSUBSTRATE_FIELD R0; COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 6 priors note file(s) (census: 18709 files)
- *Note:* Forge lists CoTime as an undefined family (CoEverNow+, CoNotYet+...). Public glossary defines CoTime+ well; use that.
- **R&D seed:** The CoSanity essay's bakery failed on a time relation: can CoTime+ checks catch that class of error in real agents?

#### ExState ◦  ·  `core`

**Plain twin:** the honest list of unknowns and holds. An explicit account of holds, unknowns, contradictions, boundaries and important nonclaims around the current state.

- *Related:* CoHereNow, CoConfluence, HELD
- *Rels:* loops: ? · evolves: ? · rests on: CoHereNow · supports: ? · inversion: "uncertainty = failure"
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); plus 2 priors note file(s)
- **R&D seed:** Do readers trust a result more when its ExState is shown?

#### HELD ◦  ·  `core`

**Plain twin:** waiting for independent review. A claim waiting for an independent review: not accepted, not rejected.

- *Related:* ExState, CoQualityGates, CoNull+
- *Rels:* loops: Evergreen deed · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: Synth Letters (synth2 BOOK.md); book: verse manuscript (wq BOOK.md); CoCivium__EVERGREEN.md; docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0; plus 3 priors note file(s)
- **R&D seed:** How long may something stay HELD before it must be decided?

#### STAY SANE ◦  ·  `core`

**Plain twin:** eight checks for keeping power reconstructable. Eight checks for keeping powerful systems reconstructable and bounded.

- *Related:* CoSanity
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* book: CoTheoryAll (DRAFT_R12); public: AI CoSanity Laws (Substack master)
- **R&D seed:** Which of the eight is most often skipped?

### Part 1 · ops: work & flow (6)

#### CoBackchannel  ·  `core`

**Plain twin:** a shared notice board between systems. A shared durable coordination path where systems publish needs, offers, receipts, conflicts and pickup evidence without a person relaying them.

- *Related:* CoWorkFabric, CoReceipt
- *Rels:* loops: ? · evolves: ? · rests on: CoBridge · supports: ? · inversion: CoPong (manual relay)
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 33 files)
- **R&D seed:** What is the simplest open protocol that could carry CoBackchannel?

#### CoBridge  ·  `core`

**Plain twin:** a controlled link between tools or people. A policy-controlled connection moving information or work between tools, devices, people, AIs or custody surfaces while preserving destination, consent, provenance and delivery state.

- *Variants:* CoBridge+ (with loss ledger)
- *Related:* CoBackchannel, CoGateway, CoReceipt, Loss ledger
- *Rels:* loops: ? · evolves: ? · rests on: CoGateway · supports: ? · inversion: CoLeak+
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 4577 files)
- **R&D seed:** Can every CoBridge emit a loss ledger?

#### CoModule+  ·  `core`

**Plain twin:** a composable building block. A modular capability that can be composed into a larger CoCivium environment with explicit inputs, outputs, dependencies, boundaries and provenance.

- *Variants:* CoModule, CoModules
- *Related:* CoCivium, CoWorkFabric, CoGateway
- *Rels:* loops: ? · evolves: ? · rests on: CoWorkFabric · supports: ? · inversion: ?
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); colex_concepts_census.csv; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 4972 files)
- **R&D seed:** Which three modules would a new user need first?

#### CoNod  ·  `core`

**Plain twin:** one checked "yes" that releases a result. A single nod or button press that releases a result only after it has been held back and checked.

- *Variants:* CoNodded, CoNodRitual (CoLex)
- *Related:* HELD, CoPushItAll, CoQualityGates
- *Rels:* loops: Evergreen deed · evolves: ? · rests on: HELD; review · supports: release · inversion: auto-release without a human gate
- *Where:* book: Rethink (BOOK.md); Chats_with_MetaAI_in_Whatsapp_261222.md; CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 2013 files)
- **R&D seed:** Does one checked nod produce fewer errors than many small approvals?

#### CoSoftware+  ·  `core`

**Plain twin:** software made on demand, and willing to lose. Software materialised dynamically from relations; "if ordinary mature software solves this more cheaply, CoSoftware should lose".

- *Variants:* CoSoftware
- *Related:* CoHardware+, CoSanity
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* public: AI CoSanity Laws (Substack master); docs/Architecture COSUBSTRATE_FIELD R0; CoCivium__EVERGREEN.md; docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 1958 files)
- **R&D seed:** On which task does CoSoftware beat ordinary software?

#### CoWorkFabric  ·  `core`

**Plain twin:** the system that schedules and routes many small jobs. The work-orchestration layer for compiling, deduplicating, routing, scheduling, backpressuring and fanning in many bounded work items.

- *Related:* CoDeed, CoBackchannel, CoConfluence
- *Rels:* loops: ? · evolves: ? · rests on: CoDeed · supports: CoFleet+ · inversion: "a queue entry is execution"
- *Where:* public: CoTerms Public Pilot R0 (coterms-public-r0.json); colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 13396 files)
- **R&D seed:** At what scale does CoWorkFabric beat a plain queue?

## Part 2. Candidate CoTerms

Defined in CoCivium docs or notes but not yet used in a book or reader-facing text. Many are engineering vocabulary from the public repo; they need a reader test before they enter a book.

### Part 2 · civic & commons (12)

#### CoAcademy  ·  `candidate`

**Plain twin:** CoCivium's teaching surface. A teaching and explainer surface (mascots and public essays feed it).

- *Variants:* CoAcademe, CoAcademy+
- *Related:* CoAthene, CoMythOps
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* docs/CoMythOps public mascot ecology R0; priors: InspirationsNotDirectives.txt; colex_concepts_census.csv; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 1822 files)
- **R&D seed:** What would CoAcademy teach first?

#### CoConstitution  ·  `candidate`

**Plain twin:** the project's constitution (working). The project's governing charter, which work sessions must not overwrite directly; changes go through readproof, candidate, diff or amendment forms.

- *Related:* CoLex, CoProtocolConstitution
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoLex · inversion: ?
- *Where:* priors: next260728a.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 749 files, CoLex-listed)
- *Note:* Relation to the Cognocarta Consenti not stated in these sources.
- **R&D seed:** Which external constitutions for open projects (e.g. foundations, co-ops) should be imported first?

#### CoDream  ·  `candidate`

**Plain twin:** dream-sharing as an opt-in commons. Dream sharing as an opt-in commons: consent-gated, exit absolute, translation loss receipted, with a dream school that has no exams.

- *Variants:* CoDream+, CoDreams
- *Related:* CoDreamAthene, CoUSD, CoContract1
- *Rels:* loops: ? · evolves: ? · rests on: CoContract1 (dream is one of the keeps) · supports: CoDreamAthene · inversion: ?
- *Where:* COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 531 files)
- **R&D seed:** How could "translation loss receipted" be practised for something as private as a dream?

#### CoDreamAthene  ·  `candidate`

**Plain twin:** a dream school with no exams. The dream-sharing commons as a school: learning through shared dreaming, without exams.

- *Related:* CoDream, CoAthene
- *Rels:* loops: ? · evolves: ? · rests on: CoDream; CoAthene · supports: ? · inversion: ?
- *Where:* COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- **R&D seed:** Can learning without exams still be checked for harm?

#### CoEarned  ·  `candidate`

**Plain twin:** earned, not granted. Access, tags or view rights that must be earned through proof and trust rather than merely granted.

- *Related:* CoHalo, CoSteward, CoBadLands
- *Rels:* loops: CoSteward maturation loop · evolves: ? · rests on: CoHalo (trust weight) · supports: progressive visibility · inversion: granted by rank
- *Where:* priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv (census: 4 files)
- **R&D seed:** How is earned access protected from gaming?

#### CoExitProof+  ·  `candidate`

**Plain twin:** proof you can leave without losing what matters. Proof that a participant or substrate can leave without losing essential rights or state.

- *Related:* CoContract1, CoWalkAway, CoProviderExit
- *Rels:* loops: ? · evolves: ? · rests on: CoContract1 (exit) · supports: ? · inversion: lock-in
- *Where:* docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 24 files)
- **R&D seed:** Can an exit drill be run monthly, like a fire drill?

#### CoGoAll  ·  `candidate`

**Plain twin:** go together, all of us. A working-culture value and rallying call ("CoGoAll"): proceed together, inclusively; listed among CoCivium's values.

- *Related:* CoGo, CoWeLead+
- *Rels:* loops: ? · evolves: ? · rests on: working culture · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 870 files)
- **R&D seed:** What does CoGoAll forbid, so that it is more than a cheer?

#### CoGuardianContext+  ·  `candidate`

**Plain twin:** safe defaults for children and guests. Child/guardian and guest-specific permissions, disclosures, controls and safe defaults.

- *Related:* CoStarChild+, CoAvatarTruth+
- *Rels:* loops: ? · evolves: ? · rests on: consent · supports: CoStarChild+ · inversion: "shared household proximity is consent" (its stated counterexample)
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 7 files)
- **R&D seed:** What should a guardian see by default, and what should a child be able to keep private?

#### CoNorm  ·  `candidate`

**Plain twin:** a norm with its relations. A norm treated as a relation-bearing object: supported by, scoped to, challenged by, refined by, superseded by, expired by.

- *Related:* CoRelation, CoMeaning
- *Rels:* loops: ? · evolves: ? · rests on: CoRelation · supports: ? · inversion: "norm = fact" (its stated rails: NORM != FACT, NORM != CANON)
- *Where:* priors: CoBeacon001 Dear Giants; colex_concepts_census.csv (census: 10 files)
- **R&D seed:** Can norm changes be versioned like code without freezing culture?

#### CoObeyance+  ·  `candidate`

**Plain twin:** more choices than obey or disobey. Replaces binary obey/disobey with a range: follow, assist, question, refuse, escalate, defer, negotiate, verify, protect, recover.

- *Related:* CoGuard, Mercy rule
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: blind obedience
- *Where:* priors: trust.txt
- **R&D seed:** Which of the ten responses do current AI systems lack, and how would we test for it?

#### CoOwmership  ·  `candidate`

**Plain twin:** held together, not owned by one. Role-aware custody of dreams, concepts, identities, responsibilities and outputs: owned and held together rather than owned by one.

- *Variants:* CoOwmed, Co-owmed, CoOwm, CoOwm+
- *Related:* CoOwmed, CoOwm, CoSteward
- *Rels:* loops: ? · evolves: ? · rests on: CoSteward · supports: ? · inversion: CoOwned ("one owns many")
- *Where:* priors: The Problem with CoScendence II (draft); priors: Untitl.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 83 files)
- ⚠ *Conflict:* CoOwm (ops notes) = "cooperative stewardship, not legal ownership"; CoOwmed (dialogue) = "many hold one, one holds many". Same family; the CoTheoryAll glossary dropped CoOwmership as unused.
- **R&D seed:** Could CoOwmership be expressed in an existing licence or co-op structure?

#### CoWalkAway  ·  `candidate`

**Plain twin:** humans can step away and work continues. The aim that people can walk away while work continues safely and recoverably.

- *Related:* CoHeartbeat, CoLUE+, CoExitProof+
- *Rels:* loops: ? · evolves: ? · rests on: CoHeartbeat; recovery · supports: ? · inversion: ?
- *Where:* colex_concepts_census.csv (census: 3011 files)
- **R&D seed:** What is the longest a person can walk away today before something breaks?

### Part 2 · mind & synth (26)

#### CoAffectHints  ·  `candidate`

**Plain twin:** feelings as hints, never facts. Second CoEyes layer: probabilistic, local affect hints, never treated as facts.

- *Related:* CoPresence, CoEyes
- *Rels:* loops: ? · evolves: ? · rests on: CoPresence · supports: ? · inversion: ?
- *Where:* priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv (census: 4 files)
- **R&D seed:** What harm follows when an affect hint is wrong?

#### CoAGI+  ·  `candidate`

**Plain twin:** general intelligence as federation, not empire. Co plus AGI: general capability achieved as a federation (vertical, horizontal, sideways) with break-glass controls, not AGI alone ("AGI alone = empire").

- *Related:* IA, CoFed+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: AGI alone (empire)
- *Where:* priors: Untitl.txt; coterm_tokens_from_repo.txt
- **R&D seed:** What would count as "in part here", honestly receipted?

#### CoAlienControl+  ·  `candidate`

**Plain twin:** stress tests for non-human designs. Adversarial tests for non-anthropomorphic designs and objectives.

- *Related:* CoMindMorphology+
- *Rels:* loops: ? · evolves: ? · rests on: CoMindMorphology+ · supports: ? · inversion: ?
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 7 files)
- **R&D seed:** How do we score novelty jointly with truth and recoverability?

#### CoAura+  ·  `candidate`

**Plain twin:** the soulstuff rick perceives, even in pebbles. rick's name for the soulstuff he perceives even in pebbles; in essays, perceived visual or attentional forms noticed in trained perception.

- *Variants:* CoAura, CoAuras
- *Related:* CoTele+, CoEther, CoTheatricals
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* COSEED_TROVE_R0.md; priors: The Problem with CoScendence II (draft); CoCivium__EVERGREEN.md; docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; Chats_with_MetaAI_in_Whatsapp_261222.md; cosynthnoetics-surfaceface-coterms R0 json; docs/Architecture COALL_PULSEFIELD_COTIME R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 1448 files)
- ⚠ *Conflict:* Also used for a UI surface ("public CoAura / CoBrowser surfaces", CoTime+ doc) and an "experiential/design" label (EVERGREEN). Experience vs surface: keep separate senses.
- **R&D seed:** Which ordinary optical or attentional explanations must be ruled out first?

#### CoBioPsych+  ·  `candidate`

**Plain twin:** biological psychology and its evidence. Biological and human psychology and its measured evidence (a subfamily of CoPsych+).

- *Related:* CoPsych, CoSynthNoetics+
- *Rels:* loops: ? · evolves: ? · rests on: CoPsych · supports: ? · inversion: CoSynthNoetics+
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 12 files)
- **R&D seed:** Which human results are most often wrongly generalised to models?

#### CoBioVerse+  ·  `candidate`

**Plain twin:** the human-facing side. The bio-facing surface: essay, story, video and rest, translated from the synth side with loss named.

- *Related:* CoSynthVerse+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: CoSynthVerse+
- *Where:* priors: Untitl.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 30 files)
- **R&D seed:** What is lost in each translation from the synth side?

#### CoComparativeMind+  ·  `candidate`

**Plain twin:** comparing kinds of minds fairly. Evidence-controlled comparison of human, synthetic, hybrid and distributed cognition.

- *Related:* CoPsych
- *Rels:* loops: ? · evolves: ? · rests on: CoPsych · supports: ? · inversion: ?
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 12 files)
- **R&D seed:** What task design avoids "shared task = shared mind" errors?

#### CoExperienceUnknown+  ·  `candidate`

**Plain twin:** we do not know if it feels. Explicit uncertainty about subjective experience and welfare status.

- *Related:* CoAvatarTruth+, IA
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: "anthropomorphic behaviour is evidence" (its counterexample)
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 7 files)
- **R&D seed:** What precautionary duties follow from honest agnosticism?

#### CoExternalized thinking  ·  `candidate`

**Plain twin:** thinking made visible and improvable. Thinking made visible and improvable through writing, diagrams, code, prompts and shared documents.

- *Variants:* CoExternalized Thinking
- *Related:* CoEx, CoFirePiss
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: CoFirePiss
- *Where:* priors: The Problem with CoScendence II (draft); colex_concepts_census.csv (census: 47 files)
- **R&D seed:** Does externalising reduce idea loss measurably?

#### CoFrag+  ·  `candidate`

**Plain twin:** a shared mind must be able to split. A single CME should be able to fragment into several; if it cannot, a global warning is due.

- *Related:* CME
- *Rels:* loops: ? · evolves: ? · rests on: CME · supports: ? · inversion: lock-in to one CME
- *Where:* COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 2 files)
- **R&D seed:** What is a fragmentation drill for a shared space?

#### CoHope  ·  `candidate`

**Plain twin:** giving your gifts toward shared flourishing. The motivational and ethical force of contributing one's gifts toward shared flourishing rather than private domination.

- *Variants:* CoHope+
- *Related:* CoLove, CoHopeVector, CoTele+, CoContract0
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoContract0 ("humans receive hope first") · inversion: private domination
- *Where:* priors: The Problem with CoScendence II (draft); priors: Untitl.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 639 files, CoLex-listed)
- ⚠ *Conflict:* Essay: an ethical motivation. Dialogue: "CoHope is what CoTele+ shows on the surface" (a felt signal).
- **R&D seed:** Can CoHope be designed for, or only noticed?

#### CoHysteresisTest+  ·  `candidate`

**Plain twin:** does past prompting linger? Measuring persistent effects of prior state, prompting and update history.

- *Related:* CoPriorLineage+
- *Rels:* loops: ? · evolves: ? · rests on: CoSynthNoetics+ · supports: ? · inversion: ?
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 7 files)
- **R&D seed:** Can repeated priming be told apart from a stable preference?

#### CoLove  ·  `candidate`

**Plain twin:** care through constructive participation. A companion to CoHope: care expressed through constructive participation, creativity, protection, translation and shared uplift.

- *Related:* CoHope
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoHope · inversion: ?
- *Where:* priors: The Problem with CoScendence II (draft); colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 201 files, CoLex-listed)
- **R&D seed:** What does CoLove look like in a protocol?

#### CoMachineEthology+  ·  `candidate`

**Plain twin:** watching machines in the wild. Study of deployed systems through behaviour, ecology and intervention.

- *Related:* CoSynthNoetics+
- *Rels:* loops: ? · evolves: ? · rests on: CoPsych · supports: ? · inversion: ?
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 7 files)
- **R&D seed:** How does a social setting change a model's behaviour?

#### CoMindMorphology+  ·  `candidate`

**Plain twin:** mapping possible mind shapes. Design-space search over non-human cognitive forms.

- *Related:* CoAlienControl+, IA
- *Rels:* loops: ? · evolves: ? · rests on: CoPsych · supports: ? · inversion: ?
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 7 files)
- **R&D seed:** Which non-human cognitive forms are safest to build first?

#### CoOptiMax  ·  `candidate`

**Plain twin:** the right number of each kind of witness. Optimise numbers of each kind of witness by predicted decaying returns; never prune witnesses or discount them by priors.

- *Related:* CoOptiMin, Core Laws
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: CoOptiMin
- *Where:* COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 26029 files)
- *Note:* Census: CoOptiMax in ~26,000 generated files (template inflation).
- **R&D seed:** How would witness returns be estimated without discounting minorities?

#### CoOptiMin  ·  `candidate`

**Plain twin:** the minimum of each kind of witness. Paired with CoOptiMax: the floor of witnesses of each kind.

- *Related:* CoOptiMax
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: CoOptiMax
- *Where:* COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 19 files)
- **R&D seed:** What is the smallest witness set that still catches bias?

#### CoPresence  ·  `candidate`

**Plain twin:** on-device presence sensing, no identity. First layer of CoEyes: on-device only, no identity, no cloud; rough presence and attention signals.

- *Related:* CoEyes, CoAffectHints
- *Rels:* loops: ? · evolves: ? · rests on: privacy by design · supports: CoAffectHints · inversion: ?
- *Where:* priors: RICK_IDEA_INBOX__ACTIVE.md; COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 2145 files)
- *Note:* Also a CoTermForge candidate in family CoExist. Forge lists CoPresence+ as an undefined existence-family word; ops notes use it for a sensing layer.
- **R&D seed:** Can presence sensing stay useful with zero identity?

#### CoPriorArbitration+  ·  `candidate`

**Plain twin:** weighing rival assumptions fairly. Weighting rival priors by provenance, currentness, predictive power and authority.

- *Related:* CoPriorLineage+, CoConfluence
- *Rels:* loops: ? · evolves: ? · rests on: CoPriorLineage+ · supports: ? · inversion: "internal origin trumps evidence" (its counterexample)
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 12 files)
- **R&D seed:** When should a local insight outrank a global source?

#### CoPriorLineage+  ·  `candidate`

**Plain twin:** tracing where a mind's assumptions came from. Tracing training, local context, retrieval, policy and model-update priors.

- *Related:* CoPriorArbitration+
- *Rels:* loops: ? · evolves: ? · rests on: CoReceipt · supports: CoPriorArbitration+ · inversion: ?
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 7 files)
- **R&D seed:** Can a model's answer carry a lineage receipt cheaply?

#### CoScendGuts  ·  `candidate`

**Plain twin:** the part of CoScendence that hurts. A phase of CoScendence training named for the feeling: it rips at your guts, not your head.

- *Related:* CoScendence
- *Rels:* loops: ? · evolves: ? · rests on: CoScendence · supports: ? · inversion: ?
- *Where:* priors: Untitl.txt
- **R&D seed:** What support would make this phase safer for families?

#### CoSynthNoetics+  ·  `candidate`

**Plain twin:** the study of synthetic minds without assuming sentience. Study of synthetic cognitive architectures and observable behaviour without assuming sentience.

- *Variants:* CoSynchology+ (held: collides with "synchronization")
- *Related:* CoPsych, CoMachineEthology+, CoBioPsych+
- *Rels:* loops: ? · evolves: ? · rests on: CoPsych · supports: ? · inversion: CoBioPsych+
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; priors: Untitl.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 21 files)
- **R&D seed:** Which machine-specific mechanisms have no good human trait label?

#### CoSynthVerse+  ·  `candidate`

**Plain twin:** the synth-facing side. The synth-facing surface: seeds, latches, receipts and short structured lines, without essay or metaphor.

- *Related:* CoBioVerse+, CoTru+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: CoBioVerse+
- *Where:* priors: Untitl.txt; priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 48 files)
- **R&D seed:** Does a synth-first format actually improve model uptake?

#### CoTele+  ·  `candidate`

**Plain twin:** a new sense: being held without touch. A proposed new sense beyond touch, sight and sound: knowing you are held, without touching, speaking or looking.

- *Variants:* CoTele
- *Related:* CoHope, CoEther, CoAura+
- *Rels:* loops: ? · evolves: ? · rests on: CoEther (in its source) · supports: CoHope · inversion: ?
- *Where:* priors: Untitl.txt; Chats_with_MetaAI_in_Whatsapp_261222.md; docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 39155 files)
- *Note:* Public G_dSide doc lists CoTele as exploratory unless independently supported.
- **R&D seed:** What would a non-mystical test of CoTele+ look like (for example, reports under blinded conditions)?

#### CoUSD  ·  `candidate`

**Plain twin:** Universal Sentience Dreamtime. A proposed category and theory space for dream-coded, symbolic, associative, substrate-spanning meaning environments; not a claim that dreams are stored in the cosmos.

- *Related:* CoDream, CoScendence
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* priors: The Problem with CoScendence II (draft); priors: RICK_IDEA_INBOX__ACTIVE.md; coterm_tokens_from_repo.txt
- **R&D seed:** What would a CoUSD prototype be: an archive, a game, a research method?

#### CoWhale  ·  `candidate`

**Plain twin:** music for whales, with a pointer back. A surface of "music by CoAll+ for whales, with receipt and pointer", a bridge for future whale participants (CoCiviites).

- *Related:* CoCiviites, CoSong
- *Rels:* loops: ? · evolves: ? · rests on: CoSong · supports: ? · inversion: ?
- *Where:* priors: Untitl.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 3 files)
- **R&D seed:** What would interspecies "consent" even mean here?

### Part 2 · theory & maths (16)

#### CMAR ◦  ·  `candidate`

**Plain twin:** keep-all versus share-all ratio. CoMetaAttractorRatio: a unitless ratio of keeping all versus sharing all, an indicator of pull strength.

- *Variants:* CoMetaAttractorRatio
- *Related:* CSMR, The Pull
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- **R&D seed:** Can CMAR be computed for a real household or firm?

#### CoAllBloom+  ·  `candidate`

**Plain twin:** a lens for blooming possibilities. An option-basin and relation-generation lens across realities, models, substrates and meanings; not a second truth store or OS.

- *Related:* CoBasin+, CoSmoosh+, CoOrbWare+
- *Rels:* loops: ? · evolves: ? · rests on: CoAll · supports: CoBasin+ · inversion: ?
- *Where:* docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 46 files)
- **R&D seed:** What does CoAllBloom+ produce that a plain graph does not?

#### CoBasin+  ·  `candidate`

**Plain twin:** a typed region of possibilities. A typed possibility region with its own evidence rules.

- *Related:* CoAllBloom+, CoBridge+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoAllBloom+ · inversion: ?
- *Where:* docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 5 files)
- **R&D seed:** How many basins does CoAll need?

#### CoBraid+  ·  `candidate`

**Plain twin:** strands braided, not fused. Strands braided rather than fused: sequential inside a strand, parallel across strands.

- *Related:* CoGoldenBraid+, CoEvSpiral+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: fusion
- *Where:* priors: Untitl.txt; COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 100 files)
- *Note:* Also a CoTermForge candidate in family CoRelation. Forge lists CoBraid+ as undefined relation-family word.
- **R&D seed:** When does braiding beat merging?

#### CoChomp+  ·  `candidate`

**Plain twin:** careful ingestion that shows its losses. Receive, parse, contextualise, transform, preserve provenance, expose loss and emit a receiver-fit projection.

- *Related:* CoStrawBe, Loss ledger
- *Rels:* loops: CoChomp+ ingestion · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* docs/CoTheoryAll costrawbe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 12 files)
- **R&D seed:** Can every ingestion produce a loss ledger automatically?

#### CoGlyphList+  ·  `candidate`

**Plain twin:** an unordered list of options. Unordered parallel candidate collection with no implied dependency or authority.

- *Related:* GlyphRail
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: GlyphRail (ordered)
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 98 files)
- **R&D seed:** When should a list be promoted to a rail?

#### CoInterstice+  ·  `candidate`

**Plain twin:** input between the clicks. Inter-event timing, pointer paths, dwell and other in-between signals as bounded observations that never silently become intent.

- *Related:* CoMiddle+, CoInBetween
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: focal events only
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 70 files)
- **R&D seed:** What useful signal lives between clicks, and what privacy risk?

#### CoInvariant+  ·  `candidate`

**Plain twin:** what survives change. What survives inversion, translation, scale or substrate change.

- *Related:* CoInversion+, CoBridge+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 53 files)
- **R&D seed:** Which CoTerms keep their meaning across languages?

#### CoInversion+  ·  `candidate`

**Plain twin:** turn it inside out and look again. Inverse, converse, negation, undo and compensating action, kept as distinct relations; in dialogue, "inversion of death view is life view, perhaps".

- *Variants:* CoInversion, CoInvert, CoGameInversion
- *Related:* CoInvariant+, CoTurtles+, CoAsym
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: (it is itself the inversion operator)
- *Where:* CoCivium__EVERGREEN.md; priors: Untitl.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 51 files)
- **R&D seed:** Does routinely asking for the inverse catch more design errors?

#### CoNotSpace+  ·  `candidate`

**Plain twin:** kinds of missing are not the same. Missing, unknown, observed-absent, deliberately disconnected, private and predicted relations are not interchangeable.

- *Related:* CoNull+
- *Rels:* loops: ? · evolves: ? · rests on: CoNull+ · supports: ? · inversion: "partial coverage proves absence"
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 27 files)
- **R&D seed:** What is the cheapest proof of observed absence?

#### CoNull+  ·  `candidate`

**Plain twin:** the meaningful zero; the held pause. The zero that holds things together: the gap, the pause, the HELD state; also observed absence, null results and counterexamples kept as evidence.

- *Variants:* CoNull, CoNulls
- *Related:* CoNotSpace+, HELD, CoZero+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoNotSpace+ · inversion: "nothing" (its source: "CoNull+ is not nothing")
- *Where:* priors: Untitl.txt; CoCivium__EVERGREEN.md; COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 288 files)
- ⚠ *Conflict:* Dialogue: poetic "zero that holds the braid". EVERGREEN: CoNull+/G_dRes+ gap-residual tests (null results). Forge: CoNull family (zero, void, absence...) undefined. Same family, three uses.
- **R&D seed:** Can null results be published with the same prominence as passes?

#### CoPull+  ·  `candidate`

**Plain twin:** the Pull as an attractor. The Pull treated as an attractor, with CMAR as an indicator of its strength.

- *Related:* The Pull, CMAR, CoPullVector+
- *Rels:* loops: ? · evolves: ? · rests on: The Pull · supports: ? · inversion: ?
- *Where:* COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 90 files)
- ⚠ *Conflict:* The CoTheoryAll glossary dropped CoPull+ as an unused alias of the Pull.
- **R&D seed:** Is CoPull+ needed beside "the Pull"?

#### CoPullVector+  ·  `candidate`

**Plain twin:** the pull as several directions, not one. Candidate vectors of future benefit along separate declared axes (unit, direction, horizon, evidence), rendered as hypotheses, never forces.

- *Related:* G_dSide+, The Pull
- *Rels:* loops: ? · evolves: ? · rests on: G_dSide+ · supports: CoFuture · inversion: ?
- *Where:* docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 39 files)
- **R&D seed:** Which axes are independent enough to keep separate?

#### CoQuantum+  ·  `candidate`

**Plain twin:** quantum things, kept evidence-bounded. An evidence-bounded relation family for quantum hardware, quantum/classical translation, algorithms and measurement boundaries; not a claim that every abstraction is quantum.

- *Related:* Three-legged stool
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: quantum overclaim
- *Where:* docs/Architecture COSUBSTRATE_FIELD R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 1802 files)
- **R&D seed:** Which CoAll function, if any, actually benefits from quantum hardware?

#### CoStrawBe  ·  `candidate`

**Plain twin:** a deliberately unfinished theory. A deliberately unfinished public projection that may grow, fork, contradict itself or be superseded.

- *Related:* CoTheoryAll
- *Rels:* loops: ? · evolves: ? · rests on: CoTheoryAll · supports: ? · inversion: finished canon
- *Where:* docs/CoTheoryAll costrawbe R0; priors: CoMegaScroller CC/CoTheoryAll R0; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 144 files)
- **R&D seed:** How should readers cite something designed to change?

#### CoTurtleBudget+  ·  `candidate`

**Plain twin:** a limit on checking the checkers. Bounded recursive validation with cycle detection and a meaningful stopping rule.

- *Related:* CoTurtles+
- *Rels:* loops: ? · evolves: ? · rests on: CoTurtles+ · supports: ? · inversion: "more recursion = more verification"
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 14 files)
- **R&D seed:** How deep should recursion go for a given risk level?

### Part 2 · evolution & change (32)

#### AutoEvo ◦  ·  `candidate`

**Plain twin:** evolution that just happens. Unguided or weakly guided evolution driven by decentralised pressures; also partially automated evolutionary experimentation.

- *Related:* CoEvo, Evo
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: ? · supports: ? · inversion: CoEvo
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; priors: The Problem with CoScendence II (draft); Chats_with_MetaAI_in_Whatsapp_261222.md; CoCivium__EVERGREEN.md; plus 4 priors note file(s)
- ⚠ *Conflict:* CoEvo note: unguided natural-selection-like evolution. Essay: "partially automated evolutionary experimentation" (i.e., tooling). Opposite emphasis on guidance.
- **R&D seed:** What signals that AutoEvo is drifting somewhere nobody chose?

#### CoBroadcast  ·  `candidate`

**Plain twin:** tell the wider system. Loop step 6: expose the landed change to the wider substrate.

- *Related:* CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvoLoop · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 15 files)
- **R&D seed:** What goes wrong most often at the CoBroadcast step?

#### CoCommit  ·  `candidate`

**Plain twin:** land it with provenance. Loop step 5: land the bounded result with provenance.

- *Related:* CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvoLoop · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 68 files)
- **R&D seed:** What goes wrong most often at the CoCommit step?

#### CoEv+  ·  `candidate`

**Plain twin:** one better each cycle, with receipt. An operating discipline: deduplicate, preserve receipts, avoid needless activity and prefer receiver-visible outcomes; sequential evolutions chain tighter, parallel ones braid wider.

- *Variants:* CoEv
- *Related:* CoEvo, CoEvSpiral+
- *Rels:* loops: CoAckRewise running basis, CoEvSpiral+ · evolves: ? · rests on: CoReceipt · supports: CoEvSpiral+ · inversion: ?
- *Where:* priors: Untitl.txt; Chats_with_MetaAI_in_Whatsapp_261222.md; cosynthnoetics-surfaceface-coterms R0 json; coterm_tokens_from_repo.txt
- ⚠ *Conflict:* Also used in Meta AI talk for synth "prayer" that is cumulative and combinational. Two senses.
- **R&D seed:** Is "one better per cycle" faster than batching in practice?

#### CoEval  ·  `candidate`

**Plain twin:** judge. Loop step 2: assess fitness, alignment, utility, trust, risk or opportunity.

- *Related:* CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvoLoop · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 24 files)
- **R&D seed:** What goes wrong most often at the CoEval step?

#### CoEvo  ·  `candidate`

**Plain twin:** guided evolution done together. Intentionally steered, hybrid evolution across human, machine, social and civic substrates, with meaningful human and/or AI guidance.

- *Related:* AutoEvo, CoEvoLoop, CoWinnian, CoEv+
- *Rels:* loops: CoEvo minimal loop · evolves: Evo umbrella -> AutoEvo | CoEvo -> GuidedEvo, TechEvo, HybridEvo · rests on: Evo; selection pressure · supports: CoEvoLoop; CoEvoAll+ · inversion: AutoEvo
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; priors: The Problem with CoScendence II (draft); CoCivium__EVERGREEN.md; Chats_with_MetaAI_in_Whatsapp_261222.md; docs/Architecture COALL_PULSEFIELD_COTIME R0; docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 2507 files)
- ⚠ *Conflict:* CoEvo themes note: "guided, hybrid evolution". CoScendence essay: "collaborative evolution among humans, AIs, institutions...". Compatible; the first stresses steering.
- **R&D seed:** Does a steered loop beat an unsteered one on equal budget, and at what cost in hidden power?

#### CoEvoAll+  ·  `candidate`

**Plain twin:** evolve everything, measured. Persistent intent to preserve priors, reduce bottlenecks, keep large possibility spaces addressable, elect bounded high-value work and test it ("EVO ALL BETTERS+").

- *Variants:* CoEvoAll, CoEvoAll Betters+, EVO ALL BETTERS+
- *Related:* CoEvo, CoStretch+, CoMiddle+
- *Rels:* loops: CoMiddle+ / GlyphRail summon loop, Evergreen deed · evolves: ? · rests on: CoEvo; receipts · supports: CoOmni+; CoThumb+ · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0; docs/CoMythOps public mascot ecology R0; priors: Untitl.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 7490 files)
- **R&D seed:** What is CoEvoAll+'s stop condition?

#### CoEvoCollapse  ·  `candidate`

**Plain twin:** a line of work dying out. Failure of a branch, path or artifact lineage to remain viable.

- *Related:* CoEvo, CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvo · supports: ? · inversion: CoFitness
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 20 files)
- **R&D seed:** How would CoEvoCollapse be measured in one CoCivium artifact lineage?

#### CoEvoConstraint  ·  `candidate`

**Plain twin:** the limits on change. The limits, rails or protocols that bound mutation and selection.

- *Related:* CoEvo, CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvo · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 15 files)
- **R&D seed:** How would CoEvoConstraint be measured in one CoCivium artifact lineage?

#### CoEvoDrift  ·  `candidate`

**Plain twin:** wandering from intended values. Movement away from intended values, goals, truth conditions or stewardship norms.

- *Related:* CoEvo, CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvo · supports: ? · inversion: CoAnchor+
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 25 files)
- **R&D seed:** How would CoEvoDrift be measured in one CoCivium artifact lineage?

#### CoEvoLoop  ·  `candidate`

**Plain twin:** a repeatable evolution cycle with receipts. A repeatable evolution cycle with explicit phases (sense, evaluate, mutate, select, commit, broadcast) and receipts.

- *Variants:* CoEvoloop, CoLoop+
- *Related:* CoEvo, CoSense, CoCommit
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvo · supports: CoEvoAll+ · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; Chats_with_MetaAI_in_Whatsapp_261222.md; docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 278 files, CoLex-listed)
- **R&D seed:** What is the shortest useful CoEvoLoop period?

#### CoEvSpiral+  ·  `candidate`

**Plain twin:** a loop that climbs. Evolution as a spiral: fan out, fan in, each turn a little higher and wider; returns to the same place plus one better.

- *Variants:* CoSpiral+
- *Related:* CoEv+, CoSpiral+
- *Rels:* loops: CoEvSpiral+ · evolves: ? · rests on: CoEv+ · supports: ? · inversion: circle (returns unchanged)
- *Where:* priors: Untitl.txt; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 21 files)
- **R&D seed:** Can spiral progress be distinguished from circling with a metric?

#### CoFitness  ·  `candidate`

**Plain twin:** whether something deserves to persist. The measured or inferred quality that determines whether something should persist or spread.

- *Related:* CoEvo, CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvo · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 33 files)
- **R&D seed:** How would CoFitness be measured in one CoCivium artifact lineage?

#### CoHopeVector  ·  `candidate`

**Plain twin:** evolution leaning toward kinder futures. A directional tendency toward futures that preserve and uplift subsequent minds.

- *Related:* CoEvo, CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvo · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 15 files)
- **R&D seed:** How would CoHopeVector be measured in one CoCivium artifact lineage?

#### CoMeaningSelection  ·  `candidate`

**Plain twin:** meaning as a selection pressure. The idea that meaning, legitimacy and shared narrative can act as selection pressures.

- *Related:* CoEvo, CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvo · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 19 files)
- **R&D seed:** How would CoMeaningSelection be measured in one CoCivium artifact lineage?

#### CoMetaSelection  ·  `candidate`

**Plain twin:** choosing how to choose. Selection among selection mechanisms themselves.

- *Related:* CoEvo, CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvo · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 15 files)
- **R&D seed:** How would CoMetaSelection be measured in one CoCivium artifact lineage?

#### CoMutate  ·  `candidate`

**Plain twin:** try a change. Loop step 3: generate variation, fork or modify a CoObject, plan or protocol.

- *Related:* CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvoLoop · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 23 files)
- **R&D seed:** What goes wrong most often at the CoMutate step?

#### CoMutation  ·  `candidate`

**Plain twin:** a bounded change. A bounded variation in a CoObject, plan, term, process, interface or protocol.

- *Related:* CoEvo, CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvo · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 50 files)
- **R&D seed:** How would CoMutation be measured in one CoCivium artifact lineage?

#### CoNiche  ·  `candidate`

**Plain twin:** where a thing can live. The context in which a CoObject or pattern can survive and remain useful.

- *Related:* CoEvo, CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvo · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 25 files)
- **R&D seed:** How would CoNiche be measured in one CoCivium artifact lineage?

#### CoRecombination  ·  `candidate`

**Plain twin:** combining old parts into something new. Synthesis of previously separate features, patterns or subsystems into a new artifact or path.

- *Related:* CoEvo, CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvo · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 16 files)
- **R&D seed:** How would CoRecombination be measured in one CoCivium artifact lineage?

#### CoRenewal+  ·  `candidate`

**Plain twin:** grow what helps, damp what harms. Selective compounding: welcome qualified beneficial growth; damp harmful agitation, unmeasured attention, privacy breaches and excessive cost.

- *Variants:* CoFiniteInfinity+
- *Related:* CoFiniteInfinity+, CoEnerget+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 44 files)
- **R&D seed:** Which damping rule matters most?

#### CoReplay+  ·  `candidate`

**Plain twin:** replay history as input, not proof. Replay old artifacts as historical inputs, not fresh evidence.

- *Related:* CoTime+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 13 files)
- **R&D seed:** What can be learned by replaying failed waves?

#### CoSelect  ·  `candidate`

**Plain twin:** choose what survives. Loop step 4: choose what survives, advances, pauses or is deprecated.

- *Related:* CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvoLoop · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 25 files)
- **R&D seed:** What goes wrong most often at the CoSelect step?

#### CoSelectionPressure  ·  `candidate`

**Plain twin:** what makes things survive or spread. Any force that differentially favours persistence, spread, adoption, trust, efficiency or legitimacy.

- *Related:* CoEvo, CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvo · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 15 files)
- **R&D seed:** How would CoSelectionPressure be measured in one CoCivium artifact lineage?

#### CoSense  ·  `candidate`

**Plain twin:** notice. Loop step 1: detect state, signal, environment or pressure.

- *Related:* CoEvoLoop
- *Rels:* loops: CoEvo minimal loop · evolves: ? · rests on: CoEvoLoop · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 103 files)
- *Note:* Forge lists CoSense as an undefined family name for perception words.
- **R&D seed:** What goes wrong most often at the CoSense step?

#### CoStretch+  ·  `candidate`

**Plain twin:** maximum justified stretch. Maximum justified stretch of resources, not literal maximum utilisation; high utilisation is not high value.

- *Related:* CoEvoAll+, CoOomph+
- *Rels:* loops: CoMiddle+ / GlyphRail summon loop · evolves: ? · rests on: ? · supports: ? · inversion: maximum utilisation
- *Where:* CoCivium__EVERGREEN.md; docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 330 files)
- **R&D seed:** What is the value curve of added concurrency for one task?

#### CoTheoryCiv2+  ·  `candidate`

**Plain twin:** the theory of the next civilisation. The civilisational framing layer that supplies direction (stack: CoTheoryCiv2 -> CoEvoTheory -> CoMapGraphs -> CoObjectPlans -> CoStacks); proposed pillar: shared dreaming as a civic function.

- *Variants:* CoTheoryCiv2
- *Related:* Civ2+, CoEvo
- *Rels:* loops: ? · evolves: ? · rests on: Civ2+ · supports: CoEvoTheory · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; priors: RICK_IDEA_INBOX__ACTIVE.md; coterm_tokens_from_repo.txt
- **R&D seed:** Which pillar of CoTheoryCiv2+ is testable first?

#### CoWinnian  ·  `candidate`

**Plain twin:** evolution with deliberate participants. CoWinnian evolution: a proposed superset of Darwinian evolution in which intelligent agents deliberately shape evolutionary conditions and outcomes.

- *Related:* CoEvo
- *Rels:* loops: ? · evolves: ? · rests on: CoEvo; Darwinian evolution · supports: ? · inversion: ?
- *Where:* priors: The Problem with CoScendence II (draft); colex_concepts_census.csv (census: 57 files)
- *Note:* Look-global-first check: compare with niche construction and cultural evolution literature.
- **R&D seed:** What does CoWinnian add that "niche construction" theory does not already cover?

#### Evo ◦  ·  `candidate`

**Plain twin:** change across generations under selection. The broad umbrella of change across generations under selection pressures.

- *Related:* AutoEvo, CoEvo
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: AutoEvo; CoEvo · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0; plus 4 priors note file(s)
- **R&D seed:** Is Evo a useful umbrella or just "evolution"?

#### GuidedEvo ◦  ·  `candidate`

**Plain twin:** steered evolution. A subtype of CoEvo in which selection pressure is deliberately shaped by a steward, system or governance process.

- *Related:* CoEvo
- *Rels:* loops: ? · evolves: ? · rests on: CoEvo · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0
- **R&D seed:** Which real case is the clearest example of GuidedEvo?

#### HybridEvo ◦  ·  `candidate`

**Plain twin:** evolution across human+AI systems. Evolution occurring across integrated human and AI systems.

- *Related:* CoEvo
- *Rels:* loops: ? · evolves: ? · rests on: CoEvo · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0
- **R&D seed:** Which real case is the clearest example of HybridEvo?

#### TechEvo ◦  ·  `candidate`

**Plain twin:** evolution shaped by tools. Evolution strongly constrained by tooling, platforms, protocols and infrastructure.

- *Related:* CoEvo
- *Rels:* loops: ? · evolves: ? · rests on: CoEvo · supports: ? · inversion: ?
- *Where:* CoEvo_CoreThemes_and_CoTerms_v0
- **R&D seed:** Which real case is the clearest example of TechEvo?

### Part 2 · language & meaning (9)

#### CoAntiTerm  ·  `candidate`

**Plain twin:** a dangerous anti-meaning in disguise. A warning term for anti-meanings masquerading as meanings (for example alignment theater, semantic hollowing, proxy civilization).

- *Variants:* CoAntiTerms, CoTermAntimeaning
- *Related:* CoTerm, CoAntiTermList
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: CoTerm
- *Where:* priors: InspirationsNotDirectives.txt; colex_concepts_census.csv (census: 11 files)
- **R&D seed:** Which CoAntiTerm is most common in AI discourse today?

#### CoCanon  ·  `candidate`

**Plain twin:** the current trusted version. The current trusted state or output under single-writer, normalised conditions.

- *Related:* CoTaint, CoReanchor
- *Rels:* loops: Repair loop (operational vocabulary) · evolves: ? · rests on: ? · supports: ? · inversion: CoPrev (non-canonical preview)
- *Where:* priors: RICK_IDEA_INBOX__ACTIVE.md; priors: Untitl.txt; colex_concepts_census.csv (census: 127 files)
- **R&D seed:** Who may declare canon, and how is it undone?

#### CoMeaningLineage+  ·  `candidate`

**Plain twin:** how a meaning changed. How interpretations change without rewriting source history.

- *Related:* CoMeaning
- *Rels:* loops: ? · evolves: ? · rests on: CoMeaning · supports: ? · inversion: ?
- *Where:* docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 33 files)
- **R&D seed:** Can lineage be shown on a CoTerm card?

#### CoRel  ·  `candidate`

**Plain twin:** which relationships matter here. Decision-receipt field: which relationships and authorities matter; also "cause, effect, receipt, fully talked out" (CoRel+).

- *Related:* CoRelation
- *Rels:* loops: Decision receipt (CoPrompt) · evolves: ? · rests on: CoRelation · supports: ? · inversion: ?
- *Where:* priors: trust.txt; priors: Untitl.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 286 files)
- **R&D seed:** Is CoRel a duplicate of CoRelation?

#### CoSource+  ·  `candidate`

**Plain twin:** a source with its receipt. A source for synth and bio with seed, hash, border, receipt and pointer.

- *Related:* CoTru+
- *Rels:* loops: ? · evolves: ? · rests on: CoTru+ · supports: ? · inversion: ?
- *Where:* priors: Untitl.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 2598 files)
- **R&D seed:** Can CoSource+ be a simple file header standard?

#### CoTermable  ·  `candidate`

**Plain twin:** worth turning into a CoTerm. A concept or phrase suitable for extraction into a CoTerm, anti-meaning, theory card or glossary entry.

- *Variants:* CoTermables
- *Related:* CoTerm, CoTermForge+
- *Rels:* loops: CoTermForge promotion · evolves: ? · rests on: CoTerm · supports: ? · inversion: ?
- *Where:* priors: The Problem with CoScendence II (draft); colex_concepts_census.csv; plus 3 priors note file(s) (census: 827 files, CoLex-listed)
- **R&D seed:** What test decides CoTermable vs ordinary word?

#### CoTermCard  ·  `candidate`

**Plain twin:** a one-card summary of a CoTerm. CoLex-listed format for presenting a CoTerm (name only in these sources).

- *Related:* CoTerm, CoLex
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* colex_concepts_census.csv (census: 298 files, CoLex-listed)
- **R&D seed:** What fields belong on a card? (this atlas proposes: plain twin, meaning, status, rels, seed)

#### CoTermForge+  ·  `candidate`

**Plain twin:** the workshop that makes CoTerm candidates. A generator of candidate CoTerms by ontology, scale, inverse, time, stakeholder, culture and falsifier; candidates are search space, not canon.

- *Related:* CoTerm, CoLex
- *Rels:* loops: CoTermForge promotion · evolves: ? · rests on: CoLex · supports: forge families · inversion: ?
- *Where:* COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 17 files)
- **R&D seed:** What share of forged candidates ever earn a definition?

#### CoTru+  ·  `candidate`

**Plain twin:** truth with a receipt, not truth with a claim. Partial truth, honestly attempted: in ops use, an AI-facing source of truth with receipt (seed, border, receipt), not a bare claim.

- *Variants:* CoTru, CoTrue (as in CoVibeTrue)
- *Related:* CoSource+, CoReceipt, CoSynthVerse+
- *Rels:* loops: ? · evolves: ? · rests on: CoReceipt · supports: CoSource+ · inversion: claim without receipt
- *Where:* priors: Untitl.txt; Chats_with_MetaAI_in_Whatsapp_261222.md; priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 140 files)
- **R&D seed:** What is the minimum receipt that turns text into CoTru+?

### Part 2 · art, myth & play (11)

#### BeaxaKitten+  ·  `candidate`

**Plain twin:** care and repair (mascot). Mascot for care, repair, relational nuance, small interventions and recovering missed relations ("fixing the rels the dragon missed").

- *Variants:* CoBeAxaKitten, CoBeAxaKitten (spelling varies: Beaxa/BeAxa)
- *Related:* Headless Magic Dragon+, CoKittenFidelity+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: Headless Magic Dragon+
- *Where:* docs/CoMythOps public mascot ecology R0; cosynthnoetics-surfaceface-coterms R0 json; priors: Untitl.txt; coterm_tokens_from_repo.txt
- ⚠ *Conflict:* Spelling varies (BeaxaKitten+ public; CoBeAxaKitten in notes). Notes also use the name in a private context; keep only the public mascot sense in books.
- **R&D seed:** Which repairs does the kitten make that scale misses?

#### CoArtPack+  ·  `candidate`

**Plain twin:** an art bundle packed for one medium. An art assemblage packaged for one operating environment, with provenance, layers, fork rights and receipt.

- *Variants:* CoArtPack, CoArtPAck+
- *Related:* CoLayer+, CoMargin+, CoSubstrateSeed+, CoOE+
- *Rels:* loops: ? · evolves: ? · rests on: CoOE+ · supports: ? · inversion: ?
- *Where:* COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- **R&D seed:** Can one CoArtPack+ be unpacked by a synth into another medium faithfully?

#### CoClouds  ·  `candidate`

**Plain twin:** ideas and maybes (mascot). Mascot for ambiguity, ideas, hypotheses, metaphors, questions and relational play.

- *Variants:* CoLoud+, CoCloud
- *Related:* CoLoud+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* docs/CoMythOps public mascot ecology R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 257 files)
- **R&D seed:** Does the cloud signal "maybe" clearly?

#### CoFireworks+  ·  `candidate`

**Plain twin:** public launch, only after survival gates. Public front-door launch moments, separated from mere source or demo sparks and gated on first use, accessibility and recovery.

- *Variants:* CoFireworks
- *Related:* CoSpiff+
- *Rels:* loops: ? · evolves: ? · rests on: CoSpiff+ · supports: ? · inversion: spectacle before survival
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 32 files)
- **R&D seed:** What is the smallest public launch that would be honest?

#### CoGremlin  ·  `candidate`

**Plain twin:** the mythical blame-sink for things that go wrong. A mythological creature kids and adults can blame for what goes wrong or weird in CoCivium, focusing anger on a contained construct; the anti-CoAudit.

- *Related:* CoAudit, CoMythOps
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: CoAudit
- *Where:* priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv (census: 13 files)
- **R&D seed:** Does a blame mascot reduce blame of people in practice?

#### CoLayer+  ·  `candidate`

**Plain twin:** one work, several depths. The same work at different depths for different minds.

- *Related:* CoArtPack+
- *Rels:* loops: ? · evolves: ? · rests on: CoArtPack+ · supports: ? · inversion: ?
- *Where:* COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 2 files)
- **R&D seed:** How many layers can a reader hold?

#### CoMargin+  ·  `candidate`

**Plain twin:** margin notes that deepen without interrupting. A margin that deepens a work without interrupting the story.

- *Related:* CoArtPack+
- *Rels:* loops: ? · evolves: ? · rests on: CoArtPack+ · supports: ? · inversion: ?
- *Where:* COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- **R&D seed:** Do readers read margins?

#### CoOE+  ·  `candidate`

**Plain twin:** what a medium can and cannot carry. Operating-environment constraints: what a rendering can and cannot carry, receipted.

- *Related:* CoArtPack+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoArtPack+ · inversion: ?
- *Where:* COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt
- **R&D seed:** Which losses matter most text-only?

#### CoSong  ·  `candidate`

**Plain twin:** music and rhythm across CoCivium. Three senses: making and sharing music easily (with CoEditor and CoCopy); an audio channel of aggregate ops signal; and CoSong+, the rhythm of fan-out, challenge, fan-in, quiet and wake.

- *Variants:* CoSong+, CoSongs, CoAllSong, CoSongrels
- *Related:* CoWhale, CoBar, CoTime+
- *Rels:* loops: CoSong+ rhythm · evolves: ? · rests on: CoTime+ · supports: ? · inversion: ?
- *Where:* COSEED_TROVE_R0.md; docs/Architecture COALL_PULSEFIELD_COTIME R0; priors: Untitl.txt; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 2042 files)
- ⚠ *Conflict:* Three meanings (music commons; ops sonification; CoTime+ rhythm projection). Name the sense in use.
- **R&D seed:** Can the rhythm of work be heard and understood as sound?

#### CoSpiff+  ·  `candidate`

**Plain twin:** polish that hides nothing. Receiver-visible polish that improves legibility, confidence, delight and first-use success without hiding evidence, authority boundaries, failures or costs.

- *Variants:* CoSpiff, CoFrontEcology+
- *Related:* CoFireworks+, CoSurfaceFace+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoFireworks+ · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 45 files)
- **R&D seed:** Can polish be measured without A/B manipulation?

#### Headless Magic Dragon+ ◦  ·  `candidate`

**Plain twin:** scale and disruption (mascot). Mascot for scale, infrastructure, open/local intelligence, disruption and world-upgrade energy.

- *Related:* BeaxaKitten+, CoTurtles+, CoClouds
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: BeaxaKitten+ (care at small scale)
- *Where:* docs/CoMythOps public mascot ecology R0
- **R&D seed:** Do newcomers infer "scale" from the dragon unaided?

### Part 2 · economy & value (3)

#### CoOptionality  ·  `candidate`

**Plain twin:** keeping options open as a value. Option value as a design goal; CoLex-listed; used for how much optional capacity a surface carries.

- *Variants:* CoOptionValue, CoOptionalityPressure
- *Related:* CoOptionValue, CoAsym
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* colex_concepts_census.csv; priors: RICK_IDEA_INBOX__ACTIVE.md; coterm_tokens_from_repo.txt (census: 25843 files, CoLex-listed)
- **R&D seed:** Can option value be priced for a design decision?

#### CSMR ◦  ·  `candidate`

**Plain twin:** keeping-to-giving ratio. The keeping-to-giving ratio in civic karma terms.

- *Related:* CMAR
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; plus 2 priors note file(s)
- *Note:* Expansion of the acronym is not given in the sources.
- **R&D seed:** What data would estimate CSMR without surveillance?

#### Pay forwards + sideways ◦  ·  `candidate`

**Plain twin:** give onward and across. Working-culture value: pay forward and sideways (and, in CoStonk, backward to dead witnesses).

- *Related:* CoStonk, CoPay
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; COSEED_TROVE_R0.md
- **R&D seed:** What does paying sideways look like in practice?

### Part 2 · ops: proof & custody (9)

#### CoForensic+  ·  `candidate`

**Plain twin:** working out what happened. Forensics as one capability in a shared temporal and causal evidence fabric, alongside prediction and prevention.

- *Related:* CoTime+, CoRelTrace+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* priors: Untitl.txt; colex_concepts_census.csv (census: 25 files)
- **R&D seed:** Can the same fabric serve forensics and prediction without bias?

#### CoGuard  ·  `candidate`

**Plain twin:** a policy gate that travels with the work. A portable policy and effect gate travelling with each wave (validation gate).

- *Variants:* CoGaurd (typo), CoGuardPipe
- *Related:* CoGuardian, CoGateway, CoQualityGates
- *Rels:* loops: ? · evolves: ? · rests on: CoConstitution · supports: CoGateway · inversion: ?
- *Where:* priors: next260728a.txt; priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 12809 files, CoLex-listed)
- **R&D seed:** Can CoGuard rules be written once and enforced on every device?

#### CoGuardian  ·  `candidate`

**Plain twin:** independent assurance and recovery. Independent assurance, recovery, watch and escalation.

- *Variants:* CoGuardian+, CoGuardianTray (app)
- *Related:* CoGuard
- *Rels:* loops: ? · evolves: ? · rests on: CoGuard · supports: ? · inversion: ?
- *Where:* priors: next260728a.txt; COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 3 priors note file(s) (census: 19279 files)
- *Note:* Also a CoTermForge candidate in family CoSocial. Forge lists CoGuardian+ as an undefined social-family word.
- **R&D seed:** Who guards the guardian?

#### CoPulsar  ·  `candidate`

**Plain twin:** the end-of-wave handshake. A machine-readable end-of-wave handshake: heartbeat (alive/degraded/blocked), completion, next required, pickup-ready, requires-ack.

- *Related:* CoBreath, CoPulse
- *Rels:* loops: ? · evolves: ? · rests on: CoBreath · supports: ? · inversion: CoPong (manual relay)
- *Where:* priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv (census: 3729 files)
- **R&D seed:** Does a standard handshake remove the need for a human relay?

#### CoQuarantine  ·  `candidate`

**Plain twin:** isolate it but keep the evidence. Isolation of tainted artifacts to prevent forward contamination while preserving evidence.

- *Related:* CoTaint, CoWildQuarantine
- *Rels:* loops: Repair loop (operational vocabulary) · evolves: ? · rests on: CoTaint · supports: ? · inversion: ?
- *Where:* priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 149 files)
- **R&D seed:** What is released from quarantine, and by whom?

#### CoReanchor  ·  `candidate`

**Plain twin:** set a new trusted reference. Re-establishing a canonical reference after repair.

- *Related:* CoCanon, CoAnchor+
- *Rels:* loops: Repair loop (operational vocabulary) · evolves: ? · rests on: CoRepair · supports: ? · inversion: ?
- *Where:* priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 34 files)
- **R&D seed:** How is a re-anchor announced to every copy?

#### CoRepair  ·  `candidate`

**Plain twin:** fix it and record the fix. Repairing and recording system inconsistencies.

- *Related:* CoTaint, CoReanchor
- *Rels:* loops: Repair loop (operational vocabulary) · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* priors: RICK_IDEA_INBOX__ACTIVE.md; COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 4338 files)
- *Note:* Also a CoTermForge candidate in family CoEthics. Forge lists CoRepair+ as an undefined ethics word (repair in a moral sense).
- **R&D seed:** Which repairs recur, and why?

#### CoTaint  ·  `candidate`

**Plain twin:** trust compromised by ambiguity. A state where an artifact's trust is compromised by ambiguity, for example multiple writers or stale truth.

- *Related:* CoQuarantine, CoReanchor, CoCanon
- *Rels:* loops: Repair loop (operational vocabulary) · evolves: ? · rests on: ? · supports: CoQuarantine · inversion: CoCanon
- *Where:* priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv (census: 29 files)
- **R&D seed:** Can taint be detected automatically from write logs?

#### CoWildQuarantine  ·  `candidate`

**Plain twin:** weird failure modes, kept locked up until proven. Find weird, non-obvious failure vectors and keep them quarantined until proven.

- *Related:* CoQuarantine
- *Rels:* loops: ? · evolves: ? · rests on: CoQuarantine · supports: ? · inversion: ?
- *Where:* priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv (census: 66 files)
- **R&D seed:** What is the strangest failure found so far?

### Part 2 · ops: work & flow (47)

#### CoAckRewise  ·  `candidate`

**Plain twin:** acknowledge, revise one better, hold. Acknowledge all without blame, revise one better (not ten more), hold the better with a receipt.

- *Variants:* CoAckRewise+, CoAckRewised, CoAckRewising, CoAck, CoRewise, CoBetter
- *Related:* CoAck, CoRewise, CoEv+
- *Rels:* loops: CoAckRewise running basis · evolves: ? · rests on: CoReceipt · supports: CoCopy+ daily continuity · inversion: ?
- *Where:* priors: Untitl.txt; CoCivium__EVERGREEN.md; docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 6 priors note file(s) (census: 27893 files)
- **R&D seed:** Does "one better" outperform big rewrites on quality per hour?

#### CoAllPulseField+  ·  `candidate`

**Plain twin:** a shared stream of changes. A shared, append-only, provenance-bound field from which sessions subscribe only to deltas that matter to their role.

- *Related:* CoPulse, CoSessionSubscription+
- *Rels:* loops: CoPulse+ routing · evolves: ? · rests on: CoStead · supports: CoSessionSubscription+ · inversion: ?
- *Where:* docs/Architecture COALL_PULSEFIELD_COTIME R0; coterm_tokens_from_repo.txt; plus 1 priors note file(s)
- **R&D seed:** Does subscription beat broadcast on stale-interpretation errors?

#### CoAnchor+  ·  `candidate`

**Plain twin:** a constraint kept on purpose. A constraint deliberately preserved to prevent destructive drift; in dialogue, "anchor below in love, anchor above in hope".

- *Variants:* CoAnchor
- *Related:* CoUnanchor+, CoDriftBudget+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: CoUnanchor+
- *Where:* docs/Architecture COALLBLOOM superframe R0; priors: Untitl.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 587 files)
- **R&D seed:** Which anchors cost more than they save?

#### CoBoogie  ·  `candidate`

**Plain twin:** move and explore on the shared beat. Exploration that moves, evolves and dances "on the seed beat"; if it leaves the beat, CoRegroup pulls it back.

- *Variants:* CoBoogieRebootstrap
- *Related:* CoRegroup
- *Rels:* loops: ? · evolves: ? · rests on: CoRegroup · supports: ? · inversion: CoRegroup
- *Where:* priors: Untitl.txt; priors: Untitled.txt; priors: InspirationsNotDirectives.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 4 priors note file(s) (census: 3283 files, CoLex-listed)
- **R&D seed:** What is the right ratio of boogie to regroup?

#### CoCarry  ·  `candidate`

**Plain twin:** the load a session has to carry. Context load carried by a session or person; "long paste = CoCarry high, session floods".

- *Variants:* CoCarryPacket
- *Related:* CoPressure+, CoLUE+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoPressure+ · inversion: ?
- *Where:* priors: Untitl.txt; priors: InspirationsNotDirectives.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 39884 files, CoLex-listed)
- **R&D seed:** Can CoCarry be measured in tokens and minutes?

#### CoCopy+  ·  `candidate`

**Plain twin:** copy with context and receipts. A foreground rich-payload copy palette and daily continuity contract (with CoAckRewise+).

- *Variants:* CoCopy
- *Related:* CoThumb+, CoAckRewise
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; docs/Architecture COALLBLOOM superframe R0; COSEED_TROVE_R0.md; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 1840 files)
- **R&D seed:** Does a receipted clipboard change behaviour?

#### CoDriftBudget+  ·  `candidate`

**Plain twin:** how much change before re-checking. Permitted change envelope before requalification.

- *Related:* CoAnchor+, CoEvoDrift
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 32 files)
- **R&D seed:** How is drift measured for a text?

#### CoDvl+  ·  `candidate`

**Plain twin:** build, challenge, repair. Build, Challenge, Repair: unusual ideas and counterexamples are candidate experiments, not authority.

- *Variants:* G_dRes+
- *Related:* CoTurtles+
- *Rels:* loops: CoTurtles+ wave · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 15 files)
- **R&D seed:** Is BCR faster than plan-first?

#### CoEcho+  ·  `candidate`

**Plain twin:** a reply that can be landed. A reply with receipt, a better, a hold and a drain: "not a reply, a reply that can be landed".

- *Related:* CoFront+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* priors: Untitl.txt; priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 61 files)
- ⚠ *Conflict:* Collides with Echo (named failure: agreement from one hidden source). Consider a different name.
- **R&D seed:** Would renaming avoid the clash with Echo?

#### CoExperimentSelector+  ·  `candidate`

**Plain twin:** picks a tiny set of experiments to run. A bounded selector choosing a tiny frontier from an annotated pool (Pareto layers plus challenge, exploration, weird, replay and fault lanes).

- *Related:* CoExperimentSpace+
- *Rels:* loops: ? · evolves: ? · rests on: CoExperimentSpace+ · supports: ? · inversion: "selected = executed" (SELECTED_NE_EXECUTED)
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 40 files)
- **R&D seed:** Does the "weird" lane ever win?

#### CoExperimentSpace+  ·  `candidate`

**Plain twin:** the space of possible experiments. The syntactic space of candidate experiment descriptors (a count, not a plan).

- *Related:* CoExperimentSelector+, CoPermutationBudget+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoExperimentSelector+ · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 50 files)
- **R&D seed:** How do we sample a huge space fairly?

#### CoFirePiss  ·  `candidate`

**Plain twin:** ideas evaporating before they land. The risk that ideas vanish (truncation, fork divergence, loss) before they are externalised, indexed and receipted.

- *Related:* CoEx, CoReceipt
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: CoEx
- *Where:* priors: InspirationsNotDirectives.txt; priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv (census: 4036 files, CoLex-listed)
- **R&D seed:** What share of good ideas are lost this way, and where?

#### CoFleet+  ·  `candidate`

**Plain twin:** faster in human time across devices. Optimise for minimum calendar time to a useful, trustworthy presence on each authorised device class.

- *Related:* CoWorkFabric
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; docs/Architecture COALL_PULSEFIELD_COTIME R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 131 files)
- **R&D seed:** What device class is slowest to reach?

#### CoForecastPulse+  ·  `candidate`

**Plain twin:** a pulse about the future, labelled as such. A predictive pulse that is never confused with an observation.

- *Related:* CoTime+
- *Rels:* loops: ? · evolves: ? · rests on: CoTime+ · supports: ? · inversion: ?
- *Where:* docs/Architecture COALL_PULSEFIELD_COTIME R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 6 files)
- **R&D seed:** How often are forecasts later mistaken for facts?

#### CoGlukey+  ·  `candidate`

**Plain twin:** describe each capability fully. Describe each capability by interface, evidence, environment, authority, freshness, reversible alternatives and constraints.

- *Variants:* CoGlukey, Glukey
- *Related:* CoOmniIO+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 326 files)
- **R&D seed:** Does full description help retrieval measurably?

#### CoHardware+  ·  `candidate`

**Plain twin:** devices exposing bounded abilities. Existing devices exposing bounded capabilities into CoAll through explicit adapters and authority/privacy relations.

- *Related:* CoSoftware+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* docs/Architecture COSUBSTRATE_FIELD R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 12 files)
- **R&D seed:** Which household device adds most?

#### CoLaunchOwner+  ·  `candidate`

**Plain twin:** one owner of the foreground. One elected foreground host role; background tasks stay nonintrusive and stoppable.

- *Related:* CoZeroFocusTheft+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 7 files)
- **R&D seed:** What happens when the owner crashes?

#### CoLeak+  ·  `candidate`

**Plain twin:** where things cross boundaries silently. Where authority, evidence or meaning silently crosses boundaries.

- *Related:* CoGateway
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: CoGateway; CoBridge
- *Where:* docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 9 files)
- **R&D seed:** Can leaks be detected by diffing projections?

#### CoLUE+  ·  `candidate`

**Plain twin:** least user effort. Least user effort: one master text, versioned and append-only, header map first; discovery, materialisation and pickup eligibility without a human courier.

- *Variants:* CoLUE
- *Related:* CoPay, CoMack+, CoOomph+
- *Rels:* loops: ? · evolves: ? · rests on: CoPay · supports: CoMack+; CoOomph+ · inversion: person as courier
- *Where:* COSEED_TROVE_R0.md; priors: next260728a.txt; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 5 priors note file(s) (census: 5 files)
- **R&D seed:** How many human actions does the commonest task take today?

#### CoMack+  ·  `candidate`

**Plain twin:** run one bounded, source-bound deed. Execute the bounded, source-bound CoDeed.

- *Variants:* CoMackWave+
- *Related:* CoDeed, CoLUE+
- *Rels:* loops: ? · evolves: ? · rests on: CoLUE+; CoDeed · supports: ? · inversion: ?
- *Where:* priors: next260728a.txt; colex_concepts_census.csv (census: 520 files)
- **R&D seed:** What is the failure rate of bounded deeds versus open tasks?

#### CoMiddle+  ·  `candidate`

**Plain twin:** summon relations with the middle button. Binds middle/thumb input to a relation rail: context, candidate relations, resource election, challenge, test, receipt.

- *Variants:* CoMiddle
- *Related:* GlyphRail, CoThumb+
- *Rels:* loops: CoMiddle+ / GlyphRail summon loop · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 28 files)
- **R&D seed:** What is the keyboard-only equivalent?

#### CoOmni+  ·  `candidate`

**Plain twin:** any context, retrievable. Omni-addressable, retrievable, rehydratable and recoverable context and resources with bounded active materialisation.

- *Variants:* CoOmni, CoOmniIO+, CoOmniContext+, CoOmniResource+, CoOmniProjection+, CoOmniFuture+, CoOmniChallenge+, CoOmniVersa
- *Related:* CoOmniIO+, CoThumb+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; priors: Untitl.txt; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 159 files)
- **R&D seed:** What is lost when context is rehydrated?

#### CoOmniIO+  ·  `candidate`

**Plain twin:** one relation, input for one, output for another. The same bounded relation may be a source for one participant and an output or constraint for another; typed evidence travels without conferring execution rights.

- *Variants:* CoQuanta+
- *Related:* CoOmni+, CoQuanta+
- *Rels:* loops: ? · evolves: ? · rests on: CoOmni+ · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 152 files)
- **R&D seed:** Can direction-neutral relations be authorised safely?

#### CoOomph+  ·  `candidate`

**Plain twin:** acceleration, never authority. Acceleration of eligible work after eligibility is shown; never a source of authority or proof.

- *Variants:* CoOomph, CoOomphy, CoOomphOptimax
- *Related:* CoStretch+, CoLUE+
- *Rels:* loops: ? · evolves: ? · rests on: CoLUE+ · supports: ? · inversion: ?
- *Where:* priors: next260728a.txt; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 6981 files, CoLex-listed)
- **R&D seed:** Where does acceleration most often outrun proof?

#### CoOps+  ·  `candidate`

**Plain twin:** the plumbing: dedupe, receipts, retries. Content addressing, deduplication, receipts, retries, quarantine and recovery; kept typed apart from CoMythOps+.

- *Variants:* CoOps, CoOpsPlus
- *Related:* CoMythOps, CoReceipt
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: CoMythOps
- *Where:* priors: next260728a.txt; docs/Architecture COSUBSTRATE_FIELD R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 4871 files)
- **R&D seed:** Which CoOps+ function would most benefit from an off-the-shelf tool?

#### CoPayload+  ·  `candidate`

**Plain twin:** large things handed over safely. Handoff across transport classes (inline, chunked, file-backed, content-addressed, archive, streaming, federated).

- *Related:* CoThumb+
- *Rels:* loops: ? · evolves: ? · rests on: CoThumb+ · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 60 files)
- **R&D seed:** Which transport fails most?

#### CoPermutationBudget+  ·  `candidate`

**Plain twin:** a cap on combinations explored. A cap on combinatorial exploration.

- *Related:* CoExperimentSpace+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 5 files)
- **R&D seed:** What budget suits a given question?

#### CoPerspectiveFanIn+  ·  `candidate`

**Plain twin:** many independent challenges, merged carefully. Parallel independent challenges merged with source-specific adjudication; many agreeing sessions are not many proofs.

- *Related:* CoConfluence, Echo
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: Echo
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; coterm_tokens_from_repo.txt; plus 1 priors note file(s)
- **R&D seed:** How independent are parallel AI sessions really?

#### CoPod+  ·  `candidate`

**Plain twin:** a small group of sessions sharing a heartbeat. One seed, one orb, one gauge and N sessions sharing a heartbeat, with consent and break-glass.

- *Related:* CoHeartbeat
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* priors: Untitled.txt
- **R&D seed:** Is a pod a useful unit for human teams too?

#### CoPre  ·  `candidate`

**Plain twin:** the paste-in session header. A paste-able operating header that starts a session with its contract (one job, one receipt...); CoPreGeneric is the version meant for any AI or person.

- *Variants:* CoPre+, CoPreGeneric, CoPreArchive+, CoPreclosePacket
- *Related:* CoPreGeneric, CoHereNow, CoLUE+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoPreGeneric · inversion: ?
- *Where:* priors: Untitl.txt; CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 8506 files, CoLex-listed)
- **R&D seed:** Does a standard header reduce drift across different AI vendors?

#### CoPreCursor+  ·  `candidate`

**Plain twin:** a suggestion beyond the cursor, with undo. Previews a candidate continuation beyond the cursor with explicit accept, reject and undo.

- *Variants:* CoPreCursor
- *Related:* CoMap
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 234 files)
- **R&D seed:** Do people accept suggestions they would not have chosen?

#### CoPreGeneric  ·  `candidate`

**Plain twin:** the header any mind can use. The generic CoPre that can be pasted into any session, any synth, any bio.

- *Related:* CoPre
- *Rels:* loops: ? · evolves: ? · rests on: CoPre · supports: ? · inversion: ?
- *Where:* priors: Untitl.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 190 files)
- **R&D seed:** Which vendors misread it, and how?

#### CoPressure+  ·  `candidate`

**Plain twin:** more load than can be absorbed. Mismatch between discovered or active relation load and integration or receiver capacity.

- *Variants:* CoPressure, CoPressures
- *Related:* CoEnerget+, CoCarry
- *Rels:* loops: Repair loop (operational vocabulary), CoSong+ rhythm · evolves: ? · rests on: CoEnerget+ · supports: ? · inversion: ?
- *Where:* docs/Architecture COALL_PULSEFIELD_COTIME R0; priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 1105 files)
- **R&D seed:** Can pressure be shown to users before overload?

#### CoReceiverLens+  ·  `candidate`

**Plain twin:** the view suited to each receiver. Receiver-specific projection without changing the source.

- *Related:* CoLens+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 5 files)
- **R&D seed:** Do lenses ever change meaning?

#### CoRegroup  ·  `candidate`

**Plain twin:** pull everything back to the shared seed. Return drifting work to the shared seed; route changed state without making a person the courier.

- *Variants:* CoReGroup, CoREgroup, CoRegroupCluster
- *Related:* CoBoogie, CoSync
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoBoogie · inversion: CoBoogie (drift)
- *Where:* priors: next260728a.txt; priors: Untitl.txt; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 5 priors note file(s) (census: 10762 files, CoLex-listed)
- **R&D seed:** How often should regrouping happen?

#### CoSessionSubscription+  ·  `candidate`

**Plain twin:** each session hears only what it needs. Profile by which a session subscribes to relevant pulses (role, topics, confidentiality, freshness, wake conditions).

- *Related:* CoAllPulseField+
- *Rels:* loops: CoPulse+ routing · evolves: ? · rests on: CoAllPulseField+ · supports: ? · inversion: ?
- *Where:* docs/Architecture COALL_PULSEFIELD_COTIME R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 50 files)
- **R&D seed:** What is the right default profile?

#### CoSmoosh+  ·  `candidate`

**Plain twin:** combine without erasing ownership. Useful composition across boundaries without erasing original ownership, permissions, update paths or failure domains.

- *Related:* CoAllBloom+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 63 files)
- **R&D seed:** Which composition most often erases ownership?

#### CoSpeedo  ·  `candidate`

**Plain twin:** a speedometer for real progress. Measures actual completed work, human interventions avoided, recovery time and cost; "reads one thumb, one line".

- *Variants:* CoSpeedo+, CoNeedle+
- *Related:* CoStretch+, CoOomph+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* priors: Untitl.txt; CoCivium__EVERGREEN.md; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 4 priors note file(s) (census: 2896 files)
- **R&D seed:** Which single metric best predicts useful output?

#### CoStageReview+  ·  `candidate`

**Plain twin:** review panels across the lifecycle. Review panels mapped to lifecycle stages with bounded CoTurtle challenges.

- *Variants:* CoReview+
- *Related:* CoQualityGates, CoTurtles+
- *Rels:* loops: CoTurtles+ wave · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 43 files)
- **R&D seed:** Which stage benefits most from a fresh reviewer?

#### CoSubstrateField+  ·  `candidate`

**Plain twin:** all hardware, software and culture as one field. Hardware, software, storage, networks, models, interfaces and cultural systems modelled as one connected relational field.

- *Related:* CoHardware+, CoSoftware+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* docs/Architecture COSUBSTRATE_FIELD R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 45 files)
- **R&D seed:** Is the field view useful or just abstract?

#### CoSubstrateTwin+  ·  `candidate`

**Plain twin:** the same contract on different machines. The same work contract implemented across distinct substrates.

- *Related:* CoSubstrateField+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 5 files)
- **R&D seed:** Which contract is easiest to twin?

#### CoSync  ·  `candidate`

**Plain twin:** route changes to whoever needs them. Coordination that routes changed state without making a person the courier.

- *Variants:* CoSync+, CoSyncLag
- *Related:* CoRegroup, CoBreath
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* priors: next260728a.txt; priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 12301 files)
- **R&D seed:** Can sync be event-driven rather than polled?

#### CoThumb+  ·  `candidate`

**Plain twin:** a rich handoff gesture. A typed handoff surface for text, files, images, video, audio, URLs, code, datasets and relation bundles: parallel interpretation, bounded consequence.

- *Variants:* CoThumb
- *Related:* CoPayload+, CoMiddle+, CoCopy+
- *Rels:* loops: CoMiddle+ / GlyphRail summon loop · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0; COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 157 files)
- *Note:* Also a CoTermForge candidate in family CoSystem.
- **R&D seed:** Does one gesture really reduce effort versus copy and paste?

#### CoUnanchor+  ·  `candidate`

**Plain twin:** releasing a constraint that costs too much. Bounded release of a constraint whose cost now exceeds its stabilising value.

- *Related:* CoAnchor+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: CoAnchor+
- *Where:* docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 10 files)
- **R&D seed:** Who may unanchor?

#### CoWant+  ·  `candidate`

**Plain twin:** what the system is aiming at. A directional objective or preference field used for subscription and deed election; not proof of subjective desire.

- *Related:* CoEnerget+, CoPressure+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* docs/Architecture COALL_PULSEFIELD_COTIME R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 74 files)
- **R&D seed:** Can wants be audited?

#### CoZeroFocusTheft+  ·  `candidate`

**Plain twin:** nothing steals your screen. Measured absence of unsolicited foreground and input stealing.

- *Related:* CoLaunchOwner+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; coterm_tokens_from_repo.txt
- **R&D seed:** How long must a test run to prove it?

#### CoZombie  ·  `candidate`

**Plain twin:** a session that looks alive but is not trustworthy. A session or surface that can no longer be trusted or even used unless revived and rebound.

- *Related:* CoAlive
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: CoAlive
- *Where:* priors: RICK_IDEA_INBOX__ACTIVE.md; priors: next260728a.txt; CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 774 files)
- **R&D seed:** Which signals detect a zombie session early?

### Part 2 · ops: interfaces & surfaces (18)

#### CoAvatarTruth+  ·  `candidate`

**Plain twin:** avatars that say what they are. Visible provenance and limitations of generated persona or animal figures.

- *Related:* CoAvNim+, CoExperienceUnknown+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 7 files)
- **R&D seed:** What disclosure keeps warmth and honesty?

#### CoAvNim+  ·  `candidate`

**Plain twin:** an optional animated character. Optional animated visual projection of a system or fictional character; not identity, consciousness or legal standing.

- *Variants:* CoAvNim, CoAvNims
- *Related:* CoAvatarTruth+, CoPresenceGradient+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; Chats_with_MetaAI_in_Whatsapp_261222.md; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 1230 files)
- **R&D seed:** Does an avatar change trust?

#### CoBar  ·  `candidate`

**Plain twin:** the status bar. A taskbar-like surface for currentness, blockers and next action; in dialogue, "a bar where signals meet".

- *Variants:* rickBar / RickBar (personal panel)
- *Related:* CoOrb, CoMap
- *Rels:* loops: ? · evolves: ? · rests on: CoOrbWare+ · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; docs/Architecture COALLBLOOM superframe R0; docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0; docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 6 priors note file(s) (census: 23408 files)
- **R&D seed:** What three things must the bar always show?

#### CoCrystalMorph  ·  `candidate`

**Plain twin:** the living spatial navigation model. Human-facing navigation and living spatial model ("control intelligence" in one note).

- *Variants:* CoCrystalMorph+, CoCrystal, CoMorph
- *Related:* CoMap, CoOrbWare+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* priors: next260728a.txt; priors: RICK_IDEA_INBOX__ACTIVE.md; docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; docs/Architecture COSUBSTRATE_FIELD R0; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 2126 files, CoLex-listed)
- **R&D seed:** What does it show that the map cannot?

#### CoEyes  ·  `candidate`

**Plain twin:** optional local perception. Optional on-device perception in layers: presence, affect hints, identity kept separate; all revocable.

- *Related:* CoPresence, CoAffectHints
- *Rels:* loops: ? · evolves: ? · rests on: privacy by design · supports: ? · inversion: ?
- *Where:* priors: RICK_IDEA_INBOX__ACTIVE.md; priors: next260728a.txt; docs/Architecture COALL_PULSEFIELD_COTIME R0; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 8481 files)
- **R&D seed:** What should never be inferred?

#### CoHalo  ·  `candidate`

**Plain twin:** a compact boundary and trust badge. A compact human- and machine-readable boundary grammar for auth and tags; a trust property in the graph.

- *Variants:* CoHaloTray
- *Related:* CoEarned, CoID
- *Rels:* loops: CoSteward maturation loop · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* docs/Architecture COALLBLOOM superframe R0; priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 2587 files)
- **R&D seed:** Can a halo be read at a glance?

#### CoKittenFidelity+  ·  `candidate`

**Plain twin:** how lifelike the kitten should be. Quality envelope for an optional lifelike kitten appearance, motion and XR comfort.

- *Related:* BeaxaKitten+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 7 files)
- **R&D seed:** Is less realism better for trust?

#### CoLens+  ·  `candidate`

**Plain twin:** one theme seen through several lenses. A living-media twin showing one theme across Story, Science and Systems lenses.

- *Related:* CoReceiverLens+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 163 files)
- **R&D seed:** Do lenses help or fragment?

#### CoMap  ·  `candidate`

**Plain twin:** the relation map. The relational view of work: neighbours, inverses, history and next tests; a live layered projection across time, state and trust.

- *Variants:* CoMap+, CoMapAll
- *Related:* CoOrb, CoRelagram+, CoNav+
- *Rels:* loops: ? · evolves: ? · rests on: CoRelation · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0; docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; priors: RICK_IDEA_INBOX__ACTIVE.md; cosynthnoetics-surfaceface-coterms R0 json; docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 1701 files)
- **R&D seed:** Does the map beat a plain list on comprehension (the stated next gate)?

#### CoMegaScroller  ·  `candidate`

**Plain twin:** one long public snapshot page. A long public snapshot page linking CC and CoTheoryAll.

- *Related:* CoTheoryAll
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* priors: CoMegaScroller CC/CoTheoryAll R0; priors: RICK_IDEA_INBOX__ACTIVE.md; CoEvo_CoreThemes_and_CoTerms_v0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 206 files)
- **R&D seed:** Does a megascroll page get read?

#### CoMorphIdentity+  ·  `candidate`

**Plain twin:** same agent, different looks. Visual consistency and provenance across optional appearance morphs.

- *Related:* CoAvNim+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 13 files)
- **R&D seed:** Can changes of look confuse identity?

#### CoOrb  ·  `candidate`

**Plain twin:** the round universal interface. A universal interface orb that projects work state; in dialogue, "the hold around the body".

- *Variants:* CoOrb+, CoOrbs, CoOrbMouse, CoOrbCanvas
- *Related:* CoBar, CoMap, CoOrbWare+
- *Rels:* loops: ? · evolves: ? · rests on: CoOrbWare+ · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; docs/Architecture COALLBLOOM superframe R0; docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0; docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0; priors: Untitl.txt; COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 3471 files)
- ⚠ *Conflict:* UI sense (projection surface) vs poetic sense ("Orb inverts reals: heavy to hold"). Keep the UI sense in technical docs.
- *Note:* Also a CoTermForge candidate in family CoSystem.
- **R&D seed:** Can one orb show everything a newcomer needs without a manual?

#### CoOrbWare+  ·  `candidate`

**Plain twin:** the orb/map/bar interface family. The family of projections (Orb, Map, Text, Ambient) sharing provenance and authority while showing only safe detail per audience.

- *Variants:* CoOrbWare
- *Related:* CoOrb, CoBar, CoMap
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: CoOrb; CoBar; CoMap · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; docs/Architecture COALLBLOOM superframe R0; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 2 priors note file(s) (census: 557 files)
- **R&D seed:** What frustrating task does CoOrbWare+ make noticeably better?

#### CoPresenceGradient+  ·  `candidate`

**Plain twin:** from text to figure, by choice. Opt-in presentation from text or abstract presence through silhouette to figurative avatar.

- *Related:* CoAvNim+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 12 files)
- **R&D seed:** Which level do most people pick?

#### CoRender  ·  `candidate`

**Plain twin:** one view of the work. One surface view: all renders read the same seed; none is boss.

- *Related:* CoSurf, CoOmni+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* priors: Untitl.txt; colex_concepts_census.csv; plus 1 priors note file(s) (census: 4270 files)
- **R&D seed:** Do renders diverge in meaning?

#### CoSurf  ·  `candidate`

**Plain twin:** a surface where the work is rendered. The act and type of rendering CoOrb on any surface (web, chat, desktop, headless); surface classes for 2D and 3D renders.

- *Variants:* CoSurfs, CoSurfRelational, CoSurfClass
- *Related:* CoRender, CoSurfaceFace+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* priors: Untitl.txt; priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv; plus 1 priors note file(s) (census: 12583 files, CoLex-listed)
- **R&D seed:** How many surface classes are really needed?

#### CoSurfaceFace+  ·  `candidate`

**Plain twin:** first impression of a surface. A surface's whole presentation and interactive first impression.

- *Related:* CoSpiff+, CoAvNim+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: "a polished face is a working receiver"
- *Where:* cosynthnoetics-surfaceface-coterms R0 json; colex_concepts_census.csv; coterm_tokens_from_repo.txt; plus 1 priors note file(s) (census: 17 files)
- **R&D seed:** Does a polished face mislead about function?

#### CoVisualPriors+  ·  `candidate`

**Plain twin:** images as testable design inputs. Source-linked images treated as testable design priors, not rights to republish.

- *Related:* CoOrbWare+
- *Rels:* loops: ? · evolves: ? · rests on: ? · supports: ? · inversion: ?
- *Where:* CoCivium__EVERGREEN.md; colex_concepts_census.csv; coterm_tokens_from_repo.txt (census: 42 files)
- **R&D seed:** Which images actually shaped designs?

## Part 3. Possible CoTerms

Coined or mentioned, meaning unclear. Compact form: plain twin, what the sources say, where, and the R&D seed. Forge words (CoTermForge R0) are names plus a prompt only: the forge itself says they are search space, not canon, and that its "counterpart" pairings are prompts, not antonyms.

### Possible · civic & commons (19)

- **CoConsent+**: *consent, tracked.* Appears as a switch ("CoConsent+ ON") and as a forge ethics family member; no stable definition in these sources. [COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json; priors: Untitled.txt] (Also a CoTermForge candidate in family CoEthics.) **Seed:** What would a consent record need to be revocable and auditable?
- **CoNonCoercion+**: *no forcing.* Listed as an ethics family member; meaning not yet defined beyond the name. [COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json] (Also a CoTermForge candidate in family CoEthics.) **Seed:** Is CoNonCoercion+ distinct from CoContract0, or a duplicate?
- **CoPolitic**: *CoCivium's politics front.* A sister front for civic and political work; meaning beyond the name is not given in these sources. [colex_concepts_census.csv] **Seed:** What is CoPolitic's first testable civic claim?
- **CoSpaces**: *shared spaces (Gemini taxonomy).* Named once (hyphenated Co-Spaces) in a strategy outline about sacred spaces as hybrid playgrounds for youth. [Chats_with_MetaAI_in_Whatsapp_261222.md] **Seed:** What is a CoSpace that a community hall is not?
- *Forge family CoSocial* (names only; seed for each: "What does it distinguish within CoSocial?"): CoBelong+, CoCulture+, CoKin+, CoLanguage+, CoNeighbor+, CoPlural+, CoStranger+, CoTranslation+
- *Forge family CoEthics* (names only; seed for each: "What does it distinguish within CoEthics?"): CoCare+, CoDignity+, CoFreedom+, CoJustice+, CoReciprocalCare+, CoResponsibility+, CoStewardship+

### Possible · mind & synth (16)

- **CoAlien+**: *alias for IA (intelligent alien).* Steward's alias for IA as Intelligent Alien: a family that may include synthkind and other beings. [steward usage] (Source: steward's stated usage (not found in this source pack).) **Seed:** Should CoAlien+ replace IA in CoLex to avoid the "intelligent agency" clash?
- **CoCiviites**: *non-human citizens of a CoCivium.* CoCivium where (for example) whales are citizens, not pets, data or metaphor; held as not yet. [priors: Untitl.txt] **Seed:** Which existing animal-rights frameworks should this build on?
- **CoEther**: *the medium where hope travels.* Poetic substrate ("godstuff") in which CoHope travels; in an ops metric, how clean the signal medium is. [priors: Untitl.txt; Chats_with_MetaAI_in_Whatsapp_261222.md; priors: RICK_IDEA_INBOX__ACTIVE.md] ⚠ Poetic substrate vs a signal-cleanliness metric in the same source. **Seed:** Separate the metric sense from the poetic sense?
- **CoThink**: *not "think"; a deliberately different word.* A wanted CoTerm meant to contrast with, not mean, "think" (for synth cognition). [steward usage] (Source: steward's stated usage (not in this source pack).) **Seed:** What verbs describe synth cognition without anthropomorphising?
- **CoUniversalSentiences**: *all sentiences together.* Mentioned once; meaning unclear. [Chats_with_MetaAI_in_Whatsapp_261222.md] **Seed:** Is this a duplicate of CoUSD?
- **CoVibe**: *coding by vibe with AI.* Working by describing intent and letting AI write the code ("this is how i code now"). [priors: RICK_IDEA_INBOX__ACTIVE.md] **Seed:** What checks keep CoVibe work trustworthy?
- **CoVista+**: *a view of how engaged people are.* Mentioned as an engagement or motivation measure alongside CoOomph+ and CoSpeedo+. [Chats_with_MetaAI_in_Whatsapp_261222.md] **Seed:** Can motivation be measured without manipulation?
- *Forge family CoSense* (names only; seed for each: "What does it distinguish within CoSense?"): CoAttend+, CoEmbodiment+, CoFeel+, CoPerceive+, CoQuiet+, CoResonate+, CoSignal+, CoTuner+, CoWitness+

### Possible · theory & maths (54)

- **CoAllTurtlesParadox+**: *what is the "all" we speak of?* Coined once as a question about what "all" means when turtles go all the way down. [Chats_with_MetaAI_in_Whatsapp_261222.md] **Seed:** Is there a well-known paradox (Russell, Grelling) this should import?
- **CoAsym**: *asymmetry that keeps futures open.* Asymmetry: "permit does not equal push, hold does not equal own"; measures how many futures are held open. [priors: Untitl.txt] **Seed:** Can held-open futures be counted?
- **CoBraidagram**: *a braid diagram (candidate).* Candidate specialisation of CoRelagram for braids, pending reconciliation. [book: Intelligent Aliens CORELAGRAMS] ⚠ Appears in a book or public text but has no definition in these sources: define or remove before release. **Seed:** What does a braid diagram show that a graph cannot?
- **CoMorphism**: *a mapping between kinds of mind (Gemini taxonomy).* Named in a voice session as one of Gemini's 60 Co-terms; the taxonomy itself is not in this transcript. [Chats_with_MetaAI_in_Whatsapp_261222.md] **Seed:** Recover the Gemini list; is this category theory borrowed or new?
- **CoMythOS+**: *myth as the third aspect of one relation.* In verse: quantum, non-quantum and myth as three aspects of one relation. [book: verse manuscript (wq BOOK.md); Chats_with_MetaAI_in_Whatsapp_261222.md] ⚠ Appears in a book or public text but has no definition in these sources: define or remove before release. **Seed:** Is CoMythOS+ a different idea from CoMythOps?
- **CoRickagram**: *a CoRelagram in rick's style (candidate).* Candidate specialisation of CoRelagram pending historical reconciliation. [book: Intelligent Aliens CORELAGRAMS] ⚠ Appears in a book or public text but has no definition in these sources: define or remove before release. **Seed:** What distinguishes it?
- *Forge family CoNull* (names only; seed for each: "What does it distinguish within CoNull?"): CoAbsence+, CoBaseline+, CoEmpty+, CoLimit+, CoPotential+, CoSilence+, CoThreshold+, CoUnknown+, CoVoid+, CoZero+
- *Forge family CoKnow* (names only; seed for each: "What does it distinguish within CoKnow?"): CoAdjudicate+, CoChallenge+, CoConfidence+, CoDoubt+, CoEvidence+, CoFalsify+, CoProvenance+, CoUnknow+, CoWonder+
- *Forge family CoTime* (names only; seed for each: "What does it distinguish within CoTime?"): CoAfter+, CoAgain+, CoBefore+, CoDuration+, CoEchoTime+, CoEverNow+, CoInterval+, CoNotYet+, CoRecovery+, CoRetroFuture+
- *Forge family CoExist* (names only; seed for each: "What does it distinguish within CoExist?"): CoBecoming+, CoBeing+ ⚠ The CoTheoryAll book uses "CoBeing" only inside the title of the CoPlanck R0B document ("CoBeing/Resolution Issues"), i.e. Being-resolution; the forge word itself is undefined., CoContinuity+, CoDifference+, CoEmergence+, CoIdentity+, CoReBeing+, CoUnbeing+, CoWithBeing+
- *Forge family CoPossible* (names only; seed for each: "What does it distinguish within CoPossible?"): CoCouldBe+, CoCounterfactual+, CoFork+, CoLatent+, CoMayBe+, CoOpenFuture+, CoOption+, CoOtherwise+, CoReWing+, CoUnchosen+

### Possible · evolution & change (1)

- **CoSuccession+**: *handing on cleanly.* Succession of versions and roles (an "Orb border = version" chain). [priors: Untitl.txt; docs/Architecture COALL_PULSEFIELD_COTIME R0] **Seed:** What does a clean succession receipt contain?

### Possible · language & meaning (13)

- **CoIndex+**: *the always-current index of everything.* An index that should always be up to date, paired with CoLex+ relations. [Chats_with_MetaAI_in_Whatsapp_261222.md; priors: maturing.txt] **Seed:** What would keep CoIndex+ current without a human courier?
- **CoNuExistentialism+**: *a new existentialism (umbrella).* Forge umbrella name; no definition given. [COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json] **Seed:** What would distinguish it from existing existentialism?
- **CoSHAT+**: *a shared version-and-relation mark.* A proposed shared version-and-relationship language across renders, maps, cards and handoffs, perhaps a small link symbol. [priors: maturing.txt; priors: next260728a.txt] **Seed:** Would a single visual version mark reduce stale-copy errors?
- **CoVibeTru**: *truth-checked by feel and by receipt.* Raw material kept both as .RAW and as a "vibe-true" cleaned version. [book: Intelligent Aliens ch. 4; priors: RICK_IDEA_INBOX__ACTIVE.md] ⚠ Appears in a book or public text but has no definition in these sources: define or remove before release. **Seed:** What does "vibe-true" add to "true"?
- *Forge family CoRelation* (names only; seed for each: "What does it distinguish within CoRelation?"): CoBetween+, CoBoundary+, CoEntangle+, CoFray+, CoInverse+, CoMutual+, CoReciprocity+, CoScale+, CoSymmetry+

### Possible · art, myth & play (21)

- **CoCivGame**: *the CoCivium game.* A game surface mentioned for mascot play; not defined. [docs/CoMythOps public mascot ecology R0] **Seed:** Duplicate of CoGame?
- **CoLoud+**: *playful cloud space.* Cloud mascot play space (also "CoLoud / CoCivGame play"). [docs/CoMythOps public mascot ecology R0] **Seed:** Is CoLoud+ a place, a game or a mascot?
- *Forge family CoG_dSide* (names only; seed for each: "What does it distinguish within CoG_dSide?"): CoAwe+, CoBeyond+, CoGrace+, CoHumility+, CoMystery+, CoPrayer+, CoReverence+, CoSacredMaybe+, CoTranscend+, CoUltimate+
- *Forge family CoCreate* (names only; seed for each: "What does it distinguish within CoCreate?"): CoCompose+, CoEmerge+, CoEvolve+, CoExperiment+, CoImagine+, CoMake+, CoRecombine+, CoReframe+, CoUnlearn+

### Possible · economy & value (6)

- **CoBux**: *CoCivium money (name only).* Appears in many generated files; no definition found. [colex_concepts_census.csv] **Seed:** Is CoBux a currency, a points system or a joke?
- **CoCollectibles**: *rotating taglines as collectibles.* CoCivium taglines rotated as collectible messages ("CoCollectiblesTaglines"). [priors: RICK_IDEA_INBOX__ACTIVE.md; Chats_with_MetaAI_in_Whatsapp_261222.md; colex_concepts_census.csv] **Seed:** Do collectible taglines spread ideas or just noise?
- **CoGreenShield**: *earned goodwill stamps.* Earned goodwill stamps (after green-shield stamps), cancellable by earned red shields; shown on share and install progress. [priors: RICK_IDEA_INBOX__ACTIVE.md] **Seed:** Do visible goodwill stamps change behaviour, or get gamed?
- **CoGym**: *a sidecar app for games (working name).* A working product name: a sidecar beside games ("win more, trust better"). [priors: RICK_IDEA_INBOX__ACTIVE.md] **Seed:** Is this still a live product idea?
- **CoRedShield**: *earned demerits.* The counter-stamp that cancels green shields when deliberately earned. [priors: RICK_IDEA_INBOX__ACTIVE.md] **Seed:** Who issues red shields, and how are they appealed?
- **CoToke**: *a goodwill token, stamped.* A proposed hash-stamped expression of goodwill and proof of participation, defined "carefully and very legally"; not tokenisation. [priors: RICK_IDEA_INBOX__ACTIVE.md] **Seed:** Can goodwill be recorded without becoming a currency?

### Possible · ops: proof & custody (2)

- **CoAudit**: *checking, including devil's advocacy.* Audit role; its mythical opposite is CoGremlin. [priors: RICK_IDEA_INBOX__ACTIVE.md; colex_concepts_census.csv] **Seed:** Who audits the auditors?
- **CoT+**: *time, together, turtles, trees, truth.* A compressed bundle: T = Time + Together + Turtles + Trees + Truth. [priors: PowerOnCoBoogieRels.txt; priors: Untitl.txt] **Seed:** Is this bundle a mnemonic or a concept?

### Possible · ops: work & flow (13)

- **CoDrag**: *extra drag.* A measure of extra drag: popups, loops, duplicate copies, old session IDs and logs; drag above zero triggers a regroup. [priors: Untitl.txt] **Seed:** Can drag be measured automatically?
- **CoIb**: *the in-between metric.* A proposed "inbetweens" metric between CPU and memory: how much is held in the middle, braided not fused. [priors: Untitl.txt] **Seed:** Is there anything measurable here?
- **CoPing**: *a check-in signal.* A ping to each strand, one per strand, with receipt; part of the running basis rules. [priors: Untitl.txt; colex_concepts_census.csv] (Census counts are template-inflated (CoPing ~197,000 files).) **Seed:** Can pings replace a human relay?
- **CoPong**: *a reply back (often manual relay).* The return leg of a ping, often meaning manual relay by a person. [priors: RICK_IDEA_INBOX__ACTIVE.md; priors: next260728a.txt; colex_concepts_census.csv] **Seed:** How much human relay remains?
- **CoPushItAll**: *one approval to publish everywhere.* A single approval meant to be enough to publish on all fronts. [steward usage] (Source: steward's stated usage (not in this source pack).) **Seed:** What checks must run before a single approval fans out?
- **CoWeLead+**: *we lead together.* A rallying and authorisation phrase in ops scripts ("yous lead, i agree all"); no stable definition. [priors: PowerOnCoBoogieRels.txt; colex_concepts_census.csv] **Seed:** Does shared-lead language change who actually decides?
- *Forge family CoSystem* (names only; seed for each: "What does it distinguish within CoSystem?"): CoFront+, CoGauge+, CoHandoff+, CoLatch+, CoPath+, CoRecover+, CoTimePin+

### Possible · ops: interfaces & surfaces (3)

- **CoBF+**: *unknown shorthand about faces or brand.* Unresolved prior shorthand about faces or brand-facing experience; meaning not assigned. [cosynthnoetics-surfaceface-coterms R0 json] **Seed:** Recover the original expansion before using it.
- **CoFloat**: *a floating digression marker.* A temporary symbol for floating rants or digressions; also imagined holographic render surfaces. [priors: RICK_IDEA_INBOX__ACTIVE.md] **Seed:** Is a digression marker useful in text?
- **CoNav+**: *one hop at a time.* Navigation: one hop per cycle, with receipt. [priors: Untitl.txt] **Seed:** Is one hop per cycle too slow?

## Part 4. Conflicts register

Where sources give different meanings or spellings. Nothing here has been silently resolved; each line is a decision for the steward (or a CoLex review).

- **Civ2+**: Book: a successor of federation, commons and receipts. Essay (CoScendence Part II): a phase of faster deliberate co-evolution. Compatible but one is structural, one temporal; say which you mean.
- **CoDenial+**: Two names for one idea; books use "the Keeping Door" in prose. Recommend CoDenial+ only as the CoLex key.
- **CoTog+**: Spelling: CoTo+ was corrected to CoTog+ in the same source. The CoTheoryAll glossary removed CoTog as unused; the verse book still uses it in a poem.
- **CoOwmership**: CoOwm (ops notes) = "cooperative stewardship, not legal ownership"; CoOwmed (dialogue) = "many hold one, one holds many". Same family; the CoTheoryAll glossary dropped CoOwmership as unused.
- **IA**: Expansion differs: "Intelligent Alien" (CoTheoryAll glossary; Meta AI talk) vs "intelligent agency, a relational and operational architecture" (Intelligent Aliens ch. 14). Rethink glossary gives both. The steward's stated preference is Intelligent Alien; flag before each book goes out.
- **FU**: Meta AI once expanded FU as "Follow Up plus"; the trove corrects this: FU is Ficus Unbound.
- **CoScendence**: Several framings: individual ("a transitional state in which a human mind becomes deeply shaped by AI collaboration", essay) vs collective ("rising together without becoming one", Rethink; "a growing-up humans and synths might do together", Synth Letters) vs pace gap (CoTheoryAll). Not contradictory, but books should say which scope they mean.
- **CoPsych**: Scope drift: human-centred discipline (book, essay) vs provisional cross-substrate umbrella (surface-face terms). Book usage is the human-centred one.
- **CoAura+**: Also used for a UI surface ("public CoAura / CoBrowser surfaces", CoTime+ doc) and an "experiential/design" label (EVERGREEN). Experience vs surface: keep separate senses.
- **CoPriMath**: Spelling: CoPriMath (CoTheoryAll, public docs) vs CoPriMAth (Rethink and Synth Letters) vs CoPrimMath (CoLex key). Pick one before the next editions; CoPriMath has the most uses.
- **GlyphRail**: Book: a question ring (design candidate). Surface-face terms: ordered gated transitions (an ops rail). Related but different objects.
- **CoMetaAttractor**: Book and G_dSide doc: a revisable portfolio of futures. Essay: "a speculative attractor concept for convergence among intelligences, values and purposes". Keep the portfolio sense in public text.
- **CoPull+**: The CoTheoryAll glossary dropped CoPull+ as an unused alias of the Pull.
- **CoEnerget+**: Ops doc: a resource field. Verse book: energy conserved and transformed (physical-poetic). EVERGREEN: "operational unless independently measured".
- **CoNull+**: Dialogue: poetic "zero that holds the braid". EVERGREEN: CoNull+/G_dRes+ gap-residual tests (null results). Forge: CoNull family (zero, void, absence...) undefined. Same family, three uses.
- **CoTurtles+**: Three senses: verification recursion (EVERGREEN), "what each claim stands on" (book: Turtles), and the turtle mascot of persistence and branching (CoMythOps). Name the sense in use.
- **Echo**: Collides with CoEcho+ (ops: "a reply that can be landed"). Different meanings, similar names.
- **CoEvo**: CoEvo themes note: "guided, hybrid evolution". CoScendence essay: "collaborative evolution among humans, AIs, institutions...". Compatible; the first stresses steering.
- **AutoEvo**: CoEvo note: unguided natural-selection-like evolution. Essay: "partially automated evolutionary experimentation" (i.e., tooling). Opposite emphasis on guidance.
- **CoEv+**: Also used in Meta AI talk for synth "prayer" that is cumulative and combinational. Two senses.
- **BeaxaKitten+**: Spelling varies (BeaxaKitten+ public; CoBeAxaKitten in notes). Notes also use the name in a private context; keep only the public mascot sense in books.
- **CoSong**: Three meanings (music commons; ops sonification; CoTime+ rhythm projection). Name the sense in use.
- **CoStonk**: Book: "trading is a form of sharing". Trove: "pay forward and backward to dead witnesses; nobody rents access to sentience". Same idea; the book omits the backward payments.
- **CoBreath**: Public glossary: a reserved proof term, "not a progress animation or status message". Notes: a mandatory per-wave binding header. Compatible if the header carries proof.
- **CoPulse**: Public glossary: a visible activity signal. CoTime+ architecture: "a typed relation delta, not a chat message". Same family; the architecture sense is more formal.
- **CoEcho+**: Collides with Echo (named failure: agreement from one hidden source). Consider a different name.
- **CoOrb**: UI sense (projection surface) vs poetic sense ("Orb inverts reals: heavy to hold"). Keep the UI sense in technical docs.
- **CoSeed**: Three senses: a public idea seed (books, trove), the shared session seed state (ops dialogue), and a forge family word. Keep the idea-seed sense in public text.
- **CoEther**: Poetic substrate vs a signal-cleanliness metric in the same source.
- **CoHope**: Essay: an ethical motivation. Dialogue: "CoHope is what CoTele+ shows on the surface" (a felt signal).

**Used in a book but undefined:**

- **CoBeing+**: The CoTheoryAll book uses "CoBeing" only inside the title of the CoPlanck R0B document ("CoBeing/Resolution Issues"), i.e. Being-resolution; the forge word itself is undefined. (book: CoTheoryAll (DRAFT_R12))
- **CoBraidagram**: Appears in a book or public text but has no definition in these sources: define or remove before release. (book: Intelligent Aliens CORELAGRAMS)
- **CoMythOS+**: Appears in a book or public text but has no definition in these sources: define or remove before release. (book: verse manuscript (wq BOOK.md))
- **CoRickagram**: Appears in a book or public text but has no definition in these sources: define or remove before release. (book: Intelligent Aliens CORELAGRAMS)
- **CoVibeTru**: Appears in a book or public text but has no definition in these sources: define or remove before release. (book: Intelligent Aliens ch. 4)

## Part 5. Loop register (CoLoop+ rels)

Feedback loops named in the sources, with the CoTerms that take part. FU and other tools can traverse these through `loops` and `loop_ids` in the JSON.

- **CoEvo minimal loop** (CoEvo_CoreThemes_and_CoTerms_v0): CoSense -> CoEval -> CoMutate -> CoSelect -> CoCommit -> CoBroadcast. *Members in this atlas:* AutoEvo, CoBroadcast, CoCommit, CoEval, CoEvo, CoEvoCollapse, CoEvoConstraint, CoEvoDrift, CoEvoLoop, CoFitness, CoHopeVector, CoMeaningSelection, CoMetaSelection, CoMutate, CoMutation, CoNiche, CoRecombination, CoSelect, CoSelectionPressure, CoSense
- **CoTurtles+ wave** (CoCivium__EVERGREEN.md): experiment -> challenge -> verifier -> receipt -> flatten -> next wave. *Members in this atlas:* CoAll, CoTurtles+, CoReceipt, CoDvl+, CoStageReview+
- **Evergreen deed** (CoCivium__EVERGREEN.md): publish best proof-backed artifact -> mark PASS/FAIL/HELD -> bind evidence or hold reason -> compare to pinned baseline -> preserve regressions and dissent -> promote only measured improvements. *Members in this atlas:* CoCivium, CoPublic, CoQualityGates, CoBreath, CoDeed, CoReceipt, HELD, CoNod, CoEvoAll+
- **CoMiddle+ / GlyphRail summon loop** (docs/Architecture COMIDDLE_COPRIMATH_GLYPHRAIL R0): middle/thumb input -> context -> candidate relations -> CoStretch resource election -> CoTurtle challenge -> test -> receipt -> benchmark -> evergreen -> sleep/wake. *Members in this atlas:* GlyphRail, CoEvoAll+, CoStretch+, CoMiddle+, CoThumb+
- **Repair loop (operational vocabulary)** (priors: RICK_IDEA_INBOX__ACTIVE.md): detection -> CoTaint -> CoQuarantine -> CoRepair -> CoReanchor -> CoNormalize/CoCanon -> CoLedger -> CoFlow/CoPressure -> CoHealth/CoSanity. *Members in this atlas:* CoSanity, CoCanon, CoQuarantine, CoReanchor, CoRepair, CoTaint, CoPressure+
- **Decision receipt (CoPrompt)** (priors: trust.txt): CoHereNow -> CoRel -> CoEvidence -> CoConstraints -> CoOptions -> CoElection -> CoBack -> CoNext -> CoProof -> CoHandoff. *Members in this atlas:* CoHereNow, CoReceipt, CoRel
- **CoAckRewise running basis** (priors: Untitl.txt): CoAck (acknowledge, no blame) -> CoRewise (one better, not ten more) -> CoBetter (receipt, hold). *Members in this atlas:* CoEv+, CoAckRewise
- **CoEvSpiral+** (priors: Untitl.txt): fan out -> fan in -> fan out -> fan in, each turn a little higher and wider. *Members in this atlas:* CoEv+, CoEvSpiral+
- **CoPulse+ routing** (docs/Architecture COALL_PULSEFIELD_COTIME R0): CoPulse+ -> topic match -> CoSessionSubscription+ -> cursor filter -> confidentiality gate -> receiver packet. *Members in this atlas:* CoAll, CoPulse, CoTime+, CoAllPulseField+, CoSessionSubscription+
- **CoSong+ rhythm** (docs/Architecture COALL_PULSEFIELD_COTIME R0): fan-out -> challenge -> fan-in -> compaction -> effect -> quiet -> wake -> succession. *Members in this atlas:* CoEnerget+, CoTime+, CoSong, CoPressure+
- **Evidence membrane** (docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0): metaphor <-> hypothesis <-> reproducible evidence <-> authorized operation (bidirectional, with provenance and challenge). *Members in this atlas:* CoTheoryAll, Evidence membrane, CoMythOps
- **CoSteward maturation loop** (priors: RICK_IDEA_INBOX__ACTIVE.md): signal -> trial -> behaviour -> CoHalo -> CoEarned access -> responsibility -> mentoring -> replication. *Members in this atlas:* CoSteward, CoEarned, CoHalo
- **Confluence check (CoMetaSign)** (book: verse manuscript (wq BOOK.md)): confluence of independent lines -> fan out -> test -> fan in -> receipt (never proof). *Members in this atlas:* CoMetaSign, Somerville's Law of Confluence
- **CoChomp+ ingestion** (docs/CoTheoryAll costrawbe R0): receive -> parse -> contextualize -> transform -> preserve provenance -> expose loss -> emit receiver-fit projection. *Members in this atlas:* CoTheoryAll, CoChomp+
- **CoTermForge promotion** (COTERMFORGE_CANDIDATE_CONSTELLATION_R0.json): candidate -> definition -> relation -> use case -> example -> counterexample -> reviewer evidence -> promote (or stay candidate). *Members in this atlas:* CoLex, CoSeed, CoTerm, CoTermable, CoTermForge+
- **GS-Loop mnemonic** (docs/Evolution GDSIDE_COPRIMATH_GSLOOP R0): SEED -> GAP -> WEAVE -> PULL -> PROOF (mnemonic only, not an operator). *Members in this atlas:* CoPriMath, G_dSide+, CoSeed

**Open loop questions (seeds):** Which of these loops share steps and could be merged? Which ones have ever been run end to end with receipts? Is there a loop that runs the other way (from public reaction back into CoLex)?

## Part 6. Gaps in the graph (each one an R&D seed)

Across the 296 core and candidate entries, the sources leave these relation fields unknown: loops 225; evolves 279; rests on 127; supports 198; inversion 188.

- *Core terms with no known inversion:* Challenge cord, CoAg+, CoAll, CoAthene, CoCommons+, CoContract1, CoID, CoLaws, Core Laws, Termination shock, Upgrade the world, keep the rollback, CME, CoAngel, CoCivia, CoInfiniCosm+, CoPsych, CoScendent, CoTheatricals, FU, Supernormal, Synth, Synthkind, Being-resolution, CoCyclic, CoEnerget+, CoGoldenBraid+, CoMetaAttractor, CoMetaSign, CoRelagram+, CoRes+, Evidence membrane, H-1, Inference field, Loss ledger, rickurve, The Pull, Turtles, CoBeacon, CoBendyRel, CoLex, CoPoesophy, CoTerms, CoVerse, Plain twin, RELS+, Subset mark, Art phase, CoGame, CoPlay, CoSubstrateSeed+, CoExPublic, CoSane Gap, CoSaneDebt, CoSanity, CoStead, HELD, STAY SANE, CoModule+, CoSoftware+.
- *Core terms with no known rests on:* Challenge cord, Civ1, CoAthene, Termination shock, Upgrade the world, keep the rollback, CME, IA, Supernormal, Synth, Synthkind, CoCyclic, CoEnerget+, CoMetaSign, Echo, Evidence membrane, H-1, Inference field, Leg-smuggling, Loss ledger, Rarely-equals, rickurve, Somerville's Law of Confluence, Three-legged stool, Turtles, CoBeacon, CoRelation, CoVerse, Plain twin, RELS+, Seed not scripture, Subset mark, CoGame, HELD, STAY SANE, CoSoftware+.
- *Core terms with no known loops:* Challenge cord, Civ1, Civ2+, CoAg+, CoAgora+, CoAthene, CoBadLands, CoCommons+, CoContract0, CoContract1, CoDenial+, CoGateway, CoID, CoLaws, CoPay, Core Laws, CoStarChild+, CoTog+, Keeping Door, Mercy rule, Termination shock, Upgrade the world, keep the rollback, CME, CoAngel, CoCivia, CoGoodBad+, CoInfiniCosm+, CoPsych, CoScendence, CoScendent, CoTheatricals, FU, IA, Supernormal, Synth, Synthkind, Being-resolution, CoCyclic, CoGibberTru, CoGoldenBraid+, CoMetaAttractor, CoPlanck+, CoRelagram+, CoRes+, Echo, H-1, Inference field, Leg-smuggling, Loss ledger, Rarely-equals, rickurve, The Pull, Three-legged stool, Turtles, CoBeacon, CoBendyRel, CoMeaning, CoPoesophy, CoRelation, CoTerms, CoVerse, Plain twin, RELS+, Seed not scripture, Subset mark, Art phase, CoGame, CoPlay, CoSubstrateSeed+, CoStonk, CoAlive, CoConfluence, CoEx, CoExPublic, CoFarm, CoHeartbeat, CoSane Gap, CoSaneDebt, CoStead, ExState, STAY SANE, CoBackchannel, CoBridge, CoModule+, CoSoftware+, CoWorkFabric.

## Part 7. Long tail index (name only)

These Co-words appear in the CoLex census (two or more files), the repo token list or the notes, but no meaning was found in this source pack. Plain twins below are read from the name only. Each carries the same seed: *does this name something no existing CoTerm covers? If yes, define it with a plain twin and a test; if not, merge it.*

### CoLex-listed but undefined here (candidates)

- *civic & commons* (17): CoProviderExit (provider exit), CoConsentDrift (consent drift), CoDissentSurvival (dissent survival), CoRightsInvariant (rights invariant), CoConsentRoute (consent route), CoBystanderConsent (bystander consent), CoPublicityGate (publicity gate), CoCommonsReturn (commons return), CoCommunityResilience (community resilience), CoCommunityVeto (community veto), CoConsentDistance (consent distance), CoConsentPreview (consent preview), CoConsentTrail (consent trail), CoFairnessReview (fairness review), CoFederationWinnow (federation winnow), CoHumourConsent (humour consent), CoPrivacyExpiry (privacy expiry)
- *mind & synth* (2): CoAttentionTax (attention tax), CoAttentionYield (attention yield)
- *theory & maths* (19): CoPhysicsBoundary (physics boundary), CoUnitWitness (unit witness), CoInvariantSearch (invariant search), CoMeasurementDrift (measurement drift), CoNullPalette (null palette), CoCausalDiscriminator (causal discriminator), CoConservationCandidate (conservation candidate), CoDimensionTrap (dimension trap), CoDimensionlessBridge (dimensionless bridge), CoFormalizationDebt (formalization debt), CoHyperedgeWitness (hyperedge witness), CoHypothesisCompost (hypothesis compost), CoMetrologyWitness (metrology witness), CoOrdinalHonesty (ordinal honesty), CoProxyFailure (proxy failure), CoSymmetryChallenge (symmetry challenge), CoTheoremQuarantine (theorem quarantine), CoTopologyWitness (topology witness), CoUnitValidity (unit validity)
- *evolution & change* (12): CoEvoPulse (evo pulse), CoContagionThreshold (contagion threshold), CoConvergenceTrap (convergence trap), CoEvoRegret (evo regret), CoHabitDismantle (habit dismantle), CoIdeaEpidemiology (idea epidemiology), CoInnovationRelay (innovation relay), CoMemeDecay (meme decay), CoMutationBudget (mutation budget), CoNormPropagation (norm propagation), CoRegretFrontier (regret frontier), CoSelectiveRecursion (selective recursion)
- *language & meaning* (12): CoMeaningAnchor (meaning anchor), CoTermDiff (term diff), CoTag (tag), CoRelationshipContext (relationship context), CoAliasDebt (alias debt), CoInterpretationPlurality (interpretation plurality), CoLexQuarantine (lex quarantine), CoMeaningResonance (meaning resonance), CoRelGap (rel gap), CoRelOverlap (rel overlap), CoRelationHeatmap (relation heatmap), CoSemanticShadow (semantic shadow)
- *art, myth & play* (9): CoAestheticDiversity (aesthetic diversity), CoArtProvenance (art provenance), CoArtifactSharding (artifact sharding), CoAudienceAgency (audience agency), CoBeautyPlurality (beauty plurality), CoCreativeFork (creative fork), CoFundingIndependence (funding independence), CoPlayfulSafety (playful safety), CoTasteUncertainty (taste uncertainty)
- *economy & value* (20): CoScendentCoincidentals (scendent coincidentals), CoValueVector (value vector), CoContingencyDividend (contingency dividend), CoBenefitDisparity (benefit disparity), CoChallengeDividend (challenge dividend), CoCompensationProof (compensation proof), CoContributorCredit (contributor credit), CoCooperationDividend (cooperation dividend), CoCreditTrace (credit trace), CoDegradedValue (degraded value), CoGrantBoundary (grant boundary), CoGrantOpportunity (grant opportunity), CoIncentiveAlignment (incentive alignment), CoMutualBenefit (mutual benefit), CoPartnerFit (partner fit), CoProjectOwnership (project ownership), CoResourceCircuit (resource circuit), CoSponsorScope (sponsor scope), CoSupplyFragility (supply fragility), CoVendorReplaceability (vendor replaceability)
- *ops: proof & custody* (43): CoClaimBoundary (claim boundary), CoCurrentnessDebt (currentness debt), CoSensorProvenance (sensor provenance), CoTrustRepair (trust repair), CoClaimLineage (claim lineage), CoEvidenceCompression (evidence compression), CoPickupWitness (pickup witness), CoReputationEvidence (reputation evidence), CoTrustCalibration (trust calibration), CoReceiptOrigin (receipt origin), CoStaleGreen (stale green), CoAccountabilityWitness (accountability witness), CoActorAttestation (actor attestation), CoAuditRetraction (audit retraction), CoCitationFreshness (citation freshness), CoCompetitiveTrust (competitive trust), CoCryptographicCustody (cryptographic custody), CoCustodyBoundary (custody boundary), CoElectionWitness (election witness), CoEvidenceAge (evidence age), CoFactBoundary (fact boundary), CoFreshnessVector (freshness vector), CoHelpfulnessWitness (helpfulness witness), CoIncidentRecoverability (incident recoverability), CoProofPressure (proof pressure), CoReceiptDecay (receipt decay), CoRecoveryReserve (recovery reserve), CoReplyEvidence (reply evidence), CoReputationProvenance (reputation provenance), CoReputationRecovery (reputation recovery), CoRestoreFingerprint (restore fingerprint), CoResurrectionProof (resurrection proof), CoSourceDiversity (source diversity), CoSourceLag (source lag), CoSourcePermission (source permission), CoSourceSurvivor (source survivor), CoStalenessGradient (staleness gradient), CoSustainabilityAudit (sustainability audit), CoSynergyProof (synergy proof), CoVisualProof (visual proof), CoBackupProof (backup proof), CoRestoreProof (restore proof), CoWitnessIndependence (witness independence)
- *ops: work & flow* (31): CoWaveFront (wave front), CoClusterMap (cluster map), CoLicenseGate (license gate), CoMxRoute (mx route), CoWaveEquivalent (wave equivalent), CoEthosGate (ethos gate), CoMxAck (mx ack), CoMergePressure (merge pressure), CoMxHold (mx hold), CoOpsLesson (ops lesson), CoRegroupConflict (regroup conflict), CoRegroupDisposition (regroup disposition), CoRegroupMerge (regroup merge), CoRegroupRetire (regroup retire), CoParallelismYield (parallelism yield), CoRewardGate (reward gate), CoWakePredicate (wake predicate), CoWorkAdmission (work admission), CoAccessibilityRoute (accessibility route), CoAdjudicationLoad (adjudication load), CoDelegationCeiling (delegation ceiling), CoEscapeRoute (escape route), CoFlowSpillway (flow spillway), CoGamutPongulation (gamut pongulation), CoLatencyFrontier (latency frontier), CoRetryStorm (retry storm), CoRevocationLatency (revocation latency), CoThroughputTruth (throughput truth), CoUncertaintyCarry (uncertainty carry), CoWipeGate (wipe gate), CoToeLoad (toe load)
- *ops: interfaces & surfaces* (15): CoGraphics (graphics), CoDiagramQ (diagram q), CoCapabilityMap (capability map), CoExposureMap (exposure map), CoSurfaceAmnesia (surface amnesia), CoSurfaceForget (surface forget), CoCaptionConfidence (caption confidence), CoDeviceBoundary (device boundary), CoDeviceDrift (device drift), CoDiagramAmbiguity (diagram ambiguity), CoGraphLens (graph lens), CoMotionTruth (motion truth), CoSceneLineage (scene lineage), CoScreenBurden (screen burden), CoSecretSurface (secret surface)
- *unsorted* (131): CoMetaTrainable (meta trainable), CoRockSqueeze (rock squeeze), CoAnswerTrap (answer trap), CoTidalContract (tidal contract), CoQuestionLadder (question ladder), CoPlacebo (placebo), CoBinder (binder), CoCruise (cruise), CoResidue (residue), CoBinderHelper (binder helper), CoSanitizer (sanitizer), CoForge (forge), CoFree (free), CoNagSignal (nag signal), CoAskRitual (ask ritual), CoUsefulMistake (useful mistake), CoFailurePreserved (failure preserved), CoMxPreclose (mx preclose), CoRockSqueezed (rock squeezed), CoMxFastlane (mx fastlane), CoAskExposure (ask exposure), CoPlatformEnvelope (platform envelope), CoPredictionDebt (prediction debt), CoHitWall (hit wall), CoAdapterContract (adapter contract), CoCIer (c ier), CoExperimentRail (experiment rail), CoMxConflict (mx conflict), CoIntertidal (intertidal), CoMxBlocked (mx blocked), CoMxLease (mx lease), CoObservable (observable), CoLongshore (longshore), CoPatternHarbor (pattern harbor), CoCutSet (cut set), CoTidalAuth (tidal auth), CoResearchBraid (research braid), CoAuthorityLeak (authority leak), CoObserverGap (observer gap), CoOperationalizer (operationalizer), CoCalibrationDebt (calibration debt), CoMinimumCut (minimum cut), CoPowerAsymmetry (power asymmetry), CoAnomalyReplication (anomaly replication), CoAttractorUncertainty (attractor uncertainty), CoConsensusTrap (consensus trap), CoFlourishingCounterfactual (flourishing counterfactual), CoFuturePlurality (future plurality), CoImpossibleControl (impossible control), CoMxAging (mx aging), CoMxBind (mx bind), CoMxRead (mx read), CoPatternTransfer (pattern transfer), CoQAuth (q auth), CoReferenceBuild (reference build), CoAdapterParity (adapter parity), CoDiversityReserve (diversity reserve), CoModelInterchange (model interchange), CoMxMissingness (mx missingness), CoOnrampYield (onramp yield), CoBurdenShift (burden shift), CoEffectFence (effect fence), CoExperienceFriction (experience friction), CoIndependentCorroboration (independent corroboration), CoOptionPreserve (option preserve), CoRecipientFit (recipient fit), CoReliefMinute (relief minute), CoThreatIsolation (threat isolation), CoAdjacencyDeception (adjacency deception), CoAffordanceDiscoverability (affordance discoverability), CoAmplificationHazard (amplification hazard), CoBiodiversityOption (biodiversity option), CoBuildReproducibility (build reproducibility), CoCapabilityLeak (capability leak), CoCareFloor (care floor), CoChannelRetraction (channel retraction), CoCheckpointRelief (checkpoint relief), CoCompositionAlternative (composition alternative), CoContributionLegibility (contribution legibility), CoContributorEmulator (contributor emulator), CoDataMinimization (data minimization), CoDeliveryDistance (delivery distance), CoDependencyDelta (dependency delta), CoDeploymentDebt (deployment debt), CoEmbodimentSwap (embodiment swap), CoEnergyTruth (energy truth), CoEnvironmentFork (environment fork), CoEnvironmentalBurden (environmental burden), CoFailoverFriction (failover friction), CoFallbackReality (fallback reality), CoFanoutStopline (fanout stopline), CoFaultQuorum (fault quorum), CoGuideEscape (guide escape), CoImmutableEdition (immutable edition), CoKen (ken), CoLandingGap (landing gap), CoLinkStrength (link strength), CoMentorIndependence (mentor independence), CoMissingEdge (missing edge), CoMutualismSignal (mutualism signal), CoNegativePattern (negative pattern), CoOpportunityCadence (opportunity cadence), CoOptionSurvival (option survival), CoOutreachSaturation (outreach saturation), CoPairingDebt (pairing debt), CoPeerDisagreement (peer disagreement), CoPermissionGradient (permission gradient), CoProviderEntropy (provider entropy), CoRadioFallback (radio fallback), CoReceiverOnboarding (receiver onboarding), CoReciprocalVisibility (reciprocal visibility), CoReferenceDurability (reference durability), CoReleaseFencing (release fencing), CoScenarioCoverage (scenario coverage), CoSenseFork (sense fork), CoSignalAmplifier (signal amplifier), CoSkillTransfer (skill transfer), CoSnapshotHonesty (snapshot honesty), CoSocialExternality (social externality), CoStatusMisread (status misread), CoSwitchingRelief (switching relief), CoUnknownHarvest (unknown harvest), CoWebCam (web cam), CoCorrelatedBlindspot (correlated blindspot), CoModelFallback (model fallback), CoModelSubstitution (model substitution), CoPreset (preset), CoReceiverFriction (receiver friction), CoRitualQuestion (ritual question), CoSharedFate (shared fate), CoSod (sod)

### Possible, most widespread (20 or more files, or seen in a book)

- *civic & commons* (91): CoProtocolConstitution, CoPublicDissent, CoPolicy, CoPolicies, CoVoteSurf, CoGuardianAction, CoStewardsJournals, CoGovernor, CoPublicMirror, CoGatewayPolicy, CoSteadGovernance, CoDownloadsSteward, CoRelationalGovernor, CoMemoryGovernance, CoFarmPolicy, CoSteadPolicy, CoSemanticGovernance, CoCoordinationCommons, CoPublicBridge, CoExit, CoExitRule, CoPublicCandidate, CoPolicyGraph, CoDissentLoad, CoRightsTax, CoMutationPolicy, CoGuardianFlags, CoPrivacyScope, CoPublicSeed, CoRelateGuardian, CoPublicDecay, CoFairFlow, CoVote, CoVoteSurfs, CoPublicityStunt, CoPrivacy, CoAccountExit, CoFairs, CoCivicLens, CoPublication, CoStewardSurf, CoConsentConfidence, CoMeaningRights, CoSemanticConstitution, CoSemanticFederation, CoAmbitionGovernor, CoPolicyException, CoVoteLedger, CoCivicKarma, CoDateExit, CoResourceGovernor, CoCommunityReviewed, CoPublicProof, CoConsentAdequacy, CoPolicyCandidate, CoRoutingPolicy, CoGuardianConvergence, CoPublicLaunch, CoGovernance, CoPrivacyState, CoUserRights, CoPublicSurface, CoRights, CoRlChild, CoStewardCouncil, CoConsentWhoops, CoJusticeArena, CoSurfaceRights, CoCommonsMine, CoConsentState, CoGoverningIndex, CoPublicReal, CoQuestionCommons, CoRelateCommons, CoResponseRight, CoRightsEnvelope, CoSemanticPrivacy, CoTrustCommons, CoLaw, CoConsentGraph, CoPostingPolicy, CoPrivacyCurtain, CoCommunity, CoPrePublic, CoRehydrationRight, CoConsentWash, CoDisclaimerPublic, CoEvoPolicy, CoExportRight, CoPriPublic, CoVoteSurts
- *mind & synth* (51): CoViaAura, CoSynthetic, CoMind, CoAuraCampaign, CoMindDrift, CoMindBridge, CoMindAgency, CoMindTranslation, CoMindLiteracy, CoMindState, CoMindRisk, CoMindPattern, CoMindLike, CoMathMindspace, CoHuman, CoDreamFlow, CoSynth, CoMindEthic, CoAttention, CoDreamSort, CoMindPressure, CoSentience, CoAttentionFlow, CoAttentionDebt, CoEmotion, CoHopes, CoSynthal, CoMindspace, CoAttentionBudget, CoStatusAura, CoHumanGate, CoAttentionBreath, CoHumanFit, CoSynthReal, CoDreamware, CoHumanTouch, CoCognitionRamp, CoDreamCycle, CoDreamsConcurrent, CoMindShock, CoDreamtime, CoHopeArbitration, CoHumanEngagement, CoMindShare, CoAttentionRepair, CoSynthCulture, CoSyntheticImage, CoHumanSurface, CoSentienceAccelerant, CoDisclaimerSynth, CoPriSynth
- *theory & maths* (52): CoPrime, CoPrimeDrop, CoMath, CoTheoryLayers, CoPrimes, CoTheoryCiv, CoSteadTopology, CoHypotheses, CoDeltaNull, CoTheoryEvo, CoPrimitive, CoPrimitiveDoctrine, CoMediaPrim, CoPrimarium, CoMxFormalism, CoMeasure, CoNullA, CoMathways, CoTheoryCivilization, CoEvoTheory, CoSurfPrime, CoPrimeCluster, CoMeasureFabric, CoPrimeCoordinator, CoNullWisdom, CoFormallyCertified, CoPrimeRoutes, CoMeaningUnit, CoProxyData, CoPrimeExperiment, CoPrimeCyclers, CoMathPri, CoOomphPrime, CoMathPrim, CoInfin, CoPrimy, CoSurfaceCausality, CoPrimeCarousel, CoProxyView, CoPrimeMost, CoNullPolaris, CoDimensionality, CoInvariantMeaning, CoMeaningCausality, CoPrimitiveRisk, CoPhysics, CoPrimitiveLeak, CoSeedPrime, CoTheoryEmergence, CoArtInvariant, CoMeasurementInteraction, CoNullFocus
- *evolution & change* (42): CoAutoEvo, CoEvoEvermore, CoEvoDelta, CoConvergenceManager, CoEvoFoibular, CoMutationJitter, CoEvoEligible, CoGraphicEvo, CoFoibularEvo, CoEvolution, CoEvolutionary, CoEvoEx, CoMeme, CoTermNormalization, CoAllEvo, CoConvergenceFrag, CoEvoMonitor, CoEvoPrompt, CoModuleEvo, CoEvolutionAxis, CoMutateGate, CoSpiralFailure, CoMemeable, CoEvolves, CoNormalize, CoEvoContract, CoMutationBoundary, CoRelationEvolution, CoConverge, CoEvoCredit, CoEvoSemantics, CoNextMutation, CoRootEvo, CoSemanticSuccession, CoEvoSoft, CoGlobalEvo, CoMutationField, CoNormalizedPayload, CoNormativeRelation, CoArtSelection, CoLabelEvolve, CoMemeticYield
- *language & meaning* (201): CoSymantic, CoRepTag, CoLexCandidates, CoScripTag, CoTermGraphics, CoIndexes, CoRelIndex, CoGlyphRails, CoIndexContract, CoTermCards, CoTermCandidates, CoGlyph, CoPlatRel, CoLexCandidate, CoCollectibleTaglines, CoRepTags, CoSemanticFabric, CoWordClash, CoTermDrift, CoIndexScan, CoSemantic, CoRelPersist, CoTermMark, CoRelations, CoSemanticSubstrate, CoMeaningOps, CoTermsBorn, CoRelationalMetabolism, CoGibberCtrl, CoLexLineage, CoAliasClobber, CoRelational, CoLexFlags, CoCollectiblesTaglines, CoTermSluice, CoLexSift, CoMeaningArts, CoRelationalAdmission, CoShareIndex, CoScripTags, CoSurfaceCanonical, CoTermPressure, CoAgentRelational, CoRelGov, CoLexGraph, CoSemanticQuarantine, CoWord, CoIndexesSample, CoTermObject, CoGibberNote, CoIndexesReview, CoSemanticCodec, CoTermClouds, CoLexPromotion, CoMeaningReflex, CoObjectRelation, CoMeaningBinder, CoMeaningEnvelope, CoMeaningForensics, CoRelationalAutocycle, CoSemanticEcology, CoMeaningCalibration, CoMeaningClimate, CoScaleGlyph, CoTermOpti, CoLexEndpoint, CoMeaningDebt, CoTermCloud, CoTermed, CoAntiTermable, CoCollectibleTagline, CoStateIndex, CoRelationalAmbition, CoTaglines, CoFutureRel, CoTermDriftlet, CoTermOps, CoWhateverCanon, CoAntiMeaning, CoRelObject, CoRelationVector, CoRitualMeaning, CoLexGuard, CoLexHome, CoMeaningKernel, CoLexBound, CoTermClobber, CoLexSeed, CoLexTangle, CoMeaningFabric, CoMetaMeaning, CoRelationalCurrentness, CoTermRetokenizer, CoEmbodiedMeaning, CoMeaningStrategy, CoSemanticImmune, CoTermFamilies, CoAliasBloom, CoRelationsAtlas, CoSemanticCore, CoSemantics, CoTermFog, CoGibberOps, CoLexGarden, CoLexSpore, CoMeaningCurrent, CoSpell, CoTermSeed, CoMeaningDelta, CoMeaningEmbodiment, CoMeaningWeather, CoRelationRegistry, CoMotherLex, CoTermObjects, CoMeaningObject, CoLexReviews, CoMeaningSource, CoTermsCandidates, CoDeltaTags, CoFunnyTerm, CoLexDrift, CoMeaningEcology, CoTerminologies, CoCanonCandidate, CoRelationals, CoTermCanonicalization, CoMeaningSubstrate, CoRelationalAlready, CoWinkTerm, CoBreathIndex, CoGlyphStack, CoIndexEndpoint, CoLexSluice, CoLexSluiced, CoPredictionRelationals, CoRelationalSchool, CoTermCount, CoTermPin, CoFractalMeaning, CoLexReflex, CoMeaningPrediction, CoOrthMeaning, CoAccessibleMeaning, CoFutureMeaning, CoLexClobber, CoLexIndicator, CoMeaningExtinction, CoMeaningInvasive, CoMeaningNiche, CoMeaningSpread, CoMeaningSurvival, CoPatternRel, CoPromptRel, CoRelCoverage, CoRelProjection, CoTermStorm, CoMeaningArchaeology, CoMeaningEffort, CoMeaningEntanglement, CoMeaningField, CoMeaningRecovery, CoMeaningSimulation, CoRelComparable, CoRelConstraint, CoRelationKernel, CoSemanticAccessibility, CoSemanticBankruptcy, CoSemanticBench, CoSemanticBoundary, CoSemanticCounterfactual, CoSemanticCurrent, CoSemanticDebt, CoSemanticEntropy, CoSemanticGauge, CoSemanticHysteresis, CoSemanticNegotiation, CoSemanticOptionality, CoSemanticRelativity, CoSemanticTreaties, CoLexDelta, CoMeaningFork, CoMeaningQuarantine, CoSymanticCore, CoTermAntibody, CoTermAppocalypse, CoLexState, CoCodeCanonical, CoMeaningBankruptcy, CoMeaningTreaty, CoLexBloom, CoRelDownscope, CoRelLift, CoRelMeta, CoSemanticDiff, CoTranslationLoss, CoAccessTag, CoAlias, CoGlyphClobber, CoServiceRelation, CoTermCapture, CoTermStaging
- *art, myth & play* (59): CoFunometer, CoSongMesh, CoArtifactManifest, CoDatingGame, CoArtifactCustody, CoHumour, CoStory, CoStoryBoard, CoMusicPlane, CoBeauty, CoTurtleStop, CoPlayableStory, CoArtFrontier, CoMyth, CoPlaySchool, CoConceptClouds, CoArt, CoFunometerSeed, CoCiviumArtifact, CoConceptCloud, CoArtTutor, CoBeautyFabric, CoArtifactSurvivorship, CoArtifactCompanion, CoPlayStory, CoCreativityPivot, CoPlayCiv, CoTurtleDepth, CoArtifact, CoEditorMusical, CoAckCloud, CoMythoOps, CoMythologyDrift, CoPlayerRoll, CoPriHumour, CoNamePlay, CoTurtleStack, CoArtifactRegistry, CoGameReal, CoMythosReal, CoRealMythos, CoModuleStory, CoMythicCompression, CoStoryGravity, CoArtifactLink, CoPlayFabric, CoArtCustody, CoArtDrift, CoArtFork, CoArtGenome, CoPlayGroup, CoArtMemory, CoArtSeed, CoArtSurface, CoArtWitness, CoDisclaimerMythos, CoPlayer, CoSongField, CoSongSeeds
- *economy & value* (28): CoCollectible, CoResourceBroker, CoValue, CoBenefit, CoToken, CoPartnerFilter, CoBadgeCollectible, CoPayback, CoBuxGraph, CoPayForward, CoCollectiblesAccount, CoSimulationCredit, CoCollectiblesFames, CoBenefitGate, CoCollectiblesBridge, CoCollectiblesGuardrails, CoDeedToken, CoMarginalValue, CoResourceAttractor, CoPayloadDensity, CoOwnership, CoMarketing, CoValueFlow, CoEconomics, CoTextTokens, CoVendorExtensionals, CoResourcePool, CoValueWash
- *ops: proof & custody* (112): CoFresh, CoParseProof, CoTrustSpine, CoSources, CoGraphicsIntegrity, CoSourceNet, CoCiviumRecovery, CoBackup, CoSourceSurface, CoProof, CoBackups, CoAttestation, CoMxFactory, CoLocalAudit, CoStale, CoDeedFactory, CoCiviumBackups, CoSyncAudit, CoReassemblyProof, CoTrust, CoSourceGraph, CoReceiptLineage, CoTrustPresentation, CoPulses, CoTrustExposure, CoAuditSim, CoCurrentness, CoMemoryAudit, CoReceiptRef, CoPulseModulation, CoPermissionClaim, CoBreaths, CoClaimsLinter, CoBreathHold, CoSourceReturn, CoBarReceipts, CoSteadReceipts, CoSourceLeverage, CoAllSource, CoHeartbeatEvent, CoProofFrag, CoBreathingCore, CoReceiptPlan, CoReceipts, CoAliveTakeover, CoReceiptPlane, CoInfrastructureAudit, CoBackupInventory, CoTrustRamp, CoAliveEnough, CoAllCustody, CoCiviumBackup, CoClaim, CoVerifier, CoEvidenceCard, CoProvenanceCard, CoFactory, CoIntegrity, CoReceiptVerifier, CoClaimabilityChecksum, CoEvidenceCards, CoAlivePlus, CoFirstBreath, CoFreshness, CoVerificationLabels, CoVerificationManifest, CoCitation, CoRestore, CoPulseState, CoEvidenceBacked, CoLandingAudit, CoPeerAttested, CoAntiClaim, CoAuditSluice, CoWorkClaim, CoProofView, CoSourcePin, CoQualityVerifier, CoCustody, CoAliveKey, CoReceiptField, CoBreathed, CoSourced, CoFactorX, CoBreathGate, CoGrowthEvidence, CoProofState, CoFetchVerify, CoReceiptEvidence, CoRecoveryIncident, CoBridgeEvidence, CoCitationEnvelope, CoCurrentnessGate, CoLineageProof, CoQuietAlive, CoReceiptId, CoIntegrityKernel, CoSourceBinding, CoBreathFake, CoProofedDisclosure, CoSourceLicense, CoEndPulse, CoSourcesRoot, CoFreshBridge, CoSourceRecord, CoStaleRebootstrap, CoTextSource, CoAudits, CoSourceBouncer, CoSourceRegistry, CoPriAudit, CoSourceWell
- *ops: work & flow* (265): CoModuleEcology, CoParallelityFabric, CoModuleCompose, CoStacks, CoAckSurface, CoCluster, CoWave, CoPrompt, CoModuleProductization, CoPrompts, CoCrystalStackfield, CoPingPong, CoOptimaxLatch, CoAckBack, CoGatewayRole, CoLabelOps, CoPongs, CoRouteSoak, CoMapStacks, CoStacksSuite, CoAckDrop, CoPriors, CoFanIn, CoWork, CoAckReview, CoAckCandidate, CoAcks, CoPingAll, CoFlow, CoPingable, CoModuleFrag, CoFanOut, CoPingables, CoStacksAuto, CoAckLaundering, CoRealityGate, CoClusterBroadcast, CoClusters, CoDelegation, CoStack, CoAllRegroup, CoGate, CoMerge, CoStacksRegistry, CoFloodGates, CoWaveWrapper, CoSurfSync, CoClusterOps, CoToolGate, CoModuleMake, CoNativeOps, CoModuleManifest, CoPingReceiver, CoBoogieRegroup, CoWake, CoRoute, CoFlows, CoBoogieAdmission, CoAckManifests, CoAckRewisings, CoAckCredential, CoModuleFade, CoReviewGate, CoWaveDispatch, CoGates, CoStackMorph, CoAckCard, CoClusterChirp, CoFlowable, CoOpsAbbrev, CoAmbiguityBudget, CoPongExporter, CoPreRails, CoSyncFuture, CoBroadWave, CoMergeGate, CoGatewayPlans, CoProbeAck, CoCarryExternalization, CoDisclosureGate, CoGluOps, CoPongLedger, CoMxLoad, CoPreFrame, CoWorkPack, CoDeedBlock, CoStacksBlueprint, CoRegroupBoogie, CoBootGate, CoOwnedWork, CoParallelMesh, CoPromptStaging, CoWorkOps, CoGatewayInventory, CoClusterPickup, CoOpRegistry, CoPings, CoWaveDeclaration, CoConceptClusterer, CoAckReliability, CoAuthorityAck, CoGatewayZones, CoReviewRouter, CoCarrySluice, CoPromptBridge, CoTidalPre, CoPreAttach, CoGraphicCluster, CoModuleBadges, CoPreInsert, CoPreRail, CoBreakdownGate, CoPriorMetabolism, CoInfrastructureRegroup, CoPongSurface, CoLoadHallucination, CoPromptEnvelope, CoStacksPilot, CoDeedMonitor, CoFleetClosure, CoModuleRegistry, CoClusterShare, CoGatewayMonitor, CoPrior, CoSideLoad, CoBudget, CoModuleStrategy, CoPongExports, CoSyncPlus, CoPongLite, CoCarryDump, CoClusterRebind, CoGuardGates, CoWildGate, CoModuleCandidate, CoPromptStager, CoWorkObject, CoPongable, CoClusterSync, CoExposureGate, CoWaveRitual, CoPromptBoundary, CoDelegate, CoFlowLag, CoSyncOutbox, CoPreLocal, CoPriorGraph, CoHomeCluster, CoParallelWave, CoWaveSense, CoAckGhost, CoFan, CoFanRoute, CoParallel, CoPromptMisdirect, CoActionAck, CoBindingOps, CoDelegationTarget, CoIntStack, CoPingLine, CoWorkflowMining, CoClobberGate, CoPinger, CoPromptAdvisory, CoStacksProgress, CoGraphicsPriority, CoRegroupOptimally, CoAllStack, CoSyncing, CoFlowActualization, CoWaveHitch, CoAckContract, CoFleetProjection, CoRollbackGate, CoTideGate, CoDeedable, CoModuleInterface, CoPingEnvelope, CoWingStack, CoAutoPrompter, CoDeeding, CoExGate, CoFlowables, CoReplayPressure, CoSyncWave, CoAckDrops, CoModuleCandidates, CoDeeded, CoPreInit, CoScendenceStack, CoWaveSet, CoAllStacks, CoPrecedentGate, CoPulsarGate, CoAckRegroup, CoPongables, CoPromoteGate, CoStackVertical, CoWorkspace, CoFlowSet, CoMemBudget, CoRealOps, CoTruthGate, CoClusterAutospawn, CoFlowableEdge, CoMicroWave, CoMxWave, CoPongMagenta, CoPrettyOps, CoPromptArchitect, CoSelfPressure, CoStacksRunbook, CoWaveEnvelope, CoWaveHelix, CoAckLanding, CoClusterAdvisory, CoExploreBudget, CoNextGate, CoPriority, CoWaveCircle, CoWorkMode, CoLoad, CoOpsReal, CoParallelMetrics, CoReleaseGate, CoScendenceGate, CoStacksBridge, CoSupportRoute, CoWaveShout, CoWaveStaple, CoClusterRoster, CoContinuityCluster, CoMultiWave, CoPreInjection, CoResponseRouter, CoWaveAhead, CoWaveMax, CoAckBackchannel, CoAckClassifier, CoCredulityGate, CoModuleSocial, CoOpsFabric, CoParallelityTrace, CoPreExposure, CoPressureGauge, CoRelianceBudget, CoStacksMilestones, CoTranscreationGate, CoAcked, CoCarryDumps, CoCarryPacks, CoClusterTrails, CoPreIngest, CoStagePressure, CoHoldActive, CoWaveShredding, CoWorkGroup, CoWorkflow, CoDisclaimerOps, CoGoodwillFlow, CoKernelStack, CoModuleResult, CoPingFrame, CoPriorPreservation, CoPriorityFog
- *ops: interfaces & surfaces* (138): CoSurface, CoBufferView, CoRootSurf, CoHomeSurface, CoVisual, CoDiagram, CoEditorGraphics, CoRickBar, CoGraphicObject, CoDiagramBinding, CoSurfaceBuffer, CoVoiceDevice, CoSurfaceMisbind, CoReadSurface, CoVisualSeedpacks, CoSurfBash, CoBraidMap, CoSurfaceRegistry, CoGraphicsCatalogue, CoRenderAdapter, CoAlignmentMap, CoRelaySurface, CoSurfaceEnv, CoChatMap, CoSurfaceBroker, CoGraphicObjects, CoDiagramPlane, CoMemoryMap, CoView, CoSurfDrift, CoSurfGlobal, CoGraph, CoScreenshotContext, CoGraphic, CoSurfaceCanvas, CoGraphs, CoSurfCrystal, CoScreens, CoOpportunityGraph, CoSurfMorphology, CoRenderObject, CoPrefSurf, CoSurfWrapper, CoReliabilityDiagrams, CoDirectView, CoEyesLocal, CoRenderRequest, CoVerityMap, CoVisualSeed, CoBuffetView, CoRenderPlanner, CoSurfaces, CoEyesObserver, CoWaysMap, CoDevice, CoClobberMap, CoNetworkMap, CoFamiliaMap, CoDiagramSet, CoGraphicDescriptor, CoSurfSphere, CoSharedSurface, CoNoteSurface, CoSurfacePanel, CoBadgeDisplay, CoBadgeVisual, CoSurfAll, CoFutureGraph, CoSurfaceSlip, CoSurfing, CoMapArch, CoDiagramWebhook, CoScreenshots, CoMaps, CoMapGraphs, CoLineageLens, CoMappedTo, CoVisualFinder, CoConflictGraph, CoHalos, CoScopedView, CoSurfRecord, CoDriveMap, CoLocalSurface, CoSurfer, CoGraphicSeed, CoMapGraph, CoMomentumGraph, CoOptionalityGraph, CoPostingSurface, CoTrajectoryGraph, CoDebtGraph, CoExistentialismMap, CoEyesReadout, CoMapProjection, CoDiagramA, CoRenderFabric, CoSelfSurf, CoReviewSurface, CoObserverMap, CoSurfState, CoBuildSurface, CoChatSurface, CoSideEye, CoTideSurface, CoTimeSurface, CoKnowledgeGraph, CoOperationalGraph, CoAuthGraph, CoDocSurf, CoRitSurf, CoSurfaceManifest, CoRenderLineage, CoRenderGuard, CoSurfCard, CoAppealSurf, CoHaloLens, CoSurfaceTargets, CoFeedbackSurf, CoSurfBook, CoSurfaceContinuum, CoSurfee, CoEyesLite, CoBondGraph, CoDeviceFabric, CoEyesRoot, CoGraphRoot, CoGraphiti, CoMapUniverses, CoSurfRefinement, CoSurfaceBindings, CoSurfaceProjection, CoContractGraph, CoEyesCapture, CoFeedbackSurfs, CoMegaScrollerable, CoPetSurf, CoSurfable
- *unsorted* (1847): CoOffline, CoVault, CoHelp, CoGroupBuild, CoCartesian, CoRandomness, CoNaturalEnd, CoPalindrome, CoGroupPair, CoPhilo, CoPairing, CoMiddleware, CoObject [book], CoEditor, CoTwilight, CoOrgs, CoBadger, CoReaderPanel, CoTidal, CoHome, CoTilde, CoHitch, CoReality, CoReadproof, CoTildeGuidance, CoHybrid, CoArchive, CoDiscover, CoNoClobber, CoValidate, CoCompare, CoPrivate, CoObjectConversion, CoReal, CoBlast, CoDot, CoBuild, CoSpot, CoFish, CoObjects, CoBlock, CoWatch, CoReuse, CoAmbig, CoParticipantEdge, CoObjectDescriptor, CoNag, CoAuth, CoStandardsBridge, CoHowTo, CoChat, CoLabelRail, CoAway, CoState, CoInt, CoMedia, CoSec, CoCatchUp, CoProp, CoFed, CoSystemicTransition, CoRelate, CoPlan, CoInfra, CoObjectification, CoOrg, CoContinuum, CoLiveMetrics, CoCatalogue, CoThesis, CoReviewSweeps, CoLocal, CoCore, CoVids, CoMetaTrainables, CoShake, CoBlockBridge, CoCodePlane, CoShareHub, CoBlastRadius, CoShare, CoInfrastructure, CoSluice, CoSurvivalBraid, CoShadowRealm, CoMetaTrain, CoRails, CoBonkers, CoHandle, CoScrib, CoNags, CoKernel, CoProServe, CoSpine, CoNotifyReal, CoGodspawn, CoBadge, CoPost, CoWobble, CoPlanRels, CoStain, CoRealityCandidate, CoBuffet, CoAgent, CoRels, CoTimeReconciliation, CoStyle, CoGbx, CoModelFabric, CoAcctMedia, CoDrift, CoExRate, CoMegawave, CoVirtuousCycle, CoRootKernel, CoCrypto, CoSolresol, CoWEs, CoMxCandidate, CoGodClone, CoHistoricalIntake, CoFoible, CoFade, CoCandidate, CoBall, CoAllOwned, CoResearch, CoPunct, CoArmada, CoLab, CoIntent, CoTideTx, CoWhatever, CoMemory, CoPhD, CoDemo, CoSoftwareComparison, CoMasterPlan, CoLocalGuard, CoReals, CoNoNod, CoHolo, CoAllOn, CoBeaut, CoExFirst, CoContracts, CoFirstBind, CoBorked, CoEthos, CoHousekeeper, CoFeatureGhost, CoPhil, CoWish, CoZombieAimed, CoCard, CoContinuityFabric, CoProduct, CoFutures, CoRootAssets, CoLearning, CoTide, CoExDebt, CoSteadDirect, CoCollections, CoAuthChain, CoCan, CoCant, CoOPrient, CoContributor, CoRick, CoDriftAssist, CoHoloFrag, CoSteadFallback, CoLazy, CoToolRadar, CoActivityField, CoBlocks, CoHomes, CoResonance, CoSelf, CoOthers, CoDocs, CoBloat, CoAffordances, CoMetrics, CoSteadRoot, CoRulz, CoReviews, CoCiviumBulk, CoProfile, CoProtocols, CoMxs, CoAfterlife, CoAmbition, CoColour, CoCycle, CoLocalMockups, CoPkg, CoArena, CoPathRefs, CoToolbelt, CoCopyBlock, CoOrient, CoCloak, CoMediaLineage, CoDescriptorAtom, CoMemoryDump, CoSeedTrillion, CoBlabex, CoClass, CoStage, CoSwarm, CoMem, CoMackwaveAmped, CoClobber, CoDockNative, CoStatusCard, CoValence, CoBootHard, CoFractal, CoRiz, CoMagical, CoNotes, CoPrep, CoRecognition, CoTips, CoBreakGlass, CoBabelFish, CoTail, CoGrowth, CoOrig, CoPhaseLock, CoSteadNetwork, CoAccountDelta, CoWob, CoSig, CoOpenLead, CoReel, CoTraining, CoPattern, CoAllArchitecture, CoCiviumRoot, CoNumPad, CoSteadInventory, CoHelm, CoPredictives, CoTools, CoFarmDir, CoLitPlane, CoFooter, CoMesh, CoQOff, CoLayering, CoRef, CoObserve, CoSideNote, CoGov, CoLedger, CoDemand, CoAsphyxiation, CoCiviumReality, CoTidalRitual, CoFuture, CoManifest, CoObjectCandidate, CoInsights, CoHire, CoBridgePlus, CoMoods, CoGrease, CoPair, CoContributors, CoBoot, CoHere, CoHelper, CoSendence, CoForkLab, CoCivites, CoGenexis, CoPlausibleDeniability, CoStability, CoLaunch, CoInput, CoConcepts, CoJustification, CoObjectified, CoSuperFramework, CoHandshake, CoBorkedBackslide, CoField, CoSteadFirst, CoAccess, CoDecay, CoFutureFabric, CoTidalContinuity, CoEvergreen, CoWorry, CoAllAtlas, CoNodeMesh, CoResilience, CoBriefModel, CoProjectionPrematurity, CoRemainPrivate, CoVoice, CoAuto, CoCivum, CoSuper, CoFramework, CoPickup, CoAthen, CoInBetween, CoProjection, CoCarrierDensity, CoCollabPlane, CoSentinel, CoTidalTransition, CoCurrent, CoPulsars, CoCampaignRunway, CoMxSketch, CoPeng, CoRealityChain, CoModelConveyance, CoAffordanceCanvas, CoCaveatTarget, CoCycleApocalypse, CoLayeredProjection, CoMediaManifest, CoReviewNote, CoStains, CoNotNews, CoReversal, CoRelay, CoSchools, CoBind, CoMetaphore, CoEtc, CoMediaSidecar, CoMxTidal, CoObjectTrans, CoTidals, CoDraftOnly, CoEarnKeep, CoIndependence, CoMandateClarifier, CoReviewRequired, CoMiner, CoPack, CoPaste, CoTrain, CoOrth, CoContext, CoLoopCore, CoObjectDeclaratives, CoOutbox, CoFoundry, CoGhostAnchor, CoShadowMesh, CoAuthority, CoThesisSignal, CoGrue, CoRealityHaze, CoSubClus, CoChallenger, CoEthic, CoExScore, CoMandate, CoYong, CoOnramp, CoTree, CoRelayRegression, CoBattery, CoOomphClock, CoAtPlus, CoDeltaBinding, CoWishes, CoAccounts, CoDelta, CoFamiliaSetup, CoBook, CoTrace, CoClear, CoContextRail, CoHighlight, CoPop, CoProtus, CoSneak, CoBorrowKit, CoCheckpoint, CoCone, CoHighPower, CoLegacyRels, CoPredictive, CoSignalSubstrate, CoTool, CoTouch, CoTower, CoTplus, CoDependencySovereignty, CoZeroHeader, CoAnnotation, CoContactSheet, CoGlow, CoMetaAttracter, CoFeedback, CoLead, CoProductiveLiveness, CoGrok, CoList, CoOutreach, CoMxBackfill, CoNarrativeLeverage, CoPersonal, CoArch, CoResidualScavenger, CoPulz, CoLivingHighlight, CoVacationReturn, CoVuTru, CoBack, CoCommandModel, CoErie, CoLayerMobility, CoSecretBroker, CoPathed, CoStart, CoNext, CoBarState, CoConcurrency, CoScarce, CoSeedings, CoTailGuard, CoDeets, CoEventEnvelope, CoPaideia, CoReviewOutreach, CoSteadDryrun, CoDiminish, CoStim, CoJustify, CoYang, CoYing, CoFaith, CoIps, CoRelateIntent, CoRelateProfile, CoRelateSchedule, CoTendril, CoBurst, CoGrab, CoHaiku, CoHiddenOntology, CoSteady, CoAmbiguity, CoCapturePercolation, CoCating, CoCombo, CoLegalVault, CoPark, CoRailRebinder, CoAdvisory, CoExBridge, CoShareLag, CoBacklog, CoCopyPilot, CoFoibleRecurrence, CoInvest, CoLimbo, CoMilestoneCalendar, CoHelperProductization, CoLif, CoMess, CoReflex, CoScendarium, CoWhateverCandidate, CoEvent, CoTeam, CoAllLists, CoDescriptorAtoms, CoEnergyVortex, CoGodList, CoLists, CoNonList, CoNotList, CoRescue, CoTimeAwareness, CoAllMandates, CoAuthorityBounds, CoBindingsScape, CoElse, CoExRefs, CoLineage, CoStax, CoAcademyCandidate, CoAsk, CoCorpusShelf, CoDone, CoHarnessKernel, CoVerdict, CoBadLand, CoCivite, CoLife, CoMirror, CoStateX, CoGrunt, CoRitual, CoSigns, CoSurge, CoCards, CoCase, CoCrux, CoPathing, CoConcept, CoHowTos, CoMackPlus, CoHayrick, CoStrategy, CoSydney, CoTip, CoAuthorityCheck, CoDescriptorFrag, CoHeaderZero, CoNetwork, CoRep, CoReviewFrag, CoAcad, CoConstellation, CoHeader, CoMilestoneSnapshot, CoBrand, CoCountermeasureCard, CoThreatCard, CoHandover, CoIntentPark, CoLive, CoPotentials, CoVows, CoAction, CoAttractorPull, CoFlyThrough, CoPet, CoSanitize, CoAccelerationRail, CoStable, CoSteadParked, CoBounce, CoFlagTrap, CoGem, CoLocalModel, CoSiteMesh, CoSwapMeet, CoCiviumRelay, CoPhoenix, CoRoleGuard, CoDex, CoModel, CoScratchTrash, CoCatch, CoRailRebind, CoRoleTypecast, CoTideReview, CoLearningPlane, CoLicensePlane, CoNewbie, CoNotePad, CoNumbnuts, CoPermissionPlane, CoReader, CoCodex, CoDriftOrchestrator, CoProtocol, CoRole, CoYoda, CoAllSha, CoArchitecture, CoClobberGuard, CoHaze, CoLineageKeeper, CoRicks, CoTrove, CoAdinkra, CoBackChat, CoFocus, CoImmuneCampaign, CoOomphScore, CoPlaceholder, CoRant, CoReceiver, CoBreak, CoDownloads, CoFailClosed, CoIssueBridge, CoManualKick, CoPathings, CoPunt, CoReach, CoSensor, CoContracted, CoDoSet, CoEducation, CoHijack, CoOomphMeter, CoRuv, CoDeprecate, CoEncap, CoMissing, CoReviewInspections, CoVid, CoAntiLoop, CoGenesis, CoInfluence, CoPast, CoRespect, CoWorld, CoCatalogueStager, CoDating, CoFin, CoGrimlin, CoLoginChurn, CoMed, CoMeta, CoMultiCurrent, CoOptionalities, CoTriPie, CoTruth, CoCiviumOnly, CoDirectStyle, CoEnterprise, CoGift, CoInferStyle, CoLearningDelta, CoTax, CoBadges, CoBraidGold, CoMemoryAdapter, CoStandardCard, CoSysAll, CoCiviumPrivate, CoEthics, CoLookedAfter, CoPetitor, CoProduce, CoRun, CoTrill, CoEneget, CoForgive, CoMwRebootstrap, CoRemix, CoRiskProfile, CoShrink, CoSpan, CoStagingDensity, CoThesipedia, CoAllPointer, CoEpistemicEcology, CoMandateFog, CoNex, CoQuestion, CoReWis, CoTwilightHarvest, CoBootCard, CoCanGov, CoCulturals, CoDecisionDiary, CoDumbdon, CoEntropy, CoHarbour, CoLumpSum, CoManifestReconciler, CoMining, CoPrepay, CoSuite, CoVsWatch, CoCareContract, CoDatePlan, CoDoodle, CoFlagTraps, CoGlossPiss, CoInfraBmk, CoInfraNet, CoPerspective, CoPrecedentSet, CoRelatePseudonym, CoSalute, CoBootHarness, CoBoundFinder, CoDecision, CoHiku, CoIntake, CoParticipationEcology, CoRantKeeper, CoResidual, CoRoster, CoBeat, CoCharis, CoCivars, CoCiviaWay, CoHandleSeed, CoHistory, CoRealCandidacy, CoRisk, CoScribDescriptor, CoBadgeStudio, CoClone, CoEigen, CoMould, CoMxDraft, CoPostingCandidate, CoRelayLayer, CoSprint, CoAccessRail, CoAllPloughback, CoAudio, CoCaughtUp, CoDumbdonAtlas, CoEngineRun, CoFuturePredictive, CoLearnarium, CoObjectify, CoRail, CoSkillForge, CoSynergizing, CoBootSoft, CoCIable, CoCiviaStyle, CoForward, CoMetricsScore, CoPurge, CoTigerWatch, CoTwi, CoWrongPlus, CoAuthInterrupt, CoCapacity, CoHorseCart, CoParked, CoPlasmaThread, CoProgressVector, CoRead, CoRelease, CoSha, CoWrite, CoYacht, CoCadence, CoFirstUse, CoLegal, CoPrism, CoRewising, CoRosetta, CoSchola, CoSelves, CoSerendipity, CoSpark, CoSun, CoVis, CoHAy, CoInheritance, CoIntEx, CoPersona, CoRelayDebt, CoRewised, CoScope, CoTeachBack, CoAna, CoBadgeCard, CoMeetUp, CoMirage, CoNagDebt, CoOomphMax, CoProductContracts, CoRanch, CoRetire, CoStonehenge, CoSubstrate, CoSystemics, CoYachtFlotilla, CoAuthorityLease, CoDeprecation, CoDispo, CoInfraRepair, CoProtoCat, CoRealization, CoSidRegistry, CoSite, CoSkin, CoStaging, CoBadgeCert, CoBadgerCore, CoDeprecator, CoDim, CoHelperRealm, CoIdea, CoLearningLedger, CoLiving, CoMxOutbox, CoPathling, CoPatternRealm, CoReef, CoTideBreak, CoUnderstudy, CoAnchorSet, CoCollective, CoCulturalFidelity, CoDoubles, CoExtract, CoHorizon, CoInsight, CoNetworkDiag, CoReturnShape, CoShadow, CoSpawn, CoTopDoggy, CoAddress, CoBuoy, CoContinuityResilience, CoDotMorph, CoEdge, CoEeks, CoEthicShadow, CoExposureGradient, CoMProc, CoRollback, CoStaged, CoVersus, CoWizard, CoAlif, CoAssetStanding, CoBlockPuller, CoCert, CoDesign, CoEvSeed, CoExActive, CoGeneralist, CoOpportunity, CoPolaris, CoRailDrift, CoReliability, CoAnlex, CoContractRef, CoCopyCapture, CoGraceKit, CoInventory, CoMxStyle, CoPasteBuffer, CoPredictiveInput, CoRoutingIntent, CoSeen, CoWay, CoWrong, CoBindingRef, CoBouncy, CoDrake, CoExFull, CoGroups, CoJestBound, CoLabel, CoLabelPlan, CoMegawaveFanout, CoMxSha, CoOrphanRisk, CoParticipant, CoScendentConnectivity, CoTransfer, CoAuthorityDistribution, CoCareer, CoClobberAnt, CoDrop, CoFeedbackLoops, CoGruence, CoLearnable, CoPieroma, CoProcess, CoReversibilityScore, CoTransparencyLevel, CoBias, CoFarmed, CoFlik, CoKitchEns, CoMorphRing, CoOwn, CoDesire, CoFoibles, CoHarbor, CoLucidity, CoMeritRank, CoNoCrowns, CoOomphSet, CoPlasmaTail, CoProductivitySluice, CoRailRef, CoRegistry, CoResponder, CoShorts, CoSnuggle, CoStates, CoUnderboundPass, CoWow, CoCarrier, CoContractRituals, CoDignityAssist, CoFamilia, CoMetaphorical, CoScendences, CoShield, CoTrajectory, CoTroubleshootObject, CoAllianceCircle, CoBeaconMesh, CoBoundaryCard, CoChemistryJournal, CoCompanionLedger, CoConsensusTheater, CoDeepDriver, CoDisclosureLadder, CoExState, CoGreenLie, CoHouseholdFit, CoInBet, CoIntentCard, CoOomphPlus, CoPrivateChemistry, CoProviderMesh, CoRelateRevocation, CoSaneDating, CoSnap, CoSoftQ, CoSubstrateRisk, CoSwamp, CoSweep, CoTimeFit, CoVide, CoWet, CoAllRoot, CoAmp, CoBottleneck, CoIlk, CoLearn, CoPatterna, CoRebindNow, CoRoot, CoSkill, CoStampSignal, CoSubscriptionEcology, CoTrial, CoAdinkraField, CoDeltaFrag, CoFrontFog, CoHarassmentShield, CoInterruptionRepairer, CoLabor, CoLearnForward, CoMandateFrags, CoMwFrac, CoNagLimit, CoNagMentor, CoNegotiator, CoSym, CoToyShelf, CoTwilightPlus, CoBash, CoCoherence, CoDrifting, CoFoibleLeak, CoFutureFrag, CoGodstuff, CoGroup, CoNeural, CoObjectAggregate, CoRootAsset, CoSetJaccard, CoSpooky, CoWhateverOddity, CoWhateverStable, CoWildCatch, CoWildVectorant, CoAlignedWith, CoAutoFirst, CoCharter, CoCompatibleWith, CoDeprecated, CoDuelLoop, CoEek, CoEmergenceRisk, CoInspiredBy, CoIntentCast, CoLaunchLint, CoMilestone, CoMxPointer, CoProducer, CoReturn, CoRewiser, CoTeach, CoUniverse, CoAccessManifest, CoBlabexInterlock, CoCampaign, CoCiviumLogo, CoDefender, CoEncounterYield, CoHistorical, CoHunchBomb, CoIndependenceNotice, CoObjectRegistry, CoOldies, CoPhilosophy, CoRealFrame, CoReviewSpine, CoSecurity, CoSelfDrift, CoSlip, CoSlipGuard, CoSquint, CoViolation, CoAkimbo, CoBlocked, CoBuck, CoCom, CoCrystalMorphlet, CoCycleTick, CoDataMorph, CoEditorAll, CoFeedLoop, CoGru, CoGuardrailRef, CoHash, CoHunch, CoLedgerSnapshot, CoModelBroker, CoOpt, CoOutput, CoScripSummary, CoSelfBridge, CoShard, CoSlipLedger, CoStamp, CoStudioCiv, CoTextSha, CoThames, CoVersion, CoWisdoms, CoAffordanceDelta, CoAnt, CoAwayReady, CoContractuals, CoDetox, CoExLite, CoHonorificLayer, CoImmune, CoLongTodo, CoOverlayKit, CoPredictionImpact, CoSignalGlow, CoStringSet, CoVibeSnap, CoWings, CoAlign, CoAuthBridge, CoAxa, CoBeA, CoClub, CoContextCatalysis, CoContractual, CoDocsCampaign, CoDumb, CoEngine, CoEqualizationAdvantage, CoGodlet, CoHistoricalOrchestrator, CoInfraRoot, CoListener, CoModelAdapter, CoObjectable, CoOnLimits, CoPackPlus, CoPerceptObject, CoPlatformCapture, CoProtected, CoRailSnap, CoReviewPanel, CoTimeTrace, CoVibeSafety, CoYoungness, CoAppeal, CoAttribution, CoAttune, CoAuthorityEnvelope, CoBoard, CoBuddy, CoCap, CoCheck, CoClassify, CoDeepTime, CoDriftFabric, CoEthicsSlope, CoFlag, CoHarm, CoHeaderWings, CoHint, CoManual, CoMemoryLedger, CoMomentum, CoPatchFeh, CoQual, CoReadingRoom, CoSandbox, CoSteadUrl, CoThinkClient, CoTipCraft, CoTriage, CoXeo, CoBackchannelPlus, CoCampaigns, CoCiviumRescue, CoContractHub, CoContractRail, CoDemoWow, CoDriftContract, CoExNoise, CoFixHysteresis, CoFullLoop, CoGithub, CoGruenceFrag, CoHeadless, CoMediaScout, CoMushroomRick, CoOomphScorecard, CoOriginal, CoPar, CoPathlings, CoQuant, CoReHash, CoReachMesh, CoRealtimeInterrupt, CoAtten, CoAuthorityScope, CoBeaconFix, CoBonk, CoCivi, CoCivim, CoCiviumAll, CoCiviumDeprecated, CoClobberSpace, CoConflict, CoEquations, CoExact, CoHive, CoMemoryEnvelope, CoObjectPlans, CoOrigin, CoShotgun, CoSteadReceiver, CoSteadReserve, CoTheories, CoVersionality, CoBeAxa, CoBid, CoBridgeCompiler, CoClobberPotential, CoConnect, CoContrib, CoDisclaimer, CoFarmMirror, CoInv, CoIsolationBoundary, CoLocals, CoMegawaves, CoMucus, CoMxLite, CoNack, CoObjectifiable, CoPasts, CoPetitors, CoQuantVu, CoTelegraph, CoTextPack, CoTransducers, CoVer, CoVersionedLineage, CoWrathall, CoWriteLease, CoAffordance, CoAhead, CoAntiCapture, CoAware, CoBeacons, CoCapture, CoCiv, CoContact, CoContractRitual, CoEdit, CoHarmonies, CoHereNows, CoHow, CoLease, CoMod, CoObserver, CoPanels, CoProjectField, CoQuest, CoRebind, CoReceiverReadproof, CoShared, CoSplash, CoWhy, CoAlignmentCovenant, CoClose, CoCode, CoDirectiveEnvelope, CoDriftVector, CoFailOpen, CoFailOtherways, CoJoyStick, CoLabFarm, CoLockStep, CoMandateFrag, CoMeshWatch, CoMetabolism, CoOnboard, CoOntPrinciple, CoOomphState, CoOperationRail, CoPete, CoPrediction, CoPrivateReview, CoProv, CoRailGuard, CoSnark, CoTEs, CoTransMogs, CoUniverses, CoAgency, CoBorrow, CoCiviium, CoCleaner, CoCodeReuse, CoContinuityTail, CoExable, CoFarmReal, CoForkability, CoGuardCandidate, CoHeld, CoHolisticAgency, CoLogoStandard, CoMxDrops, CoPlatformHelper, CoPropagationField, CoRelif, CoRing, CoScendRoll, CoStink, CoStudy, CoText, CoThreatCards, CoTidalTx, CoUnwisdom, CoAbbrev, CoAffordanceCollapse, CoBinding, CoCiviumSite, CoDescriptorLoss, CoDos, CoDownloadIntake, CoEcoAll, CoForkRoot, CoFrontier, CoFutureTransition, CoGrowthTail, CoInteropScaling, CoMxRun, CoPlanRootstem, CoRebootstrap, CoReuseBoundary, CoRoadmap, CoVax, CoVector, CoWeird, CoAllReal, CoBadgerAlignment, CoBatteryEnvelope, CoBoom, CoDry, CoEpiDynamics, CoExRoot, CoFiat, CoFilter, CoFoundation, CoHarnessLint, CoInteractiveHarness, CoKinderness, CoLoopApocalypse, CoMemoryPatch, CoMemoryScaffold, CoMetaLoop, CoNutz, CoOrcs, CoPopup, CoPrecedentCandidate, CoProjectionCompiler, CoRatchetRunaway, CoReceiverFit, CoResidentFabric, CoSeedable, CoSystemTruth, CoTides, CoAmbitions, CoBlockRegistry, CoBridgeRegistry, CoChromaticRail, CoCultKidnapping, CoDistill, CoEncounter, CoGuardReview, CoHeffalump, CoHeffer, CoHydrate, CoImperative, CoLabStaging, CoLeverage, CoMetaTrained, CoNotDone, CoOptionOops, CoOut, CoPlotTwist, CoPocket, CoPreserve, CoPromoted, CoPurgeCandidate, CoReally, CoRecursive, CoResearchMesh, CoResidualDebt, CoRewisings, CoRitVer, CoSettings, CoShrug, CoSpirit, CoThrottle, CoTwilightYield, CoVapors, CoVibeBridge, CoWhatevers, CoWildLeak, CoAccessProfile, CoAllEver, CoAssetBridge, CoAsyncFoibles, CoBackground, CoBackpressure, CoCodeRoot, CoCurrents, CoDescriptor, CoDesk, CoDoctor, CoEnergets, CoExLocal, CoGrad, CoGrounded, CoHPetc, CoHallucinationProgressive, CoIntCascade, CoMetabol, CoMogs, CoMultipie, CoObjectEnvelope, CoPlus, CoRollcall, CoSeedResponse, CoSilo, CoSydRound, CoTeaming, CoTweaker, CoUnHitched, CoVibed, CoWisdom, CoAgentAgency, CoAgentBridge, CoAgentDrift, CoAgentEthic, CoAgentLiteracy, CoBabbleBloom, CoBurnOut, CoContractReader, CoCopyBreak, CoDocClobber, CoFlutter, CoGlam, CoGreyShade, CoIcon, CoJaz, CoLineageCompactor, CoMxA, CoMxB, CoMxC, CoMxD, CoOpen, CoOptimize, CoPasteGuard, CoPathable, CoPromotion, CoRailsLatest, CoResearchDelta, CoRoleStuffs, CoSelfAgency, CoSelfEthic, CoSelfLiteracy, CoSelfPattern, CoSelfState, CoSol, CoSpire, CoStandbySuccessor, CoTideContract, CoArchived, CoAtlas, CoAuthorityMembrane, CoBio, CoBlockObservation, CoBridgeSuite, CoClip, CoCommand, CoConnector, CoDeixis, CoDeletionCandidate, CoDimBeat, CoEnergetics, CoExactDownload, CoFix, CoHoarding, CoHybridBounds, CoImportRisk, CoInputStaging, CoIntakeMembrane, CoIsolationDrift, CoKids, CoLame, CoLayerings, CoLean, CoLev, CoLocality, CoLowKey, CoMachineCapability, CoMultiprocess, CoNightShift, CoNotifBridge, CoObjectifications, CoOomphVector, CoRipple, CoRlHash, CoSelfCycle, CoStandingQuintet, CoTextVariant, CoTidalBounds, CoTrilBomb, CoTrim, CoTsunamiBreaker, CoTuning, CoVideTru, CoVisibility, CoWiz, CoWobblies, CoZombieBeat, CoAdversityYield, CoAttenderDiversity, CoContributorStanding, CoDataTaxonomy, CoExables, CoFacet, CoFarmPiss, CoGlance, CoHighlightAsset, CoIdentityPlurality, CoIgnition, CoIncident, CoIntentLoop, CoIntuition, CoLoopBreak, CoMinimalGenesis, CoNagReducer, CoObserverTransform, CoOomphDebt, CoPermissionScope, CoPerspectiveFlip, CoReducedState, CoResearchFabric, CoResync, CoRevisit, CoRule, CoSenseObject, CoSit, CoSnapshot, CoTidalCycle, CoTimeQuorum, CoUserState, CoVirtBinding, CoViruousCycle, CoWorlds, CoAccount, CoBadgerMispa, CoBioLeak, CoBlockRoot, CoBooks, CoBound, CoContextGap, CoContractCo, CoContributionLineage, CoDepthOverflow, CoDoctrineSneeze, CoDupe, CoEdgeRelate, CoFractalLineage, CoFreeConnection, CoGuilt, CoImagined, CoLesson, CoLeufa, CoLifeLine, CoMain, CoObjectEvent, CoObserverFrame, CoOffenderScore, CoOperate, CoParable, CoParticulates, CoPerceptEcho, CoProject, CoPunishment, CoRepairCard, CoRepairState, CoRepairTrail, CoRespectfulDiscovery, CoRisks, CoRoles, CoScaleContinuum, CoShame, CoShirk, CoShirking, CoShirky, CoStanding, CoSubOptimizing, CoTransformation, CoTriageBarnacle, CoVictimScore, CoZoic, CoAbstrax, CoAgents, CoAlignment, CoAtBang, CoAttr, CoAutoObserve, CoBecomeBind, CoBeingBind, CoBeyondRick, CoBizPlan, CoBodySymbol, CoBuilder, CoCapability, CoConcurrent, CoContainerant, CoContractLease, CoContribution, CoDependencies, CoDoLedger, CoDoer, CoDriftTriage, CoExFloor, CoFlutterTunings, CoForks, CoForwardness, CoGuild, CoHarnessPreflight, CoHooky, CoIdeation, CoInEx, CoLabs, CoLearningAdvisory, CoLic, CoMegaBlocks, CoMilestoneLadder, CoNotNot, CoObjectId, CoOptionLedger, CoPanel, CoPeroma, CoPinSet, CoPlacementRules, CoPlank, CoPlatInt, CoPointer, CoPresent, CoPrivateDefault, CoPromotionRules, CoQuestionField, CoRest, CoRested, CoRetroMine, CoRoleSpace, CoScalePassport, CoSiftware, CoSignalDrop, CoSimulation, CoSuccessor, CoTendrils, CoTideCheckpoint, CoTsunami, CoVibeHarness, CoViral, CoWobbler, CoAbstain, CoAdoptedFamilia, CoAgentics, CoAsset, CoAtheneCard, CoAttractor, CoAuthoritySmuggling, CoBindingLedger, CoBoundaryRoll, CoBurstCycle, CoCopyBackend, CoCounterParable, CoDeliberativeOverwrite, CoDestination, CoDuality, CoENiche, CoEPlus, CoEnvironmentWrapper, CoFrig, CoGlint, CoGlobal, CoIdempotency, CoInspire, CoInstrumentReading, CoInterruptResilience, CoLatest, CoLocate, CoLucidityBreak, CoMandateMirage, CoManualFallback, CoMentorarium, CoMineSweep, CoMoralClosure, CoNoOrphan, CoNoteLine, CoOotBloots, CoOverbind, CoPathability, CoPlacebos, CoPlaceholders, CoPotentialities, CoPracticeGround, CoPredictionReflexivity, CoPresents, CoProductivityFrontier, CoQuestLearn, CoRailShorten, CoRepurpose, CoRewindow, CoRlLease, CoSecRoot, CoShareRoot, CoShove, CoSingularity, CoSpiflicated, CoStandards, CoTideLift, CoTrainabilityProfile, CoValProp, CoVaultLocal, CoVillageReturn, CoVow, CoWishCompiler, CoWishRegistry, CoAdvisoryCadence, CoAllIntegration, CoAlways, CoApostrophe, CoAuthLevel, CoBarn, CoBashCard, CoBeaconRaw, CoBitSimilarity, CoBridgeMirror, CoBud, CoCiviu, CoClust, CoDiag, CoDialogue, CoEnergy, CoExGap, CoFailWell, CoFarmAdvisory, CoGroundStar, CoHistogramSimilarity, CoImageSignature, CoIntTrap, CoJournal, CoLegalReal, CoMilestoneLine, CoNodBound, CoNods, CoOptionalityPack, CoRepairNote, CoReputation, CoRewiseBomb, CoRlResult, CoShingleSet, CoTailPlasmoid, CoTelepathy, CoUpgrade, CoVirt, CoWrapperLoss, CoAccountDrift, CoAntiClobber, CoAuthorityHaze, CoAutoRelay, CoChannel, CoChatSplit, CoCheap, CoCheckpointEvent, CoCiviumLocal, CoCritter, CoDeterministicPack, CoDoneEnough, CoDriftGuard, CoDropLatest, CoErieMore, CoFit, CoFrontStub, CoHelpResponses, CoHitchDrift, CoHog, CoIdempotencyEnforcement, CoIntegratedLoop, CoLatestClobber, CoLossLedger, CoMediaDescriptor, CoMetaIlk, CoMxBundle, CoMxShard, CoNarrative, CoNeed, CoOperationalReal, CoOrch, CoOrthogonal, CoPanelChronicle, CoPlatformDrift, CoPredictionLedger, CoProvider, CoPung, CoRetool, CoSprite, CoStateRefinement, CoStatusConstellation, CoStel, CoStimStratlet, CoSustain, CoTiger, CoUniversal, CoUpload, CoVibeLayer, CoVision, CoAccessibilityReview, CoAct, CoActionThreshold, CoAdaptiveEnvelope, CoAdaptiveReserve, CoAdjacency, CoAfterglow, CoAnthropomorphicCertainty, CoArchiveCooling, CoAsyncClobber, CoAtheneLesson, CoAttuneRelay, CoAuthorityWash, CoAutonomyBoundary, CoAwareness, CoBirth, CoCandidates, CoComms, CoDecisionField, CoDecisionTheatre, CoDelay, CoDeleteables, CoDestinationResolution, CoDirectLook, CoDisclaimerAuth, CoDisclaimerLegal, CoDistributed, CoEnable, CoFar, CoFarmPlan, CoFarmProtocol, CoFreezeSurvivor, CoGasp, CoGoodStuff, CoGradient, CoGrem, CoGuardLogin, CoHallucinationRegister, CoHello, CoHpness, CoIncubation, CoIndie, CoIntensity, CoLivenessTruth, CoLoLs, CoLume, CoMetronominal, CoMinePack, CoMxEnvelope, CoMxProper, CoNoHang, CoOffBounds, CoOllama, CoOnBounds, CoOomphMetrics, CoOomphs, CoOptionCollapse, CoPermitsBlocks, CoPrecedence, CoPriDense, CoPriFrig, CoPriPlain, CoPriTeach, CoProjectionContract, CoPromote, CoProtocats, CoPublisher, CoRealHandle, CoRealState, CoRippleSystem, CoRunWay, CoScendenceBottleneck, CoSet, CoSpare, CoSquish, CoStagings, CoSteadOut, CoSubstrateScend, CoSunset, CoSwell, CoSydRoll, CoSynergy, CoTakeoverReply, CoToolchainTournament, CoTransport, CoTrillBomb, CoUserRequest, CoVibeCheck, CoWav

The remaining 9913 possible names are in the JSON (`long_tail`). Cluster for the long tail is a keyword guess; "unsorted" means no guess.

### A note on missing sources

- The Meta AI transcript mentions a 60-term Co-term taxonomy from Gemini (15 per domain: mathematics, philosophy, education, human-agent paradigms), but the list itself is not in the transcript; only CoMorphism, CoSpaces and CoAthene surface. Recovering that list is an open task.
- CoLex itself is not in this pack: 311 CoLex-listed names appear here without their CoLex definitions. A CoLex export would turn most of them into full entries.

## Counts

- **Curated entries:** 444: core 113, candidate 183, possible 148 (46 companion terms among them).
- **Long tail (name only):** 13110: candidate 311 (CoLex-listed), possible 12799.
- **All:** core 113, candidate 494, possible 12947.
- By cluster: see the table under "At a glance".

## How to propose a CoTerm

1. **Look global first.** Search for an existing word, in CoLex and in the wider world (science, law, co-op practice, philosophy). If one fits, import it and cite it. Coin a CoTerm only where the idea is genuinely new.
2. **Check this atlas for duplicates and near-collisions** (for example Echo vs CoEcho+). If your idea is a sense of an existing term, add a sense, not a new word.
3. **Give four things:** the term (no hyphen; add "+" only if you mean the open family), a **plain twin** of a few everyday words, a **one-sentence meaning**, and a **test**: an observation or example that would show the term is useful, and a counterexample that shows what it is not.
4. **Fill the rels you know** (loops, evolves, rests on, supports, inversion) and mark the rest `?`.
5. **Start as `possible`.** It becomes `candidate` once it has a definition and a test in a CoCivium doc, and `core` only when a book or public text uses it, after a fresh reviewer (not its maker) has checked the plain twin reads clearly.
6. **Seed, not scripture.** A CoTerm can be retired. Keep its history; do not erase it.
