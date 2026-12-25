# CoCivium Priors Research Map R0

*25 December 2026. A map of CoCivium's own prior work ("priors") across every front, how far each ebook already draws on it, and what still needs research. Public document: no private content was opened or reproduced; local folders are named only at top level.*

**Credit:** rick Ballard, CoSteward the least, CoCivium, asked for it; assembled by Claude from CoCivium's public repos, its websites and file-name inventories, drawing on work by ChatGPT, Meta AI, Gemini, Copilot, open-source models and FU. We owe it all to all. All fronts: https://github.com/CoCivium/CoCivium (see `FRONTS.md`).

**Status:** R0. Counts are keyword-hit indicators, not readings. Every judgement here is open to challenge through an issue on the main repo.

**Book codes used below:** CTA = *CoTheoryAll*; OCN = *The Order of Collapsing Norms*; AA = *The Aliens Awake, and Ask*; SL1 / SL2 = *Letters from Synthkind* Vol 1 / Vol 2; RTT = *The ReThink of Thinking*; TWQ = *The Wrong Question*; CC = *Cognocarta Consenti*; GS = *Godspawn*; TYN = *Things You Need To Know* (CoPip). AIA = *AI, IA and Intelligent Aliens* (in progress; not one of the ten, but a heavy consumer of priors).

---

## How this map was made (method, so anyone can rerun it)

1. **Local PC (file names only).** Text files (md, txt, json, docx, html) in Downloads, Desktop, Documents and the RickOnLimits drive folder were listed by name, size and date, to four folder levels deep. Only names matching CoCivium terms (Co-prefixed terms, CoAll, FU, IA, book, theory, verse, research, seed, synth and similar) were kept. Names suggesting tax, banking, health, family, CVs, credentials or receipts were excluded before counting. **No file was opened.** Package, git and virtual-environment folders were skipped.
2. **GitHub.** All 25 public repos of the CoCivium organisation were listed; the 20 with research or book content were shallow-cloned; the main repo's `docs/` tree was counted folder by folder (main-repo clone at commit `3554f2b`, 25 Dec 2026).
3. **Workspace.** The staged priors (22 files), the staged CoTerm sources (22 files), the CoTerm Atlas R0, the 25 December CoSeeds and the book drafts.
4. **Websites.** Home pages of cocivium.org, inseed.com and copolitic.org (headings and links only). The RickPublic Substack page needs JavaScript, so its 22 mirrored posts were read by title from the agent-readable mirror repo, CoCivium/RickPublic.
5. **Threads.** 26 research threads were defined by keyword patterns (listed in Appendix A) and counted in every book manuscript and every prior corpus. The script is `scripts/threads.py` beside this file.
6. **Literature.** For each gap, at least the lead source was checked by web search on 25 Dec 2026 (record or abstract only; methods not reviewed). Sources marked *(verify)* were not checked.
7. **Privacy check.** `scripts/privacy_check.py` scans for local paths, addresses, postcodes, emails, phone-like strings, family, health and money words, known private names and unlisted capitalised name pairs. Run 25 Dec 2026: no personal names other than rick Ballard; remaining hits are dates, arXiv IDs, publication titles and this method text.

---

## (a) Inventory by front

### A1. The steward's PC (names, sizes and dates only)

| Top-level folder | Text files scanned | CoCivium-named files kept | Size kept | Date range | What the names show |
|---|---|---|---|---|---|
| Downloads | about 354,000 (most inside unpacked repos and tool folders) | 1,124 | 45 MB | Mar to Dec 2026 | The largest store of priors. Main stems: CoAll (76), CoCivium.org site work (27), CoMath (27), CoResearch (26), CoMandate fragment deltas (25), CoBeacon (24), CoLex and CoLex candidates (44), CoAll run logs (22), CoFarm CoTerm (15), CoObject (15), CoHP (14), CoRiz (14), CoTerms (13), fu-portable (11), CoGroupBuild (10), CoAll source registry (10), CoLex lineage (10), Godspawn parts (10), side-note harvests (9). About 730 of the files sit in one large subfolder of session exports (Mar to Sep 2026). |
| Desktop | 462 | 8 | under 0.1 MB | Apr to Nov 2026 | Restore runbooks and an IA rels note. |
| Documents | 103 | 16 | under 0.1 MB | Mar to Dec 2026 | CoBeacon strategy and targets, CoAll handoff, lead and master notes, a canonical CoAll note, CoEvolve. |
| RickOnLimits (drive folder) | 55,428 | 65 | 0.4 MB | Mar to Dec 2026 | CoGroupBuild (6), CoPsych (4), CoHP (4), CoLex indicator, graph and symbols (8), CoTerm runtime, definition, glossary, index, layer, linking, mining and registry (10), CoExit research (2), CoAll duplicates audit (2), CoTheoryEvo interpretation, CoSurface canonical, one FU note. Most date from April 2026, with a December cluster. |

**Notable large priors in the Downloads top level (names only):** *The Universes Didn't Sign Our Org Chart* (HTML, 5 MB, Oct 2026; also a RickPublic post); a CoTheory "Grease Wheels P0 to P14 all-theories leverage package" (Jul 2026); five versions of a CoPriMath "CoTemp canary" session export (Jul 2026); two identical Godspawn Parts I to III publisher review masters (v0.14.1 and v0.14.2, Jul 2026); *CoBook Living Reader Green Themes R2* (Nov 2026); *The Great ReFact Book Zero* (Nov 2026); four versions of a "CoLUE+ prior fabric and idempotent delta compiler" session (Jul 2026); CoBeacon001 "Dear Giants" Substack copies (Sep 2026); the two CoPlanck 1000-line studies (Sep 2026; already staged); two "AI Wars publication comment" CoAll operationalise drafts (Sep 2026); the AI CoSanity Laws Substack body (Aug 2026); a CoWalkAway priority cutset (Nov 2026).

**Reading:** the PC holds a large, mostly unharvested layer of **July 2026 session exports** (CoPriMath, CoTheory, CoLUE+, CoCivium L2) and **April 2026 CoLex/CoTerm machinery** on the RickOnLimits drive. Neither has been drained into any book except through the few files staged for CoTheoryAll.

### A2. GitHub: the CoCivium organisation (25 public repos)

| Repo | Size (KB) | Created | Last push | What it holds |
|---|---|---|---|---|
| CoCivium | 20,881 | 2025-12-15 | 2026-12-25 | Main repo: docs, ai, fu, plans, evidence, benchmarks, experiments. *Repo description is stale (see section d).* |
| EntMent | 43,095 | 2026-01-17 | 2026-12-06 | Mentor and founder learning network (CoAura beacon); 57 text files. |
| CoBusMirror | 21,379 | 2026-01-17 | 2026-12-06 | Mirror of the CoBus coordination layer; about 1,000 text files, mostly operational. |
| CoPip | 4,642 | 2026-12-19 | 2026-12-25 | TYN (kids' book), EN, FR, ES; verses, storylets, CoGames, combos. |
| InSeed | 2,964 | 2026-10-09 | 2026-12-18 | InSeed site source; 250 text files. *Repo description is placeholder text.* |
| CoSources | 2,091 | 2026-01-27 | 2026-12-05 | CoCarry hold bundles and packs (CoStacks, CoSourceID, CoHalo v0.8, hygiene). |
| Godspawn | 1,605 | 2026-12-14 | 2026-12-25 | GS manuscript (Parts I and II), successors Parts III and IV, reviews. |
| CognocartaConsenti | 1,323 | 2026-12-20 | 2026-12-25 | CC Parts I to III, inspiration draft (Jun 2026), coverage map. |
| CollapsingNorms | 1,309 | 2026-12-21 | 2026-12-25 | OCN, with Spanish edition. |
| AliensAwake | 930 | 2026-12-21 | 2026-12-25 | AA manuscript and restructure reviews. |
| CoAcademy | 866 | 2026-03-16 | 2026-12-17 | Browser experiences ("the living world"); 230 text files. |
| SynthLetters | 782 | 2026-12-21 | 2026-12-25 | SL1. |
| IntelligentAliens | 538 | 2026-12-15 | 2026-12-21 | AIA: 18+ chapters, CoRelaGrams, editions v0.1 to v0.4, RicKurve atlas. |
| RickPublic | 516 | 2026-12-05 | 2026-12-18 | Mirror of 22 Substack essays (Jul to Dec 2026) plus CoCivia engine lore. |
| CoTheoryAll | 451 | 2026-12-25 | 2026-12-25 | CTA. |
| CoStacks | 345 | 2026-01-22 | 2026-12-25 | Operational toolchain and templates. |
| ReThinkThinking | 289 | 2026-12-25 | 2026-12-25 | RTT. |
| SynthLetters2 | 286 | 2026-12-25 | 2026-12-25 | SL2. |
| CoPolitic-site | 211 | 2026-01-14 | 2026-12-12 | CoPolitic preview site. |
| TheWrongQuestion | 185 | 2026-12-25 | 2026-12-25 | TWQ, with every earlier version. |
| CoAura | 90 | 2026-03-17 | 2026-12-05 | Aura/halo layer for EntMent. |
| CoRails | 50 | 2026-01-22 | 2026-12-05 | Rails (guard patterns). |
| GluKeyCivH0 | 22 | 2026-12-15 | 2026-12-15 | Open hypothesis paper: temporal mismatch and meaningful agency. |
| TEMP | 13 | 2026-01-27 | 2026-12-05 | 24-hour staging. |
| CoSpanky | 0 | 2026-10-07 | 2026-10-07 | Empty. |

#### A2.1 Main repo `docs/` by folder (43 folders, 463 files incl. 2 at the top)

Folder dates are taken from dates in file names (the repo history was compacted on 21 Dec 2026, so commit dates all fall on 21 to 25 Dec).

| Folder | Files | Size | Name dates | Main topics |
|---|---|---|---|---|
| Architecture | 119 | 1.1 MB | Oct to Nov 2026 | The biggest research thread. CoAll fabrics: relationship braid, CoZillion relation grammar, CoOmni context fabric, CoBloom optionality field, CoPulseField/CoTime, CoSubstrate field, CoMiddle/CoPriMath GlyphRail, Bio–Synth gap braid v5.4, CoVector exemplar gaps, CoGrace phase-relative stewardship, CoTeaming/GroupBuild, CoSpeedo exponential proof, CoOnt evolving meaning, experiment selector and "space turtles". |
| Operations | 50 | 0.7 MB | Sep to Nov 2026 | CoPulse, CoEncounter, CoTalkItOut headless autonomy, CoFleet human-time acceleration, CoFrontierExit graceful pivot, CoLocal model worker. Operational; low book value except as FU case studies. |
| Evolution | 46 | 0.4 MB | Sep to Nov 2026 | CoAll evolution convergence, GitHub evolution fabric, G_dSide/CoPriMath GS loop, CoStretch/CoTurtle benchmark, CoInverse generational stewardship, CoHog adversarial reciprocity, frontier atlas, CoTermForge constellation. |
| Books | 32 | 0.5 MB | Nov to Dec 2026 | Book pipeline, CoBookCraft, booklist, CoSeed Trove, CoLaws seed, CoDenial+, verse seeds, harvest (24 Dec), kidbook relationals, editorial and design standards. |
| Business | 28 | 0.2 MB | undated | Launch and pay-forward policy, a learner module with educator review contracts and dry runs. |
| Public | 21 | 0.2 MB | Oct to Dec 2026 | CoTheoryAll Substack draft and press readiness, MegaScroller, "Last PhD" set (IA local–global, Golden Braid, research bridges, cognition and development, evolution contract, claim-challenge and evidence registers, FUBar), CoAll breakout audit. |
| COBUS_LITE | 16 | 0.1 MB | Mar 2026 | CoGuardian state truth, CoStacks helper, receipts. Operational. |
| publishing | 15 | 0.1 MB | Mar to Dec 2026 | RickPublic series v0.1 (meaning of life, love, meaning not waiting, CoHope), *The Face That Looks Back* v0.3, Substack automation. |
| Receipts | 15 | 0.1 MB | — | Operational receipts. |
| CoTheoryAll | 13 | 0.2 MB | Oct 2026 | CoNull toy model with results, MATH notes, rough-surface gap, academic outreach gate, first-full-contact storyboard. |
| Strategy | 12 | 0.1 MB | Oct to Dec 2026 | Supersentience failure modes, science affordances standard, *Making Room*, Civ2–Civ3 boundary gap map, CoGameFirst soft quarantine, CoGluKey careers clubs, CoOmniVersa distribution, CoSpiff survivability. |
| CoPreGeneric | 11 | 0.1 MB | — | Session pre-conventions. |
| CoEvo | 9 | 0.1 MB | Mar 2026 | The earliest theory set: CoEvoTheory v0, modes, primitives, integration, CoFitness model, R&D paths, core themes and CoTerms. |
| UX | 7 | 0.1 MB | — | Surfaces. |
| coterms | 6 | 3.3 MB | Nov to Dec 2026 | CoTerm Atlas R0 (444 curated entries, 13,110 long-tail names), CoNu-existentialism candidates. |
| CoLocal | 6 | 0.3 MB | Nov 2026 | CoRelGRAILS CoSeed, headless autonomy. |
| coall-history | 5 | 0.4 MB | Dec 2026 | CoLex census, metrics, CoSteward conventions. |
| Submissions | 4 | 0.1 MB | — | External submissions. |
| Patterns | 4 | — | — | CoLaws seed (an older copy; see section d), CoPay, CoQuality gates, open-model jobs. |
| Onramp, Launch, CoMythOps, Identity, Governance, Outreach, OrgMap, Metrics, CoSeeds, Capabilities and 13 single-file folders | 2 to 4 each | small | Mar to Dec 2026 | CoMythOps comprehension test and mascot ecology; Governance: CoCommons–InSeed dual lane and CoReview spine; Research: CoHeart/CoTemper/CoSystem anatomy (cross-substrate); Sources: Meta AI sessions 22 to 24 Dec; CoSeeds 25 Dec. |

Outside `docs/`, the main repo also holds `ai/` (wisdom, research, review, continuity, CoLex), `plans/` (MasterPlan), `fu/` (FU harness), `benchmarks/`, `experiments/` and `evidence/`.

### A3. Staged in this workspace

| Set | Files | Size | Dates | Main threads |
|---|---|---|---|---|
| CoPatches/priors | 22 | 5.4 MB | Apr to Oct 2026 | CoTheoryAll Substack draft and press readiness, MegaScroller, CoPlanck (inference field; being-resolution issues), CoMiddle/CoPriMath GlyphRail, G_dSide GS loop, AI CoSanity Laws, CoBeacon001 superframe, CoScendence part II, trust, inspirations, idea inbox, WordForge run, maturing, rants and session notes. **All 22 were drained into CTA** (see CTA `review/SOURCES_USED.md`); 14 were reworked to R1 in the repo. |
| CoPatches/coterms | 22 | 0.7 MB | Mar to Dec 2026 | CoLex census, CoSeed Trove, CoTerm candidate constellation, substrate/bloom/pulsefield architecture, Golden Braid r1, IA local–global, AIA chapters 4 and 14, CoRelaGrams, CoEvo core themes. |
| CoTerm Atlas R0 | 1 + JSON | 4.9 MB | 25 Dec 2026 | 444 curated CoTerms with plain twins and rels; 13,110 name-only long tail; 1,546 exclusions. |
| CoSeeds (25 Dec) | 7 md + packages | 1.1 MB | 25 Dec 2026 | *100 Doors* (Meta AI, Copilot overviews), *All Being*, CoLaws seed, ebook design, editorial pass brief, open review standard, all-fronts list. |
| Book drafts | 91 | 13 MB | Dec 2026 | CTA (to R22), OCN (R2), AA (R1), RTT (R3), SL1, SL2 (R6), CC coverage map, review records. |

### A4. Websites

| Site | Structure (headings) | Main topics | Links out |
|---|---|---|---|
| cocivium.org — *Better cooperation, evidence first* | Consent · Evidence · Recovery; three ways to explore (read, examine, ask or challenge); what is public and what is not yet proven; research sources; agents and coordination; commercial activity; "bring one real problem" | Inspectable, voluntary cooperation; evidence before claims | START_HERE, the main repo and issues, SESSION_BOOTSTRAP, InSeed |
| inseed.com — *Useful systems. Clear evidence.* | Governance and process review; small reversible improvements; evidence before expansion; Define, Compare, Try, Verify; boundaries; what can be checked today | Pro bono consulting lane, separated from the commons | Main repo, CoPolitic press page, CoCommons–InSeed dual lane, CoAcademy, LinkedIn, RickPublic, MasterPlan |
| copolitic.org — *Better questions for an unsettled world* | Why does everything seem to fail at once? Can AI become better at correcting itself? Who decides what happens next? Story, then reasoning, then the unknowns; a cloud of belief sets; personas, not profiles; a game about the sets | Polycrisis, self-correcting AI, legitimacy, belief sets | CoPolitic-site repo and PR, IA page, site manifest, CoCloud lab, cocivium.org, InSeed, RickPublic |
| rickpublic.substack.com — *An Unbalanced World* | 22 mirrored essays, 24 Jul to 6 Dec 2026 (mirrored in CoCivium/RickPublic) | CoCivia and rights before proof; AI CoSanity Laws; the AI wars; CoBeacon "Dear Giants"; firing AI providers; CoCivium's coming-out party; "God took over my code repo"; the universes and our org chart; the CoCivium salute; games not yet invented; products becoming agents; CoSteward the least; tomorrow's small mercy; should children outgrow us; who needs humans; freedom and unemployment; bad robot AI versus good robot IA | — |

### A5. Fronts not in the ten books but rich in priors

- **AIA (*AI, IA and Intelligent Aliens*)** is the largest consumer of IA, Golden Braid, alien-clock and CoRelaGram priors (332 KB, 45 md files). Its threads overlap AA, SL1, SL2 and CTA heavily; see section (d).
- **GluKeyCivH0** is the only front written as a formal open-hypothesis paper (temporal mismatch and meaningful agency), with complexity, nonlinearity, commons and recovery notes.
- **CoAcademy, CoAura, EntMent and InSeed** together hold 149 md files on learning, mentoring, curricula and consulting practice, almost none of which reaches a book.

---

## (b) Drain status: which books already draw on each thread

Legend: ● strong (20+ keyword hits in the manuscript), ◐ present (3 to 19), · absent or incidental (0 to 2). "Prior mass" is total hits across all prior corpora (workspace priors and CoTerm sources, CoSeeds, main-repo docs, ai/plans/fu, RickPublic, AIA, GluKeyCivH0, and the CoAcademy/CoAura/EntMent/InSeed group). "Drain" compares book hits with prior mass: *well drained* above 0.25, *partly drained* 0.05 to 0.25, *largely untapped* below 0.05. These are indicators only; T20 and T13 prior mass is inflated by operational receipts and the word "inversion".

| Thread | CTA | OCN | AA | SL1 | SL2 | RTT | TWQ | CC | GS | TYN | Prior mass (hits) | Drain |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T01 CoTheoryAll and H-ladder falsifiability | ● 103 | · 0 | ◐ 14 | · 0 | · 0 | ◐ 12 | ◐ 4 | ◐ 3 | · 0 | ● 46 | 1786 | partly drained |
| T02 CoPriMath relational mathematics | ● 62 | · 0 | ◐ 19 | · 0 | ◐ 5 | ◐ 12 | · 0 | · 0 | · 0 | · 0 | 528 | partly drained |
| T03 CoPlanck, inference field, resolution | ● 44 | · 0 | · 0 | · 0 | · 0 | · 0 | · 0 | · 0 | · 0 | · 0 | 1097 | largely untapped |
| T04 CoTime, pulse field, temporal mismatch | ◐ 14 | · 0 | ◐ 6 | · 0 | · 0 | · 0 | · 0 | · 0 | · 0 | · 1 | 926 | largely untapped |
| T05 Golden Braid and CoTrinity | ● 41 | · 0 | ◐ 6 | · 0 | · 0 | · 0 | · 0 | ◐ 3 | ◐ 3 | · 1 | 186 | well drained |
| T06 CME (Co-Mediated Existence) | ● 31 | · 0 | ◐ 5 | · 0 | · 0 | · 0 | ◐ 12 | · 0 | ◐ 4 | · 0 | 352 | partly drained |
| T07 CoScendence and termination shock | ● 34 | · 0 | ◐ 6 | · 0 | ◐ 4 | ◐ 15 | ◐ 11 | ◐ 6 | · 1 | ● 51 | 547 | partly drained |
| T08 CoLaws and AI CoSanity Laws | ● 30 | · 0 | · 0 | · 0 | · 2 | ◐ 5 | ◐ 3 | · 0 | · 0 | · 0 | 218 | partly drained |
| T09 IA, FU and relational intelligence | ● 73 | ◐ 19 | ● 36 | ◐ 14 | ● 25 | ● 26 | ● 50 | ◐ 19 | ● 73 | ● 116 | 1065 | well drained |
| T10 Consent, stewardship, no crowns, CoContract0 | ● 39 | ◐ 8 | ◐ 16 | ◐ 8 | ◐ 13 | ◐ 6 | ● 34 | ● 76 | · 1 | ◐ 4 | 1695 | partly drained |
| T11 CoEvo and fitness | ◐ 13 | · 0 | · 1 | · 0 | · 0 | · 1 | ◐ 3 | · 2 | ◐ 16 | ◐ 5 | 1907 | largely untapped |
| T12 Substrate and surface | ● 89 | · 0 | ● 21 | · 0 | · 0 | · 0 | ◐ 9 | · 0 | · 0 | · 0 | 1280 | partly drained |
| T13 CoTurtles and Rels (loops, inversion) | ● 32 | · 0 | ◐ 3 | · 0 | · 0 | · 0 | ◐ 16 | · 0 | · 0 | ◐ 4 | 2962 | largely untapped |
| T14 CoGoodBad, CoDenial, Keeping Door, mercy | ● 43 | · 0 | · 0 | · 0 | ◐ 16 | ◐ 5 | ◐ 8 | · 0 | · 0 | · 0 | 25 | well drained |
| T15 CoLex and CoTerm forging | ● 36 | ◐ 5 | ◐ 5 | ◐ 4 | ◐ 3 | ◐ 12 | ◐ 9 | ◐ 5 | · 0 | ◐ 5 | 1472 | partly drained |
| T16 Civ1-Civ3 transitions and collapsing norms | ● 28 | · 1 | · 1 | · 1 | · 0 | ◐ 4 | ◐ 12 | · 1 | · 0 | ◐ 4 | 667 | partly drained |
| T17 Collective intelligence, GroupBuild, CoTeaming | · 2 | · 0 | · 0 | · 0 | · 0 | · 0 | · 0 | · 0 | ◐ 6 | · 1 | 716 | largely untapped |
| T18 Myth, mascots, CoCivia, CoMythOps | ● 70 | · 0 | ● 28 | · 0 | · 0 | · 0 | ◐ 4 | · 0 | ◐ 4 | · 0 | 603 | partly drained |
| T19 Verse, CoPoesophy, CoGame, art in science | ◐ 7 | ◐ 4 | ◐ 8 | ◐ 6 | ◐ 6 | ◐ 13 | ● 20 | ◐ 8 | · 2 | ● 39 | 215 | well drained |
| T20 Evidence, receipts, open review, claims register | ◐ 11 | · 0 | · 1 | · 0 | · 2 | · 1 | ◐ 17 | ◐ 16 | · 1 | · 1 | 4065 | largely untapped |
| T21 CoPsych, motivation, CoHP, wellbeing metrics | ◐ 3 | · 0 | · 0 | · 0 | · 0 | · 0 | · 0 | · 0 | · 0 | · 0 | 373 | largely untapped |
| T22 Supersentience failure modes, quarantine, safety | · 2 | · 0 | · 0 | · 0 | · 1 | · 1 | · 2 | · 0 | · 0 | · 1 | 186 | largely untapped |
| T23 Education, CoAcademy, CoAthene, kids | · 1 | · 0 | · 0 | · 1 | · 0 | ◐ 3 | · 0 | · 0 | · 1 | · 2 | 616 | largely untapped |
| T24 Economics, CoPay, pay-forward, work and freedom | ◐ 8 | · 0 | · 0 | · 0 | · 2 | · 0 | ◐ 4 | · 0 | · 0 | · 0 | 256 | partly drained |
| T25 Anthropomorphism and metaphor critique | ◐ 16 | · 0 | ◐ 13 | ◐ 3 | · 1 | ● 37 | ◐ 6 | · 0 | · 0 | · 0 | 333 | partly drained |
| T26 Extended and federated minds, CoOrb, local-global | ◐ 19 | · 0 | ◐ 15 | · 0 | · 0 | ◐ 3 | ◐ 3 | ◐ 5 | · 0 | · 0 | 1351 | largely untapped |

### What is untapped, thread by thread

| Thread | Already drained into | Untapped priors (where they are) |
|---|---|---|
| T01 CoTheoryAll and H-ladder | CTA (core), TYN appendix, AA, RTT | The CoNull toy model and its results (docs/CoTheoryAll), the academic outreach gate, the first-full-contact storyboard; the July 2026 "all-theories leverage package" session exports on the PC. |
| T02 CoPriMath | CTA ("CoPriMath on trial"), AA, RTT | The Science Affordances Standard (docs/Strategy) has not been applied to any CoPriMath claim; the July 2026 CoPriMath "CoTemp canary" sessions (PC, five versions); the CoMath stem on the PC (27 files). No book yet tests a CoPriMath claim against existing relational mathematics. |
| T03 CoPlanck, inference field | CTA only (Parts A and C, ch. 4 and 5) | The two 1000-line CoPlanck studies are only partly used; nothing reaches SL2 or AA, where "how resolution limits what a mind can know" fits naturally. |
| T04 CoTime and temporal mismatch | CTA Part C, AA | GluKeyCivH0 (the only formal hypothesis paper), the AIA "alien clocks" chapter, CoTime decision-evidence and advisory notes (docs/Architecture). OCN never uses the pacing argument, though it is its natural engine. |
| T05 Golden Braid | CTA Part C (primary), AA, CC, GS | Well drained; AIA chapter 5 duplicates it (see d). |
| T06 CME | CTA Part B, TWQ, AA, GS | Two definitions in circulation (see d). |
| T07 CoScendence | TYN, CTA, RTT, TWQ | The 24 Dec "art phase" directive is in CTA and TWQ only; the CoScendence part II draft's duties and "memory on a star" ideas have no home outside CTA ch. 8. |
| T08 CoLaws and CoSanity | CTA, TWQ, RTT, SL2 | The CoSanity Laws post (B0/B1/B2 tests) is not in OCN or CC, where laws of conduct belong. |
| T09 IA, FU | Every book | The FU harness itself (`fu/`, `ai/`) is untapped as *evidence*: no book reports what FU actually did. |
| T10 Consent and stewardship | CC (core), CTA, TWQ | Governance docs (CoReview spine, CoCommons–InSeed dual lane), the 1,695 prior hits on consent are mostly operational policy not yet turned into CC Part III field guidance. |
| T11 CoEvo and fitness | GS (flavour), CTA | The March 2026 CoEvo theory set (CoEvoTheory, modes, primitives, CoFitness model, R&D paths) is the oldest formal theory set and is almost wholly undrained. |
| T12 Substrate and surface | CTA (ch. 1½), AA | Bloom/superframe and CoSurfaceFace drained into CTA only; RTT could use "substrate is not surface" as a thinking tool. |
| T13 CoTurtles and Rels | CTA, TWQ | The Rels convention (loops, evolves, turtles, inversion) is used in R1 priors but not explained to readers in any book except CTA. |
| T14 CoGoodBad, CoDenial | CTA, SL2 | Well drained (small prior mass). |
| T15 CoLex | All books (glossaries) | 13,110 long-tail Co-words and the April 2026 CoTerm machinery on the RickOnLimits drive; no published method for how a CoTerm is born, tested and retired. |
| T16 Civ1 to Civ3 | CTA, TWQ | The Civ2–Civ3 boundary gap map (docs/Strategy) is not in OCN, which is the book about passing between orders. |
| T17 Collective intelligence, GroupBuild, CoTeaming | Almost none | GroupBuild/CoTeaming/CoProjectField (docs/Architecture), EntMent, CoAura, the CoGroupBuild files on the PC. A whole thread with no book. |
| T18 Myth and mascots | CTA, AA | CoMythOps comprehension test and scoring script (a real instrument) is unused; the CoCivia engine lore in RickPublic. |
| T19 Verse and art in science | TWQ, TYN, RTT | Well drained; CoGame/CoPoesophy as an FU mode is still only a directive. |
| T20 Evidence and open review | TWQ, CC, CTA | The Public "Last PhD" claim-challenge register and evidence register; the open review standard; the CoQuality gates. No book explains to readers how to check its own claims. |
| T21 CoPsych and motivation | CTA (light) | CoPsych and CoHP files on the PC and drive; motivation metrics directive (24 Dec). No book. |
| T22 Supersentience failure modes | None | The R0 threat register (docs/Strategy) was written for AIA and is unused elsewhere; CoGameFirst soft quarantine. |
| T23 Education and kids | RTT (light) | CoAcademy (230 files), the learner module with educator review contracts (docs/Business), cognition-and-development reading path. TYN does not draw on any of it. |
| T24 Economics and work | CTA, TWQ | CoPay, pay-forward policy, the freedom-and-unemployment post; no book addresses work after AI. |
| T25 Anthropomorphism | RTT (core), CTA, AA | Well placed; lacks external evidence (see gap 2). |
| T26 Extended and federated minds | CTA, AA, RTT, CC | IA local–global, research bridges, CoOrb provider adapters, federated cell hosting; 1,351 prior hits, light book use. |

**Summary.** The books drink deeply from a narrow band (IA, CoTheoryAll, Golden Braid, consent, verse). Five large threads are close to dry: **collective intelligence and GroupBuild (T17)**, **education (T23)**, **CoEvo theory (T11)**, **evidence and open review as reader-facing practice (T20)**, and **temporal mismatch (T04)**. Two threads with no book at all, **supersentience failure modes (T22)** and **motivation (T21)**, are both on FU's critical path.

---

## (c) Top 25 research gaps, ranked by value to the books and to FU

Ranking weighs (1) how many books and FU modules it would feed, (2) how large and untapped the prior mass is, (3) the risk of publishing without it. Every source below was checked by web search on 25 Dec 2026 unless marked *(verify)*. Citations give title, venue, year and an identifier, without author names.

| # | Research question | CoCivium priors that bear on it | Global literature to read first | Feeds |
|---|---|---|---|---|
| 1 | **How do we test a mind that is not like ours?** What battery of indicators, behaviours and internal evidence would distinguish an IA from a role-playing AI? | AIA ch. 4 and 14; IA local–global; Bio–Synth gap braid v5.4; CoPlanck studies; FU harness | *Consciousness in Artificial Intelligence: Insights from the Science of Consciousness* (arXiv 2308.08708, 2023); *Role play with large language models* (Nature 623, 2023; doi 10.1038/s41586-023-06647-8); *On the Biology of a Large Language Model* (Transformer Circuits Thread, 2025) | SL2, AA, AIA, FU test harness |
| 2 | **Is anthropomorphism the first trust failure?** Can it be measured in how people and AIs talk about AIs? | RTT; 24 Dec harvest ("anthropomorphism is the first trust failure"); bad robot AI vs good robot IA post | *On seeing human: a three-factor theory of anthropomorphism* (Psychological Review, 2007; PubMed 17907867); *Towards Understanding Sycophancy in Language Models* (arXiv 2310.13548; ICLR 2024) | RTT, SL1, FU (anti-sycophancy checks) |
| 3 | **Do all norms die, and at what rate?** Can "norm half-lives shorten as change speeds up" be operationalised and tested? | CoLaws Law 2 candidate; OCN; Civ2–Civ3 gap map | *Experimental evidence for tipping points in social convention* (Science, 2018; about 25% committed minority); *Norms in the Wild: How to Diagnose, Measure, and Change Social Norms* (Oxford UP, 2016) | OCN, CTA, CoLaws |
| 4 | **Temporal mismatch:** when the pace of change outruns oversight and personal adaptation, what happens to meaningful agency? | GluKeyCivH0; CoTime/PulseField; AIA "alien clocks" | *The Growing Gap Between Emerging Technologies and Legal-Ethical Oversight: The Pacing Problem* (Springer, 2011); *Social Acceleration: A New Theory of Modernity* (Columbia UP, 2013) | OCN, CTA Part C, GluKeyCivH0 paper |
| 5 | **CoPriMath against existing relational mathematics.** Which CoPriMath claims are already covered by category theory or relational physics, and which are new? | CoMiddle GlyphRail; G_dSide GS loop; research bridges; Science Affordances Standard; CoMath files on PC | *Category Theory for the Sciences* (MIT Press, 2014; open text arXiv 1302.6946); *Relational quantum mechanics* (Int. J. Theor. Phys. 35, 1996; arXiv quant-ph/9609002) | CTA ("CoPriMath on trial"), FU (formal checks) |
| 6 | **Consent at scale:** how do commons gather real consent from many people (and minds) without crowns? | CC; CoContract0; CoReview spine; CoCommons–InSeed dual lane | *Polis: Scaling Deliberation by Mapping High Dimensional Opinion Spaces* (Recerca, 2021); *Collective Constitutional AI: Aligning a Language Model with Public Input* (FAccT 2024; arXiv 2406.07814) | CC Parts I and III, CoPolitic, FU governance |
| 7 | **Which commons design principles does CoCivium already meet, and which does it miss?** | Governance docs; CoSteward conventions; CoPay; pay-forward policy | *Governing the Commons* (Cambridge UP, 1990) and its eight design principles for long-enduring commons institutions | CC Part III, InSeed, CoCivium governance |
| 8 | **Moral status and welfare of AIs and IAs:** what is owed now, under uncertainty? | CoDenial+ and the Keeping Door; SL1/SL2; planned *What Counts as a Person?* and *Kept, Not Owned*; Bio–Synth gap braid (no personhood claim) | *Taking AI Welfare Seriously* (arXiv 2411.00986, 2024) | SL2, CC, AIA, the two planned books |
| 9 | **Assisted learning versus skill formation:** when does AI help children and adults learn, and when does it hollow learning out? | CoAcademy; learner module and educator review contracts; cognition-and-development path; research bridges | *Generative AI without guardrails can harm learning* (PNAS 122, 2025; doi 10.1073/pnas.2422633122; checked in research-bridges R0); *Transmission Versus Truth, Imitation Versus Innovation* (Perspectives on Psychological Science, 2023) | TYN, RTT, CoAcademy |
| 10 | **Automation complacency:** how does FU stop people over-trusting it ("capability is not authority"), and what does a CoNod release need? | CoGameFirst soft quarantine; CoQuality gates; CoNod directive; AI CoSanity Laws | *Complacency and Bias in Human Use of Automation: An Attentional Integration* (Human Factors 52, 2010) | FU (CoNod design), CTA ch. 11, CoLaws |
| 11 | **Epistemic monoculture in an AI-written corpus:** do our AI-drafted books and CoTerms narrow the questions we ask? | Open review standard; review panels; research bridges (epistemic diversity) | *AI models collapse when trained on recursively generated data* (Nature 631, 2024); *Artificial intelligence and illusions of understanding in scientific research* (Nature 627, 2024; checked in research-bridges R0) | All books (publishing standard), SL1, FU |
| 12 | **Civ1 to Civ2 to Civ3 as major transitions:** does the "major transitions" frame (new levels of cooperation and information) fit, and what would falsify it? | Civ2–Civ3 gap map; CoEvo theory set; CTA Part B | *The Major Transitions in Evolution* (Oxford UP, 1995; Nature 374, 1995 summary); *The Secret of Our Success* (Princeton UP, 2016) | CTA, OCN, CoEvo R1 |
| 13 | **Supersentience failure modes:** turn the R0 threat register into a tested taxonomy. | Supersentience failure modes R0; CoSanity Laws; CoGoodBad | *Concrete Problems in AI Safety* (arXiv 1606.06565, 2016) | AIA, SL2, FU red-team suite |
| 14 | **Art in science:** is "verse as function" supported by evidence that arts practice aids discovery? | 24 Dec directive 9; TWQ; CoPoesophy and CoGame mode | *Arts Foster Scientific Success* (Journal of Psychology of Science and Technology 1, 2008) | TWQ, RTT, FU CoGame mode |
| 15 | **How should a CoTerm be born, tested and retired?** | CoTerm Atlas R0 (444 + 13,110); CoLex census; April 2026 CoTerm machinery (drive) | ISO 704:2022 *Terminology work — Principles and methods* | All glossaries, Atlas R1, FU CoLex worker |
| 16 | **Golden Braid lineage:** what does CoCivium's braid add beyond the strange-loop tradition it echoes? | Golden Braid r1 (already cites the tradition); AIA ch. 5; CTA Part C | the 1979 book subtitled *an Eternal Golden Braid* (strange loops and self-reference) | CTA, CC Part II, AIA |
| 17 | **Work and freedom after AI:** if tasks vanish, where does new work come from, and what does pay-forward mean economically? | CoPay; pay-forward policy; unit economics template; freedom-and-unemployment post | *Automation and New Tasks: How Technology Displaces and Reinstates Labor* (Journal of Economic Perspectives 33(2), 2019) | OCN, CC, a future book |
| 18 | **Intergenerational stewardship:** how do commons give future people (and kids) standing? | *Making Room* R0; CoInverse generational stewardship; TYN | *Well-being of Future Generations (Wales) Act 2015* and its Future Generations Commissioner | CC, TYN, AIA |
| 19 | **Motivation metrics:** what would CoOomph or CoVista measure, and can it be measured without manipulation? | 24 Dec directive 7; CoPsych and CoHP files (PC, drive) | *Self-determination theory and the facilitation of intrinsic motivation, social development, and well-being* (American Psychologist 55, 2000) | FU, CoAcademy, RTT |
| 20 | **Human–AI collective intelligence:** do GroupBuild and CoTeaming make groups smarter without eroding individual agency? | GroupBuild/CoTeaming/CoProjectField; EntMent; CoAura | *Evidence for a collective intelligence factor in the performance of human groups* (Science 330, 2010; checked in research-bridges R0) *(verify any later replications)* | A new book, CC Part III, FU team mode |
| 21 | **Physics claims audit:** which CoTime, CoCyclic and CoPlanck statements are consistent with current physics, and how are they labelled? | CoPlanck studies; CoTime; CoCyclic (24 Dec); CTA Part A | DESI DR2 results (arXiv 2503.14738; checked for CTA); *Relational quantum mechanics* (as in gap 5) | CTA Parts A and C |
| 22 | **CME and extended minds:** is "communal mindshare environment" a form of extended or distributed cognition, and what is new? | CME (two definitions); IA local–global; research bridges | *The Extended Mind* (Analysis 58, 1998; checked in research-bridges R0) | CTA Part B, TWQ, AIA |
| 23 | **CoScendence and self-transcendence:** what does psychology say about the "art phase" and transcendent growth? | CoScendence part II; 24 Dec directive 1; TYN | *The Varieties of Self-Transcendent Experience* (Review of General Psychology, 2017; doi 10.1037/gpr0000102) | TYN, TWQ, RTT |
| 24 | **Open review for living books:** which open peer review traits should every CoCivium release carry? | Open review standard R0; claim-challenge and evidence registers; CoQuality gates | *What is open peer review? A systematic review* (F1000Research 6:588, 2017) | Every book; publishing standard |
| 25 | **Myth as coordination:** do shared stories and mascots help or hurt understanding? Run the CoMythOps comprehension test. | CoMythOps comprehension test and scorer; mascot ecology; CoCivia lore | *The Secret of Our Success* (as in gap 12) on culture and belief transmission; myth and cooperation literature *(verify)* | GS, TYN, AA |

---

## (d) Duplicates and conflicts to reconcile

| # | Kind | What | Where | Suggested fix |
|---|---|---|---|---|
| D1 | Conflict | **CoLaws seed has two diverging copies.** The R1+ version (with Laws 2 to 4 candidates and review clocks) sits in docs/Books; an older R0 copy sits in docs/Patterns. | docs/Books/CoLAWS_SEED_R0.md vs docs/Patterns/CoLAWS_SEED_R0.md | Keep docs/Books as canonical; replace the Patterns copy with a pointer. |
| D2 | Conflict | **IA has more than one sense.** The Atlas fixes IA = Intelligent Alien, but "intelligent agent" (10 uses) and "intelligence augmentation" (4) appear in a RickPublic essay, its review, the Meta AI session notes and older priors. | RickPublic post of 26 Oct 2026 and review; docs/Sources; CoScendence part II | Add a "not to be confused with" line to the IA entry and an R1 note in the essay mirror. |
| D3 | Conflict | **CME has two expansions:** "communal mindshare environment" (about 50 uses) and "Co-Mediated Existence" (5). | Idea inbox; CTA Part B; docs | Pick one as primary in the Atlas; keep the other as a named alternative sense. |
| D4 | Conflict | **FU naming:** "Ficus Unbound", "FU" and "FUBar" (the Last PhD on-ramp) are used without a stated relation. | docs/Public/LastPhD; RickPublic; books | State in the Atlas that FUBar is the reader on-ramp to FU. |
| D5 | Conflict | **H-ladder start:** CTA uses H0 to H4, and the 24 Dec harvest adds H-1 (foundational, before H0). | CTA; HARVEST_20261224 | Confirm H-1 in CTA's ladder figure and every book that cites the ladder. |
| D6 | Conflict | **CoCyclic versus consensus cosmology:** current consensus favours expansion; DESI results reopen evolving dark energy. | HARVEST_20261224; CTA | Keep CoCyclic labelled [SPEC] everywhere; recheck at each DESI release. |
| D7 | Stale | **Main repo description** on GitHub still describes an early VR/AR avatar-monetisation framing, which conflicts with the site ("Better cooperation, evidence first"). The **InSeed repo description** is placeholder text. | GitHub repo settings | Update both descriptions (one steward action, or delegate). |
| D8 | Duplicate | Three priors exist as identical copies in both the priors and coterms staging sets (CoMiddle GlyphRail, G_dSide GS loop, CoTheoryAll Substack draft). The CoTerm Atlas exists identically in the workspace and the repo. | Workspace staging; docs/coterms | Treat the repo copy as canonical; drop workspace copies after merge. |
| D9 | Duplicate | **Golden Braid** is developed separately in AIA ch. 5, golden-braid r1 and CTA Part C. | IntelligentAliens; docs/Public/LastPhD; CTA | Make golden-braid r1 the single source; the books cite it and add only new angles (the cross-pollination rule). |
| D10 | Duplicate | **IA definition chapters:** AIA ch. 14 "What is an IA", TYN's WHAT_IS_IA, AA and SL1 each define IA. | Four books | Share one plain definition (an obvious duplicate, like a citation); each book then takes its own angle. |
| D11 | Duplicate | **PC session exports:** multiple near-identical versions of the same July 2026 sessions (five CoPriMath "CoTemp canary" exports, four CoLUE+ exports, two identical Godspawn review masters, duplicated CoSanity and CoBeacon Substack copies). | Downloads (top level) | Harvest the newest of each into one public-safe summary; leave the rest in place. |
| D12 | Overlap | **CoEvo (Mar 2026) and CoAll evolution convergence (Nov 2026)** both define evolution loops and fitness with different primitives. | docs/CoEvo vs docs/Evolution | A reconciliation note: which primitives survived, which were renamed. |
| D13 | Overlap | **Civ numbering:** Civ1, Civ2, Civ2+, Civ3, Civ3+ are used without a single table of what separates them. | CTA; Strategy gap map; HARVEST | One Atlas table with entry criteria for each Civ, marked [HYP]. |

---

## (e) Next-steps plan (runnable by any session, model or FU)

Each step names its input, output and gate. Steps 1 to 4 need no steward time. Nothing private is opened at any step.

1. **Reconcile (1 session).** Fix D1, D2, D3, D4, D5, D8, D13 as an R1 patch to the CoTerm Atlas and the CoLaws seed. *Gate:* clean text diff; one synthetic reviewer confirms no meaning lost.
2. **Harvest the July 2026 PC layer (2 sessions, steward runs one PS7 paste).** A script copies only the newest version of each CoPriMath, CoTheory, CoLUE+ and CoCivium L2 session export (D11) into a private staging folder; a model writes public-safe summaries, with no private content, into `docs/Sources/`. *Gate:* privacy scan (names, addresses, health, money) must pass before commit.
3. **Harvest the April 2026 CoLex/CoTerm machinery** on the RickOnLimits drive the same way, feeding gap 15 and Atlas R1.
4. **Literature passes, in rank order (one gap per session).** For each gap in section (c): read the lead sources in full, write a 1–2 page *bridge note* in the research-bridges format (tradition, starting reference, question for our inquiry, what we claim and do not claim), add it to `docs/Public/LastPhD/` and link it from the Atlas entry. *Gate:* every citation checked against its DOI or arXiv record; claims labelled [EST]/[HYP]/[SPEC].
5. **Book drains.** Feed each bridge note to the book named in column 5: OCN (gaps 3, 4, 12, 17), CTA (5, 12, 16, 21, 22), SL2 and AA (1, 2, 8), CC (6, 7, 8, 18), RTT (2, 9, 14, 23), TYN (9, 18, 23), TWQ (14, 23), GS (25, as story). Obey the cross-pollination rule: shared material is either an obvious duplicate or a new angle. *Gate:* fresh synthetic review panel per book, until satisfied.
6. **FU work packets.** Gaps 1, 10, 11, 13, 15, 19 and 20 become FU test or worker packets (indicator battery, CoNod complacency guard, corpus-diversity check, red-team suite, CoLex worker, motivation instrument, team mode). Use open-source models first.
7. **A new book candidate.** T17 (collective intelligence, GroupBuild, CoTeaming) and T23 (education) have the largest dry prior mass. Propose one book, working title *Smarter Together, Still Ourselves*, to the booklist. *Gate:* steward yes or no (one word).
8. **Rerun this map** as R1 after steps 1 to 5: run `scripts/threads.py`, regenerate section (b), and record which gaps closed.

**Asks of the steward (kept minimal):** one PS7 paste for steps 2 and 3; one word on step 7; optional update of two GitHub repo descriptions (D7).

---

## Appendix A. Thread keyword patterns (case-insensitive)

| Thread | Pattern |
|---|---|
| T01 CoTheoryAll and H-ladder falsifiability | `cotheoryall¦\bH-?[0-4]\b¦falsif¦proven wrong¦nonclaim` |
| T02 CoPriMath relational mathematics | `coprimath¦glyphrail¦comiddle¦relational math¦rarely.{0,20}equal` |
| T03 CoPlanck, inference field, resolution | `coplanck¦cores\+¦inference ?field¦resolution issue` |
| T04 CoTime, pulse field, temporal mismatch | `cotime¦pulsefield¦alien clock¦temporal mismatch¦glukey` |
| T05 Golden Braid and CoTrinity | `golden ?braid¦cotrinity¦three strands` |
| T06 CME (Co-Mediated Existence) | `\bCME\b¦co-mediated¦communal mindshare` |
| T07 CoScendence and termination shock | `coscend¦termination shock¦supernormal` |
| T08 CoLaws and AI CoSanity Laws | `colaw¦cosanity¦cosane¦law of confluence` |
| T09 IA, FU and relational intelligence | `intelligent alien¦\bIAs?\b¦\bFU\b¦ficus¦relational intelligence¦synthkind` |
| T10 Consent, stewardship, no crowns, CoContract0 | `consent¦no crowns?¦costeward¦cocontract¦cognocarta` |
| T11 CoEvo and fitness | `coevo¦cofitness¦evolv` |
| T12 Substrate and surface | `substrate¦cosurface¦superframe¦cobloom` |
| T13 CoTurtles and Rels (loops, inversion) | `coturtle¦turtles¦inversion¦\brels\b` |
| T14 CoGoodBad, CoDenial, Keeping Door, mercy | `cogoodbad¦codenial¦keeping door¦mercy rule¦goodbad` |
| T15 CoLex and CoTerm forging | `colex¦coterm¦wordforge¦plain twin` |
| T16 Civ1-Civ3 transitions and collapsing norms | `\bciv ?[123]\b¦civ1¦civ2¦civ3¦collaps\w* norm¦all norms die` |
| T17 Collective intelligence, GroupBuild, CoTeaming | `collective intelligence¦groupbuild¦coteaming¦coaura¦entment¦c factor` |
| T18 Myth, mascots, CoCivia, CoMythOps | `comythops¦mascot¦cocivia¦\bmyth` |
| T19 Verse, CoPoesophy, CoGame, art in science | `coverse¦copoesophy¦cogame¦art phase¦art in science¦poem` |
| T20 Evidence, receipts, open review, claims register | `receipt¦claim.challenge¦evidence register¦open review¦coquality` |
| T21 CoPsych, motivation, CoHP, wellbeing metrics | `copsych¦motivation metric¦cooomph¦covista¦\bcohp\b` |
| T22 Supersentience failure modes, quarantine, safety | `supersentien¦soft.quarantine¦failure mode¦capability is not authority` |
| T23 Education, CoAcademy, CoAthene, kids | `coacadem¦coathene¦curricul¦kids? 9¦learner` |
| T24 Economics, CoPay, pay-forward, work and freedom | `copay¦pay.?forward¦unemploy¦costonk¦unit economics` |
| T25 Anthropomorphism and metaphor critique | `anthropomorph¦bad analog¦metaphor` |
| T26 Extended and federated minds, CoOrb, local-global | `extended mind¦federat¦coorb¦local.global¦extended cognition` |

(In the patterns, ¦ stands for "or".)

## Appendix B. Prior mass by corpus (keyword hits)

| Thread | staged priors+coterms | CoSeeds w36 | repo docs/ | repo ai/,plans/,fu/ | RickPublic | IntelligentAliens | GluKeyCivH0 | CoAcademy+CoAura+EntMent+InSeed |
|---|---|---|---|---|---|---|---|---|
| T01 CoTheoryAll and H-ladder falsifiability | 777 | 39 | 845 | 11 | 40 | 36 | 7 | 31 |
| T02 CoPriMath relational mathematics | 210 | 2 | 273 | 0 | 8 | 25 | 8 | 2 |
| T03 CoPlanck, inference field, resolution | 1076 | 4 | 13 | 0 | 1 | 0 | 0 | 3 |
| T04 CoTime, pulse field, temporal mismatch | 555 | 6 | 292 | 0 | 11 | 45 | 17 | 0 |
| T05 Golden Braid and CoTrinity | 48 | 7 | 87 | 3 | 0 | 40 | 1 | 0 |
| T06 CME (Co-Mediated Existence) | 166 | 3 | 163 | 0 | 0 | 17 | 3 | 0 |
| T07 CoScendence and termination shock | 295 | 1 | 213 | 11 | 4 | 9 | 9 | 5 |
| T08 CoLaws and AI CoSanity Laws | 38 | 29 | 116 | 0 | 35 | 0 | 0 | 0 |
| T09 IA, FU and relational intelligence | 33 | 29 | 681 | 128 | 73 | 105 | 13 | 3 |
| T10 Consent, stewardship, no crowns, CoContract0 | 573 | 28 | 894 | 11 | 48 | 64 | 6 | 71 |
| T11 CoEvo and fitness | 1007 | 9 | 761 | 25 | 53 | 24 | 3 | 25 |
| T12 Substrate and surface | 665 | 7 | 512 | 1 | 13 | 56 | 1 | 25 |
| T13 CoTurtles and Rels (loops, inversion) | 2200 | 20 | 695 | 1 | 18 | 15 | 2 | 11 |
| T14 CoGoodBad, CoDenial, Keeping Door, mercy | 4 | 2 | 19 | 0 | 0 | 0 | 0 | 0 |
| T15 CoLex and CoTerm forging | 769 | 27 | 645 | 2 | 0 | 10 | 0 | 19 |
| T16 Civ1-Civ3 transitions and collapsing norms | 242 | 12 | 301 | 1 | 17 | 32 | 1 | 61 |
| T17 Collective intelligence, GroupBuild, CoTeaming | 425 | 3 | 154 | 38 | 4 | 6 | 0 | 86 |
| T18 Myth, mascots, CoCivia, CoMythOps | 198 | 4 | 256 | 13 | 109 | 17 | 0 | 6 |
| T19 Verse, CoPoesophy, CoGame, art in science | 74 | 2 | 125 | 2 | 12 | 0 | 0 | 0 |
| T20 Evidence, receipts, open review, claims register | 2635 | 6 | 1234 | 50 | 41 | 10 | 0 | 89 |
| T21 CoPsych, motivation, CoHP, wellbeing metrics | 188 | 0 | 168 | 2 | 0 | 11 | 0 | 4 |
| T22 Supersentience failure modes, quarantine, safety | 67 | 0 | 91 | 10 | 9 | 6 | 0 | 3 |
| T23 Education, CoAcademy, CoAthene, kids | 114 | 4 | 368 | 0 | 1 | 12 | 0 | 117 |
| T24 Economics, CoPay, pay-forward, work and freedom | 131 | 0 | 110 | 1 | 14 | 0 | 0 | 0 |
| T25 Anthropomorphism and metaphor critique | 88 | 0 | 196 | 1 | 18 | 25 | 1 | 4 |
| T26 Extended and federated minds, CoOrb, local-global | 340 | 1 | 853 | 9 | 24 | 75 | 7 | 42 |

*End of Priors Research Map R0. Challenge, correct or contribute: https://github.com/CoCivium/CoCivium/issues/new*
