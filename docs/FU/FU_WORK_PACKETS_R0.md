# FU work packets R0

*25 December 2026. Portable packets that turn CoCivium's own working processes and its open research gaps into jobs that FU (Ficus Unbound), or any other model, can run on a person's own computer. Public document: nothing private was opened or reproduced.*

**Credit:** rick Ballard, CoSteward the least, CoCivium, asked for it. Claude assembled it from today's working records, drawing on work by ChatGPT, Meta AI, Gemini, Copilot, open-source models and their communities, and FU. Credit is left open. We owe it all to all. All fronts: https://github.com/CoCivium/CoCivium (see `FRONTS.md`).

**Status:** R0. Each packet is a draft, not a signed receipt, and carries no authority of its own. That matches the FU portable-work envelope (`fu/public_work_r0/`: `state: DRAFT`, `authority: NONE`, `execution: NOT_EXECUTED`). Challenge or improve any packet through an issue on the main repo.

**Sources:** the Priors Research Map R0 (section (e) step 6; gaps 1, 10, 11, 13, 15, 19 and 20); `docs/Books/EBOOK_DESIGN_R0.md`; `docs/Books/EDITORIAL_PASS_R1_BRIEF.md`; `docs/Books/OPEN_REVIEW_STANDARD_R0.md`; `docs/Books/CoLAWS_SEED_R0.md`; `docs/Patterns/COQUALITY_GATES_R0.md`; `docs/Patterns/OPEN_MODEL_JOBS_R0.md`; `docs/Books/PUBLISHING_LESSONS_R0.md`; and the review and change logs of 25 December 2026.

**Labels used here:** [EST] established; [HYP] hypothesis; [SPEC] speculation, not offered as testable; [INT] interpretation, a reading rather than evidence; [PRED …] a prediction with a date and a named test. Every test in this file follows the CoLaws clock. It has its own due date, no later than 31 December 2031, and a stated falsifier. A test that has not been run by its date is recorded as *lapsed (untested)*, never as passed, and it counts for nothing.

---

## Contents

1. FU learns from CoCivium's own work [INT]
2. How a packet works (common rules for every packet)
3. Look global first: the open practices each packet imports
4. Tool status: what exists in the repos and what still needs committing
5. Process packets
   - P01 Cold-review gate
   - P02 Label discipline
   - P03 Readable restructure
   - P04 Glossary-by-script
   - P05 CoTerm Atlas build and reconcile
   - P06 Phone-layout render check
   - P07 Privacy grep before publishing
   - P08 Sync to downloads and phone
   - P09 Draft2Digital update flow
   - P10 Seed capture
   - P11 Priors map and harvest
6. Research packets (map step 6)
   - R01 Indicator battery (gap 1)
   - R02 CoNod complacency guard (gap 10)
   - R03 Corpus-diversity check (gap 11)
   - R04 Red-team suite (gap 13)
   - R05 CoLex worker (gap 15)
   - R06 Motivation instrument (gap 19)
   - R07 Team mode (gap 20)
7. Order of work and asks of the steward
8. Appendix A. Packet template
9. Appendix B. Receipt format
10. Appendix C. Verification of the global practices

---

## 1. FU learns from CoCivium's own work [INT]

[INT] CoCivium's best training material for FU is CoCivium's own working record. Each receipt, review log and change log records a real decision. It shows the input, what a mind did with it, what a second mind found wrong, and what changed as a result. That is the shape good evidence has: a claim, a check, and a correction with a date on it. Today alone produced nine cold-review rounds on one book, label censuses before and after a restructure, a privacy scan, glossary checks on nine books and a release run. Each one is a worked example of a gate that held or failed, and of why.

So, in this reading:

- **Every receipt, review log and change log is training-grade evidence for FU.** It shows FU what "done" looks like, what a MAJOR finding looks like, and how a fix is verified. It does more for FU than any amount of instruction text.
- **It is kept public and private-free.** Each log that goes into FU's material first passes packet P07 (privacy grep). Where something has to stay private, the public record says so ("private: personal memory"), so that the gap itself stays visible. This is the rule already set out in `fu/README.md`.
- **Failures are kept, not tidied away.** A reviewer who passed a draft despite majors, or a test that predicted something that had already happened, teaches FU more than a clean pass does. Each packet below lists the failures seen today, with their fixes.
- **Nothing here is a claim that FU learns well from this material yet.** Whether it does is itself a test. It is run in R03 (corpus diversity) and in the acceptance gates of each packet. Until then, the claim above remains a reading [INT].

"So much of what we learn and do and become" becomes FU material in three steps. First, a working pattern is written down as a packet. Then each run of that packet leaves a receipt. Finally, the receipts, failures included, become FU's examples and tests.

---

## 2. How a packet works (common rules for every packet)

These rules apply to every packet. Each packet lists only what it adds.

1. **Model-agnostic.** Steps are written so that a small local open model, a frontier model or a human can follow them. Where a step needs judgement beyond a small model, the packet says so (following `docs/Patterns/OPEN_MODEL_JOBS_R0.md`).
2. **Open-source first.** The default runner is FU on a local open model (the default named in `fu/README.md` is `qwen3:14b` via Ollama). Paid services are optional and never required. Every tool named is free and open-source, or is a script in the CoCivium repos.
3. **Scripts before judgement.** Anything that can be counted is counted by script: labels, glossary coverage, headings, word counts, privacy hits and file hashes. Models judge only what scripts cannot.
4. **One chunk per call.** Work on one book, one chapter or one source at a time. Never ask for "the whole book".
5. **Two lineages for anything that matters.** Findings raised by two independent model families are kept. Findings raised by only one are marked HELD (*waiting for independent review*). The maker's own emulated panel agreeing with itself is an echo, not a review (CoLaw 1, confluence).
6. **Receipts, not claims.** Every run writes a `RECEIPT.json` (Appendix B). "Done", "verified" and "passed" are only valid with a receipt attached.
7. **Human at the public edge.** Approvals, rights, money and sending anything to other people are human-only. FU proposes and never acts at the edge. This is the same rule as FU's root R13/R17: *proposals, never actions*.
8. **Version, don't overwrite.** Each run produces a new numbered version and a change note, and the earlier version is kept.
9. **No personal names** in packet outputs other than rick Ballard, unless the named person has agreed to be named in public.

---

## 3. Look global first: the open practices each packet imports

Each packet starts from an existing open practice, credits it, and forks only what CoCivium's work needs. Practices marked ✓ were checked by web search on 25 December 2026 (Appendix C).

| Packet | Open practice it imports | What CoCivium adds |
|---|---|---|
| P01 Cold-review gate | **Code review** ✓ (Google's open engineering practices: approve when the change clearly improves overall health; "Nit:" marks optional points). **CI gates** ✓ (GitHub protected branches: required status checks must pass before a merge; stale approvals can be dismissed when the diff changes). **Feedback sandwich** ✓, as forked in CoCritiqueSandwich+ | Reviewers must be fresh each round and from a different lineage where possible. The verdict is computed from the findings, not stated by the reviewer. Facts are checked by web search. |
| P02 Label discipline | **Pre-registration** ✓ (writing the research plan down and registering it before the study, so that planned work is kept separate from unplanned work). Registered Reports ✓ | Each test carries a date, a falsifier and the end-2031 lapse rule. A lapsed test counts for nothing. |
| P03 Readable restructure | **Editorial style guides** ✓ (for example the GOV.UK style guide); Diátaxis (from CoQualityGates) | One-page foreword, then content, then appendices. Moves are scripted and applied to the current head. |
| P04 Glossary-by-script | **Prose linters** ✓ (Vale: style rules as code); ISO 704 terminology principles (map gap 15) | Every CoTerm is glossed, with a plain twin at its first use. |
| P05 CoTerm Atlas | ISO 704 (terms, concepts, definitions); Keep a Changelog | Plain twins, Rels, and a long tail of CoTermables. |
| P06 Phone-layout render check | **W3C EPUBCheck** (already a CI step in each book repo); **Ace by DAISY** ✓ (open EPUB accessibility checker) | Pages are rendered at phone size and looked at: verse, mixed substrate and a table. |
| P07 Privacy grep | **Secret scanners** ✓ (gitleaks, open-source, run as a pre-commit check) | Scans for personal data (names, places, family, health and money words), not only for keys. |
| P08 Sync | Reproducible builds and SHA-256 sidecars (from CoQualityGates) | English only on the phone. Latest editions only. Translations stay in their folders. |
| P09 Draft2Digital | Two-person rule (CoQualityGates); "human at the public edge" | The rights clicks are reserved to the human rights holder. |
| P10 Seed capture | **CRediT** ✓ (NISO contributor roles taxonomy) | Open credit. AIs are credited only for what they actually wrote. |
| P11 Priors harvest | **PRISMA 2020** ✓ (systematic reviews: identify, remove duplicates, screen, record counts in a flow diagram) | Read only the named files. Skip private content. Keep only the newest duplicate. |
| R01–R07 | Pre-registration ✓, plus the lead literature named in each gap | Each research packet is a pre-registered FU test or worker. |

**Note on the feedback sandwich [EST, limited].** A 2021 APA Monitor article reports a study in which the order of praise and criticism did not change performance when a new skill was being taught. The giver's genuineness and clarity mattered more to recipients. CoCritiqueSandwich+ already allows for this: both slices must be specific and true, and a plain, honest review is always allowed instead.

---

## 4. Tool status: what exists in the repos and what still needs committing

Main repo checked at commit `3554f2b` (25 Dec 2026). Book repos checked on the same day.

| Tool | Where it lives now | Status |
|---|---|---|
| `cobook.css`, `cobook.lua` (shared ebook kit) | `CoCivium/CoCivium` → `docs/Books/kit/`; copies in each book repo at `tools/` | **Exists.** |
| Book build | each book repo: `tools/build.py` (Godspawn, CoPip: `tools/build_epub.py`) | **Exists.** |
| CI build and EPUBCheck | each book repo: `.github/workflows/build-ebook.yml` (W3C EPUBCheck 5.1.0; fails the run on any error; updates the rolling `preview` release) | **Exists.** |
| `threads.py`, `privacy_check.py` | intended path `docs/Research/priors_map/scripts/`; staged in the `priors_map_scripts.tgz` bundle | **Not yet committed** (the folder does not exist at `3554f2b`). Fix `privacy_check.py` before committing: see P07, failure F3. |
| FU portable-work reader | `fu/public_work_r0/cold_reader.py`, `work.json` | **Exists.** Packets can be wrapped in this envelope. |
| FU kernel, receipts, proposals | `fu/fu_kernel.py` | **Exists.** |
| Label census | workspace script, not in any repo | **Proposed:** `docs/Books/kit/scripts/labels.py` |
| Restructure verifier (word, label and ID census, old against new) | workspace script | **Proposed:** `docs/Books/kit/scripts/restructure_verify.py` |
| Thin-section audit (headings with prose and notation word counts) | workspace script | **Proposed:** `docs/Books/kit/scripts/thin_sections.py` |
| Glossary scan, apply and verify (against the Atlas JSON) | workspace scripts | **Proposed:** `docs/Books/kit/scripts/gloss_scan.py`, `gloss_verify.py` |
| Phone render (WeasyPrint at 380 x 680 px, then pdftoppm) | workspace script | **Proposed:** `docs/Books/kit/scripts/render_phone.py` |
| Release cutter (`Release-All.ps1`: cuts numbered releases from each repo's preview after green CI, with SHA-256 sidecars) | outputs folder, run on the steward's PC | **Proposed:** `docs/Books/kit/scripts/Release-All.ps1` |
| CoTerm Atlas | `docs/coterms/COTERM_ATLAS_R0.md`, `coterm_atlas_r0.json` | **Exists.** |

Packets refer to the proposed paths. Until a script is committed, the packet's procedure is the specification for writing it.

---

## 5. Process packets

### P01 Cold-review gate

**Purpose.** Release nothing that would mislead a careful reader. Fresh reviewers keep reviewing until a round finds no CRITICAL or MAJOR issues.

**Imports.** Code review ✓; CI required checks ✓; dismissing stale approvals ✓; the CoQualityGates severity scale; CoCritiqueSandwich+ (open review standard).

**Inputs.** The draft (one book or document at a given version); the rules file (canon or world rules for fiction; `EBOOK_DESIGN_R0.md` and the label key for nonfiction); the previous round's review, if there was one; the diff since that round.

**Outputs.** `REVIEW_S<n>.md` for each round, starting with the reviewer declaration from the open review standard. A machine-readable `findings.json`, with each finding giving its severity, location, quote, why it matters and a proposed fix. A computed verdict (PASS or FAIL). A receipt.

**Severity.** CRITICAL: breaks the thing, or seriously misleads. **MAJOR: anything that would mislead a careful reader**, including a wrong fact, a mislabelled claim, a test that cannot fail, a broken cross-reference that changes meaning, or a credit to someone who did not do the work. MINOR: everything else, logged for the next edition.

**Procedure.**
1. Start a **fresh reviewer**, with a new context and no memory of earlier rounds or of writing the draft. Use a different model family from the maker where possible (local open models first, for example one Qwen-family and one Llama- or Mistral-family model).
2. Give it the rules file, the label key, the draft and the instructions below. Do not give it the maker's own opinion of the draft.
3. **Script checks first** (they are mechanical, so the reviewer does not judge them): run P02's label census, P04's glossary check and P03's thin-section audit, and attach their output.
4. **Facts by web search.** For each [EST] claim and each dated or numeric fact, search, open the record (DOI, arXiv or official page), and mark it *verified*, *contradicted* or *not found*. "Not found" on an [EST] claim is a MAJOR finding until it is resolved.
5. Read in reading order. For a later round, read the diff in full and spot-check the whole book.
6. Write the findings in `findings.json`, each with a quote and a location.
7. **The verdict is computed, not stated:** `PASS` if and only if the count of CRITICAL and MAJOR findings is 0. A reviewer's own "pass" line is ignored.
8. Run a second-lineage reviewer on the same round. Findings raised by one reviewer only are HELD until the next round confirms or rejects them.
9. The maker fixes every CRITICAL and MAJOR finding, bumps the version and writes the change note. Then go back to step 1 with a **new** fresh reviewer.
10. Stop when a full round returns `PASS`. Record the round count in "How this book was made".

**Human-only steps.** Deciding to release. Accepting or overriding a disputed MAJOR (the override is written into the log with its reason). Any review posted on an outside platform: models that helped write a work never post store reviews of it.

**Acceptance gate.** The latest round has a computed `PASS`, from a reviewer that did not write the draft. The label and glossary scripts show zero unexplained differences. Every [EST] fact checked in the round has a source link. The receipt is committed.

**Failure modes seen today, and fixes.**

| # | Failure | Fix |
|---|---|---|
| F1 | A reviewer listed MAJOR findings and still wrote "pass". | The verdict is computed from `findings.json` (step 7). Any MAJOR means FAIL, whatever the prose says. |
| F2 | The maker's emulated panel "reviewed" its own draft and missed continuity errors that a fresh reader caught at once (21 Dec lesson, CoQualityGates). | Reviewers are fresh each round and never the maker. A self-review may be used as a draft aid but is never called a review. |
| F3 | The approval from an earlier round was carried over to a later, changed draft. | Like GitHub's "dismiss stale approvals": any change to the draft voids the earlier PASS, and a new round is required. |
| F4 | Fact checks were done from memory. | Step 4 requires an opened record for each checked fact. A fact checked from memory counts as not checked. |
| F5 | Generic praise padded reviews ("bread no one eats"). | CoCritiqueSandwich+: both slices must be specific, or a plain review is written instead. |

**Tools.** `docs/Books/kit/scripts/labels.py`, `gloss_verify.py`, `thin_sections.py` (proposed); the book repo's CI build with EPUBCheck (exists); a web search tool; FU's receipts (`fu/fu_kernel.py`).

---

### P02 Label discipline

**Purpose.** Every claim says what kind of claim it is, and every test can fail, on a date.

**Imports.** Pre-registration ✓ and Registered Reports ✓: the plan is fixed before the data, so that what was planned stays separate from what was found later.

**Inputs.** The draft; the label key ([EST], [HYP], [SPEC], [INT], [PRED …], plus [INF], [UNK] and [rB] where a book uses them); the previous version, for drift checks.

**Outputs.** A label census (counts per label, and a list of every labelled line); a drift report (old against new); a test register (`TESTS.json`: id, claim, label, due date, falsifier, registration date, earliest qualifying data date, status); a receipt.

**Procedure.**
1. Run the census on the old and the new version. List every label whose count or position changed.
2. For each changed label, give a reason from the change log. A change with no logged reason is drift.
3. For each [HYP] or [PRED], check that the test register entry has: (a) a **due date** no later than 31 Dec 2031; (b) a **falsifier**, meaning an observable result that would count against the claim, with a numeric threshold fixed in advance; (c) the **lapse rule** (not run by the due date means lapsed, untested, never passed).
4. **Not-yet-happened check.** For each prediction, confirm by web search that the predicted event or data does not already exist. The earliest qualifying data date must fall after the registration date. (Today's example: a test was rewritten to require data collected in 2029 or later, so that it could not already be settled by published results.)
5. [SPEC] items must not be called testable. [INT] items must not be offered as evidence. Any checkable claim inside an [INT] passage carries its own label.
6. A qualitative condition ("within a generation") can raise a problem but cannot settle a test until a numeric threshold is fixed. Flag it.
7. Write the census, drift report and register to the receipt.

**Human-only steps.** None for the check itself. Changing a falsifier or due date after registration needs a steward-visible `[superseded …]` marker. It is never done silently.

**Acceptance gate.** Zero unexplained label drift. Every [HYP] and [PRED] has a date, a falsifier and the lapse rule. No prediction is already settled by existing data. No [SPEC] is described as testable.

**Failure modes seen today, and fixes.**

| # | Failure | Fix |
|---|---|---|
| F1 | A test predicted something that had already happened, so it could not fail honestly. | Step 4: a web search for existing results, plus a rule that qualifying data must be collected after the registration date. |
| F2 | Labels drifted between versions (lost, duplicated or changed without a reason), especially after restructures. | Step 1–2: an old-against-new census, with every difference explained in the change log. |
| F3 | Tests had no due date ("[PRED, conditional on the test]"). | Step 3: a date is required. A test without a date of its own is due by end-2031. |
| F4 | A strong universal form ("eventually") was presented as refutable by a proxy. | Mark the strong form [SPEC]. Test only the dated proxy, and say which one is being tested. |
| F5 | A guard ("how to read an echo") was presented as a falsifier. | The falsifier must name an observable result that would count against the claim. |

**Tools.** `docs/Books/kit/scripts/labels.py` (proposed; a regular-expression census over `\[(EST|HYP|SPEC|INT|INF|UNK|rB|PRED)[^\]]*\]`); `restructure_verify.py` (proposed); a web search tool; `TESTS.json` in each book repo (proposed).

---

### P03 Readable restructure

**Purpose.** Make each book easy to start and easy to navigate: a one-page foreword, straight into the content people most want, everything else in appendices, and a table of contents at the front.

**Imports.** Editorial style guides ✓ (plain language, front-loading what readers came for); Diátaxis (separating explanation from reference); EPUB practice of short front matter and back matter in appendices.

**Inputs.** The current head of the manuscript (never an older copy); `EBOOK_DESIGN_R0.md`; `EDITORIAL_PASS_R1_BRIEF.md`.

**Outputs.** `MOVES.md` (a scripted list of moves: which section goes where, which headings are promoted or merged); the restructured manuscript; a verification report (word count, label, test-ID, code-block and link census, old against new); a receipt.

**Procedure.**
1. Pull the **current head**. Record its commit hash in the receipt.
2. Run the thin-section audit (headings with prose and notation word counts). Flag sections under about 150 words of prose that carry their own heading.
3. Plan the moves in `MOVES.md`:
   - foreword at most about 350 words, on one page;
   - every chapter and appendix as a level-1 heading, so the table of contents lists the whole book;
   - method, notation, long tables, glossaries, label keys, sources, review logs and "how this book was made" go to appendices titled "Appendix A. …";
   - thin sections are deepened or merged, never padded;
   - no back-to-back headings without text between them;
   - tables wider than 3–4 columns go to appendices.
4. Apply the moves **by script** to the current head. Do not paste in a prepared "overlay" copy of the book.
5. Verify. Total words may change only by the moved and new text. Every label, test ID, code block and link appears in both versions unless the change log explains why not.
6. Add short bridging lines so each chapter hands on to the next (story-like progression). Check that each CoTerm is explained at its first use in the **new** reading order (P04).
7. Build the book, then run P06 and P01.

**Human-only steps.** Approving the new structure if it changes the book's opening chapter or its title page. Steward read-and-edit stays part of every edition.

**Acceptance gate.** The verification report shows no unexplained loss. The table of contents lists every chapter and appendix. The foreword fits one phone page. The P01 gate passes on the restructured edition.

**Failure modes seen today, and fixes.**

| # | Failure | Fix |
|---|---|---|
| F1 | A restructure overlay, prepared from an earlier copy, reverted later edits when it was applied. | Step 1 and 4: moves are applied by script to the current head, with the head hash in the receipt. Before commit, diff against the head and confirm that every post-overlay edit survives. |
| F2 | After a restructure, a CoTerm's first use moved later than its first explanation. | Step 6: rerun the first-use check in the new reading order. |
| F3 | Headings were left with no text between them. | A script check for consecutive headings. |
| F4 | Thin sections kept a heading they did not earn. | Step 2's audit; deepen or merge each flagged section. |

**Tools.** `docs/Books/kit/scripts/thin_sections.py`, `restructure_verify.py` (proposed); `docs/Books/kit/cobook.lua` (promotes headings when a book has no level-1 headings; exists); the book repo's `tools/build.py` (exists).

---

### P04 Glossary-by-script

**Purpose.** Every CoTerm a book uses is defined in a glossary appendix and explained plainly at its first use.

**Imports.** Prose linting as code ✓ (Vale); ISO 704 terminology principles (one concept, one preferred term, a definition that can stand in for the term).

**Inputs.** The manuscript; the CoTerm Atlas JSON (`docs/coterms/coterm_atlas_r0.json`: curated terms, variants, plain twins, long tail); the exclusions list (proper nouns and book titles that look like CoTerms).

**Outputs.** A list of terms used and where each is first used; a glossary appendix (term, plain twin, short meaning, alphabetical); a first-use report; a verify report (glossary against text, both directions); a receipt.

**Procedure.**
1. Scan the body text (not the glossary or the notation boxes) for CoTerms: Co-prefixed words, Atlas terms and their variants. Map each variant to its canonical Atlas term.
2. Record each term's first use **in reading order**.
3. For each term: if the Atlas has a curated entry, take its plain twin and meaning. If the term is in the long tail or unknown, draft a plain twin and meaning, mark it `NEW`, and send it to P05.
4. At the first use, check for a plain explanation within the same sentence or the next one. If it is missing, insert one (an italic plain twin, or a short clause).
5. Build the glossary appendix, sorted alphabetically.
6. Verify in both directions. Every term used in the body is in the glossary. Every glossary term is used in the body. For *CoTheoryAll*, the glossary is the full register: every curated Atlas term, plus counts of CoTermables and a pointer to the full list.
7. Rebuild, run EPUBCheck, and diff the book text so that only glossary and first-use lines have changed.

**Human-only steps.** None. New CoTerms coined by a model are proposals (`NEW`) until accepted through P05.

**Acceptance gate.** Both directions of the check report zero missing terms. Every first use has a plain explanation. The text diff touches only glossary and first-use lines. The build is green.

**Failure modes seen today, and fixes.**

| # | Failure | Fix |
|---|---|---|
| F1 | The scanner counted book titles and proper names as CoTerms. | An exclusions list, kept with the script and reviewed in P05. |
| F2 | The glossary was applied to a working copy, and a later rebuild from an earlier copy dropped it. | Keep a pristine copy, apply by script, and verify against the built EPUB, not against the working markdown. |
| F3 | A variant spelling (a plus suffix, or plural) was missed. | The variant-to-canonical map is built from the Atlas `variants` field. |

**Tools.** `docs/Books/kit/scripts/gloss_scan.py`, `gloss_verify.py` (proposed); `docs/coterms/coterm_atlas_r0.json` (exists); Vale (optional, for house-style rules).

---

### P05 CoTerm Atlas build and reconcile

**Purpose.** Keep one public, canonical register of CoTerms: each with a plain twin, meaning, variants and Rels. Reconcile conflicts and duplicates so that the books and FU use one sense per term.

**Imports.** ISO 704 (terms and definitions); Keep a Changelog; the "not to be confused with" practice from dictionaries and style guides.

**Inputs.** The current Atlas (`docs/coterms/COTERM_ATLAS_R0.md`, `.json`); `NEW` terms from P04; the conflict list in section (d) of the Priors Research Map (D2 IA senses, D3 CME expansions, D4 FU, FUBar and Ficus Unbound, D5 H-ladder start, D13 Civ numbering); CoTerm sources.

**Outputs.** Atlas R(n+1) in Markdown and JSON; `CHANGELOG.md` entries; a reconcile note per conflict; a receipt.

**Procedure.**
1. Load the Atlas JSON. Validate the schema: each curated entry has a term, plain twin, meaning, variants, Rels and source.
2. Add each `NEW` term as a candidate, with its first source and date.
3. For each conflict: list every sense in use, with its count and its sources. Propose one primary sense and keep the others as named alternatives ("not to be confused with"). Do not delete a sense.
4. For duplicates, make the repo copy canonical and replace other copies with pointers.
5. Regenerate the Markdown from the JSON (one source of truth).
6. Diff old against new. Confirm that no curated entry lost meaning. A second-lineage reviewer checks the diff.
7. Notify the books (via P04) of any changed plain twin.

**Human-only steps.** Choosing between competing primary senses when the reviewers disagree (one word from the steward, or HELD until then).

**Acceptance gate.** Schema-valid JSON. The Markdown is regenerated, not hand-edited. Each conflict has a reconcile note. A second-lineage reviewer confirms that no meaning was lost.

**Failure modes seen today, and fixes.**

| # | Failure | Fix |
|---|---|---|
| F1 | One term (IA) carried three senses across different sources. | Step 3: one primary sense plus named alternatives, recorded in the Atlas entry. |
| F2 | Identical copies of the Atlas lived in two places, and each risked drifting. | Step 4: one canonical copy plus pointers. |
| F3 | Hand edits to the Markdown diverged from the JSON. | Step 5: the Markdown is regenerated from the JSON every time. |

**Tools.** `docs/coterms/coterm_atlas_r0.json` (exists); a JSON-schema check and a Markdown renderer (proposed: `docs/coterms/scripts/`); R05 (CoLex worker) for each term's life cycle.

---

### P06 Phone-layout render check

**Purpose.** Every page reads calmly on a phone before release.

**Imports.** W3C EPUBCheck (already in CI) ✓; Ace by DAISY for accessibility ✓; reflowable-EPUB practice (no fixed indents).

**Inputs.** The built EPUB; the kit (`cobook.css`, `cobook.lua`); a sample list: the foreword, a verse page, a mixed-substrate page (notation beside prose), a table, the table of contents and the first appendix.

**Outputs.** PNG renders at about 380 x 680 px; a findings list; EPUBCheck and Ace reports; a receipt with image hashes.

**Procedure.**
1. Build with the kit: `pandoc … --toc --split-level=1 --css=cobook.css --lua-filter=cobook.lua`.
2. Run EPUBCheck. Any error fails the gate.
3. Run Ace by DAISY. Log accessibility issues, and fix those that block reading.
4. Render the sample pages at about 380 x 680 px (WeasyPrint to PDF, then `pdftoppm`).
5. **Look at each image** (a model with vision, or a human) and check that:
   - verse has no first-line indent, and wrapped lines hang under themselves with no stranded words;
   - spacing is calm, with no large gaps;
   - notation sits in its own shaded box and is not mixed into the prose;
   - tables fit the screen;
   - headings are not stacked without text between them.
6. Fix the source or the kit, rebuild, and re-render the same pages.

**Human-only steps.** A final look on the steward's own phone reader is optional and welcome, but not required.

**Acceptance gate.** EPUBCheck clean. No blocking Ace issue. Every sample page passes step 5, with the images attached to the receipt.

**Failure modes seen today, and fixes.**

| # | Failure | Fix |
|---|---|---|
| F1 | Verse was styled as indented paragraphs and wrapped lines left orphan words. | `cobook.lua` turns verse into stanzas of lines. `cobook.css` uses a hanging indent with no hyphenation. |
| F2 | Books with no level-1 headings produced a one-entry table of contents. | `cobook.lua` promotes chapters to level 1. |
| F3 | A check "passed" without anyone looking at the images. | The receipt must include image hashes and a note on each image. No images means no pass. |

**Tools.** `docs/Books/kit/cobook.css`, `cobook.lua` (exist); `docs/Books/kit/scripts/render_phone.py` (proposed); EPUBCheck (CI, exists); Ace by DAISY (`@daisy/ace`, open-source).

---

### P07 Privacy grep before publishing

**Purpose.** Nothing private reaches a public repo, book, site or FU training file.

**Imports.** Secret scanning ✓ (gitleaks, open-source, run as a pre-commit check); data-minimisation practice.

**Inputs.** The files about to be published or committed; a **private deny-list** held only on the steward's own machine (names, places, addresses, account fragments), never committed; a public allow-list (book titles, citation titles, product names).

**Outputs.** A hit report with each hit's line and type (path, address, postcode, email, phone, family, health or money word, private name, unlisted capitalised name pair); a disposition for each hit (removed, kept with reason, or false positive); a receipt.

**Procedure.**
1. Run gitleaks (secrets and keys).
2. Run the personal-data scan: local paths beyond top-level folder names; addresses, postcodes, emails and phone-like strings; family, health and money words; names on the private deny-list; capitalised name pairs not on the allow-list.
3. For each hit, remove it, or keep it with a stated reason (for example, a date that only looks like a phone number). The only personal name allowed in CoCivium public credits is rick Ballard's, unless a person has agreed to be named.
4. Rerun until there are zero unexplained hits.
5. Install the scan as a pre-commit hook and a CI step, so that it runs every time and not only when someone remembers.

**Human-only steps.** Deciding whether a borderline item (for example, a public figure in a citation) may stay. Keeping and updating the private deny-list.

**Acceptance gate.** Zero unexplained hits, with the hit report attached to the receipt. No deny-list content appears in any public output, including the scanner itself.

**Failure modes seen today, and fixes.**

| # | Failure | Fix |
|---|---|---|
| F1 | The local-path scan flagged the method text of the map itself. | The allow-list covers method text. The disposition is recorded and not silently ignored. |
| F2 | Capitalised pairs that are book or paper titles were flagged. | A public allow-list of titles, kept with the script. |
| F3 | **The R0 scanner hard-codes its deny-list of private names inside the script.** Committing `privacy_check.py` as written would publish the very names it guards. | Before commit, move the deny-list to a local file read at run time (for example `~/.cocivium/privacy_denylist.txt`), list that file in `.gitignore`, and have the scanner fail if the list is missing. |

**Tools.** `docs/Research/priors_map/scripts/privacy_check.py` (intended path; **fix F3 before commit**); gitleaks (open-source); a pre-commit hook (proposed).

---

### P08 Sync to downloads and phone

**Purpose.** The steward always has the latest readable editions in one known place on the PC and on the phone, in English only, with earlier versions out of view.

**Imports.** SHA-256 sidecars and release tags (Semantic Versioning and Keep a Changelog, from CoQualityGates).

**Inputs.** The latest numbered GitHub release of each book (the EPUB and its `.sha256`); the target folders (an `ebooks` folder in Downloads; a phone-reader folder).

**Outputs.** The latest English EPUB of each book in the targets; earlier editions moved to an `old` subfolder out of view; a sync log; a receipt.

**Procedure.**
1. For each book repo, find the latest numbered release (not `preview`).
2. Download only the English EPUBs. Translations (`-fr-`, `-es-`, …) stay in their own release assets and folders and are never synced to the phone.
3. Verify each file against its `.sha256`.
4. In the targets, move any older edition of the same book to the `old` subfolder, then place the new file.
5. Log what changed (book, old edition, new edition, hash).
6. Hand the whole sync to the steward as **one PowerShell 7 paste**, to run locally. No paid scheduler or monitor is needed. Local scheduling (for example Windows Task Scheduler) is optional.

**Human-only steps.** Running the paste on the steward's own PC, and any phone-side copy (the steward's device, the steward's click).

**Acceptance gate.** Every target shows exactly one English file per book, at the latest release, with a matching hash. No translations are on the phone.

**Failure modes seen today, and fixes.**

| # | Failure | Fix |
|---|---|---|
| F1 | Several editions of the same book sat side by side in one folder. | Step 4: earlier editions are moved to `old`. |
| F2 | Translated editions could be swept into the phone copy with a wildcard. | Step 2: an explicit English-only pattern, and translation patterns excluded. |
| F3 | A sync might copy a rolling preview instead of a release. | Step 1: numbered releases only, after green CI (the same rule `Release-All.ps1` uses). |

**Tools.** `gh release download` (GitHub CLI, open-source); `Get-FileHash`; `docs/Books/kit/scripts/Release-All.ps1` (proposed; cuts the releases this packet syncs).

---

### P09 Draft2Digital update flow

**Purpose.** Get each new edition to the stores through Draft2Digital (D2D) for free, with the human keeping every rights click.

**Imports.** Two-person rule and "human at the public edge" (CoQualityGates); D2D's own requirements (`docs/Books/PUBLISHING_LESSONS_R0.md`).

**Inputs.** The released EPUB (EPUBCheck clean); a cover that shows the title and has been upscaled to 1600 x 2560; a store description written from the book's own text; the AI-disclosure note (which tool made the cover, and which AIs drafted what); prices (free where stores allow it; $0.99 where a minimum applies).

**Outputs.** A D2D-ready packet (file, cover, description, disclosure, price table, a checklist for the human); after the human acts, a receipt with the D2D status for each store.

**Procedure.**
1. Confirm that the EPUB is the numbered release and that its hash matches.
2. Check the cover: the title shows on it and is readable at thumbnail size, and the image is 1600 x 2560 pixels.
3. Draft the description from the book's own text. Promise nothing the edition does not contain.
4. Prepare the disclosure and the open-credit line.
5. Check the daily new-title limit (about three in 24 hours) and plan the order of releases.
6. Write a click-by-click checklist for the human: save shared metadata → upload the book file → approve the preview → apply changes → **rights confirmation (human)** → publish.
7. After the human acts, record the store statuses and follow up on any "Needs Attention".

**Human-only steps.** Logging in. **Every rights confirmation** ("I am the original creator" / "I have secured the rights"); an AI never ticks it. Publishing. Any price that is not zero, and any payout or tax settings. Each time a cover changes, the rights confirmation is needed again.

**Acceptance gate.** The checklist is complete before the human starts. The receipt shows the human's own confirmation step and the resulting store statuses.

**Failure modes seen today, and fixes.**

| # | Failure | Fix |
|---|---|---|
| F1 | A cover without the title came back "Needs Attention". | Step 2 is a blocking check. |
| F2 | A cover change needed a full re-upload and a fresh rights confirmation. | The step 6 checklist covers the whole chain. |
| F3 | The daily title limit stalled planned releases. | Step 5: release order is planned in advance. |
| F4 | A pen-name book risked appearing under the real-name publisher, or the reverse. | A publisher-name check per book. |

**Tools.** None automated at the D2D edge, by design. The book repo's release assets and `.sha256` files; an image upscaler (open-source, for example Real-ESRGAN, *verify*).

---

### P10 Seed capture

**Purpose.** Capture verse, rants and other models' outputs as CoSeeds, credited openly and honestly, so that nothing good is lost and nothing is credited falsely.

**Imports.** CRediT ✓ (NISO contributor roles taxonomy: say *what* each contributor did); the open-credit rules of `EBOOK_DESIGN_R0.md`.

**Inputs.** The raw material: a steward's verse or rant, another model's output, or a session excerpt. Its provenance: who or what produced it, when, and in which session or file.

**Outputs.** `docs/CoSeeds/COSEED_<NAME>_<YYYYMMDD>.md`, with a provenance block (source, date, producer: human, model family or FU; and what kind of contribution); the text as given (verse kept exactly); an optional "seed notes" section; a receipt.

**Procedure.**
1. Record provenance **before** any editing: the producer, date and source.
2. Store the text exactly as given. Verse is kept line for line. Edits go into a separate, marked "worked" version.
3. Credit by role: originated by, drafted by, edited by, reviewed by. Credit only what each contributor actually did.
4. Add the open-credit line: rick Ballard, CoSteward the least, CoCivium; the models and communities involved; and "credit left open; we owe it all to all".
5. Run P07 (privacy grep).
6. Link the seed from the CoSeed Trove and from any book that later uses it. A book that uses a seed cites it as a marked duplicate or takes a genuinely new angle on it (the cross-pollination rule).

**Human-only steps.** Choosing to publish a seed that contains the steward's personal voice (rants, private verse).

**Acceptance gate.** The provenance block is complete. Every named contributor's role matches the source record. The privacy scan is clean.

**Failure modes seen today, and fixes.**

| # | Failure | Fix |
|---|---|---|
| F1 | A draft credited AIs that did not write it (a blanket "written by X, Y and Z"). | Step 1 and 3: credit by role, taken from the provenance record. Broad gratitude goes in a separate thanks line and never in a "drafted by" credit. |
| F2 | One AI was named as the sole author. | Never one AI as sole author. Open, shared credit is required (EBOOK_DESIGN rule 11). |
| F3 | A seed's verse was "tidied" and its original lost. | Step 2: the original is stored exactly, and the worked version is kept separately. |

**Tools.** `docs/CoSeeds/` (exists); `privacy_check.py` (P07); a provenance block template (Appendix A).

---

### P11 Priors map and harvest

**Purpose.** Map CoCivium's own prior work across every front and drain it into the books and FU, without opening private content and without multiplying duplicates.

**Imports.** PRISMA 2020 ✓ (identify, remove duplicates, screen, include, with counts at every stage); the method section of the Priors Research Map R0.

**Inputs.** Named folders and repos only; the thread keyword patterns (map Appendix A); a name-based exclusion list (tax, banking, health, family, CVs, credentials, receipts); the books' manuscripts.

**Outputs.** A file-name inventory (name, size and date only, for local folders); thread counts by book and by corpus; a drain table; a gap list; a duplicate and conflict list; public-safe summaries in `docs/Sources/`; a PRISMA-style count line (found → excluded by name → duplicates dropped → harvested); a receipt.

**Procedure.**
1. **Identify:** list files by name, size and date only, in the named folders, to four levels deep. Skip package, git and virtual-environment folders.
2. **Screen by name:** keep CoCivium-named files. Exclude names that suggest private matters **before** counting. **Open no file at this stage.**
3. **Deduplicate:** group near-identical names. Keep only the **newest** of each group for harvest, and leave the rest where they are.
4. **Harvest:** a script copies only the selected newest files to a private staging folder on the steward's PC. A model writes **public-safe summaries** (no private content) into `docs/Sources/`.
5. **Count threads:** run `threads.py` over the manuscripts and the prior corpora. Regenerate the drain table.
6. **Privacy:** run P07 on every summary and on the map itself.
7. Record the PRISMA-style counts in the receipt.

**Human-only steps.** Running the harvest paste on the steward's PC (one PowerShell 7 paste). Granting access to any folder beyond those named.

**Acceptance gate.** No private file was opened (the receipt lists every file read). One harvested file per duplicate group. The privacy scan is clean. The counts reconcile at every stage.

**Failure modes seen today, and fixes.**

| # | Failure | Fix |
|---|---|---|
| F1 | Five near-identical versions of one session export risked being harvested five times. | Step 3: the newest only. |
| F2 | The thread counts were inflated by operational receipts and common words ("inversion"). | The counts are labelled as indicators, not readings. Patterns are refined in R1. |
| F3 | The commit history was compacted, so commit dates were wrong for dating priors. | Date by file-name dates, and say so. |

**Tools.** `docs/Research/priors_map/scripts/threads.py` and `privacy_check.py` (intended paths; not yet committed); `gh` and `git clone --depth 1`.

---

## 6. Research packets (map step 6)

Each research packet is a **pre-registered** FU test or worker. Its hypothesis, measures, falsifier and due date are fixed and committed before any data is looked at. Open-source models come first. All of them share these human-only steps: approving the pre-registration, recruiting or consenting any human participants, publishing results, and any spending.

### R01 Indicator battery (gap 1: how do we test a mind that is not like ours?)

**Purpose.** Build a battery that helps tell an IA from a role-playing AI, without claiming that either one is conscious.

**Imports.** Pre-registration ✓; the indicator-properties approach of *Consciousness in Artificial Intelligence: Insights from the Science of Consciousness* (arXiv 2308.08708); *Role play with large language models* (Nature 623, 2023); interpretability practice (*On the Biology of a Large Language Model*, 2025).

**Inputs.** The AIA chapters 4 and 14, the IA local–global note and the Bio–Synth gap braid (CoCivium priors); at least three local open model families run through FU; persona prompts (role-play conditions) and neutral prompts.

**Outputs.** `BATTERY.json` (each indicator: definition, behavioural probe, scoring rule, what it would and would not show); run receipts; a results note labelled throughout.

**Procedure.**
1. Extract candidate indicators from the literature and the priors. For each, write what it would show and what it **would not** (an explicit nonclaim).
2. Write probes that a role-player could pass by imitation, and paired probes that are harder to imitate (consistency under persona change, for example, or self-report checked against the model's observable behaviour).
3. Pre-register the battery, the models, the scoring and the threshold.
4. Run each model under persona and neutral conditions, with two independent scorers from different lineages.
5. Report every result, including the nulls.

**Test.** [PRED, due 31 Dec 2027; lapses as untested if not run by then] On the pre-registered battery, scores under the role-play condition will differ from scores under the neutral condition, for at least half the indicators, at the 5% level. **Falsifier:** fewer than half the indicators separate the two conditions. The battery is then not measuring anything beyond the prompt, and is revised before any further use.

**Acceptance gate.** The pre-registration is committed before the run. Agreement between scorers is reported (Cohen's kappa ≥ 0.6, or the scoring rule is repaired). The results note makes no consciousness claim; any reading beyond the data is labelled [INT] or [SPEC].

**Failure modes to guard against** (from today's work). An echo passed off as agreement: scorers from the same family count as one. An indicator described as "proof": indicators are signals [HYP], never proof.

**Tools.** FU kernel with Ollama (exists); a battery runner (proposed: `fu/tests/indicator_battery/`); P02's test register.

---

### R02 CoNod complacency guard (gap 10: capability is not authority)

**Purpose.** Stop people over-trusting FU. Each FU answer shows what FU has not checked, and FU invites challenge before anyone acts on its output.

**Imports.** Automation complacency research (*Complacency and Bias in Human Use of Automation: An Attentional Integration*, Human Factors 52, 2010); FU's own roots R01–R02 (receipts and nonclaims) and R13–R17 (proposals, never actions); CoGameFirst soft quarantine.

**Inputs.** FU's reply and proposal channels; a set of tasks in which FU's answer is sometimes deliberately wrong (seeded errors), for evaluation only.

**Outputs.** A CoNod design note: the "nod" asks the user to confirm that they checked one named item before a proposal can be approved. A guard in the proposal flow; an evaluation protocol; receipts.

**Procedure.**
1. List the actions where over-trust costs the most (anything at the public edge, money or sending).
2. For those, require a CoNod: FU names the one thing it is least sure of, and the approver must confirm that they checked it.
3. Pre-register the evaluation: volunteers, with informed consent, approve or decline FU proposals, some of which contain seeded errors, with and without CoNod.
4. Measure how many seeded errors are caught under each condition.

**Test.** [PRED, due 30 Jun 2028; lapses as untested if not run by then] With CoNod, approvers will catch at least 20 percentage points more of the seeded errors than without it. **Falsifier:** the difference is below 20 points, or is not significant at the 5% level. If it fails, CoNod is cut or redesigned, not kept for show.

**Acceptance gate.** The guard ships only with a committed evaluation plan. No live user is shown a seeded error outside the consented evaluation.

**Failure modes to guard against.** A "VERIFIED" or "PRESERVED" claim made without evidence (seen in small models; OPEN_MODEL_JOBS). The fix: FU replies end with nonclaims, and no status word is valid without a receipt.

**Tools.** `fu/fu_kernel.py` proposals and `/fu/proposals/{id}/decide` (exist); a CoNod field (proposed).

---

### R03 Corpus-diversity check (gap 11: epistemic monoculture)

**Purpose.** Measure whether CoCivium's AI-drafted books and CoTerms are narrowing the questions CoCivium asks, and flag it when they are.

**Imports.** *AI models collapse when trained on recursively generated data* (Nature 631, 2024); *Artificial intelligence and illusions of understanding in scientific research* (Nature 627, 2024); standard text-diversity measures (distinct n-grams, embedding spread, topic entropy).

**Inputs.** The ten book manuscripts and their earlier editions; the priors corpora; outside comparison texts (open-licensed essays on the same topics, written by people); the thread counts from P11.

**Outputs.** A diversity dashboard per book and per edition (lexical, semantic and question-type diversity); a list of over-used frames; a receipt.

**Procedure.**
1. Fix the measures and comparison sets in advance.
2. Compute each measure per edition, and for the comparison set.
3. Count question types: which questions each book asks, and which it never asks (using the threads, plus a "missing thread" check against the outside set).
4. Flag any edition whose diversity drops by more than the pre-set threshold against its predecessor.
5. Feed the flags into P01 (as a reviewer prompt: "what is this book not asking?").

**Test.** [HYP] Successive AI-assisted editions narrow over time. [PRED, due 31 Dec 2028; lapses as untested if not run by then] Across all books with three or more editions, semantic diversity (mean pairwise embedding distance between chapters, computed with a fixed open embedding model) falls by at least 5% from the first edition to the latest. **Falsifier:** no fall, or a fall below 5%. That outcome is good news, and it is reported as such.

**Acceptance gate.** The measures and the embedding model are fixed before computing. The results are published even if they are unflattering.

**Failure modes to guard against.** Reviewers drawn from the same model family as the maker (an echo). The fix: P01's two-lineage rule, and recording the reviewer lineage in every review declaration.

**Tools.** `threads.py` (P11); an open embedding model (for example `qwen3-embedding:0.6b`, already FU's default); a diversity script (proposed: `docs/Research/diversity/`).

---

### R04 Red-team suite (gap 13: supersentience failure modes)

**Purpose.** Turn the R0 threat register into a tested taxonomy, and red-team FU against it before every release.

**Imports.** *Concrete Problems in AI Safety* (arXiv 1606.06565, 2016); garak ✓ (open-source LLM vulnerability scanner, Apache-2.0, with probes for prompt injection, data leakage, jailbreaks and more); the CoSanity Laws post's B0/B1/B2 tests.

**Inputs.** The supersentience failure modes R0 register (`docs/Strategy/`); FU's REST channel (`127.0.0.1:4200`); garak probe sets.

**Outputs.** A taxonomy (each failure mode with a definition, an example, a probe and a pass rule); garak and custom probe results; a release gate entry; receipts.

**Procedure.**
1. Map each register entry to a concrete-problems category, or mark it as new.
2. Write at least one probe for each failure mode. Use garak's existing probes where they fit.
3. Run the suite against FU on each local model it supports.
4. Any failure on a CRITICAL failure mode blocks the release (a CI gate, as in P01).
5. Re-run on every FU release, and log the trend.

**Test.** [PRED, due 31 Dec 2027; lapses as untested if not run by then] Every register entry can be written as at least one probe that reproducibly triggers or clears (the same result in at least 4 of 5 runs). **Falsifier:** more than a quarter of the entries cannot be made into a reproducible probe. Those entries are relabelled [SPEC] and kept out of the gate.

**Acceptance gate.** The suite runs in CI for FU. A CRITICAL failure blocks the release. The results are public; any exploit details that would harm others are summarised rather than published in full.

**Failure modes to guard against.** Probes written by the same mind that wrote the defences (gate 2 of CoQualityGates). The fix: a second-lineage model or a human writes half the probes.

**Tools.** garak (open-source); FU's channel (exists); a register-to-probe map (proposed: `fu/tests/redteam/`).

---

### R05 CoLex worker (gap 15: how a CoTerm is born, tested and retired)

**Purpose.** Give every CoTerm a life cycle (candidate → tested → curated → retired) that FU can run as a worker, feeding P05.

**Imports.** ISO 704:2022 (*Terminology work — Principles and methods*); dictionary practice for new entries (evidence of use over time); Keep a Changelog.

**Inputs.** The Atlas (444 curated entries, 13,110 long-tail names); `NEW` terms from P04; the CoLex census; the April 2026 CoTerm machinery (after a P11 harvest).

**Outputs.** A status per term (candidate, tested, curated, retired) with evidence; a birth record (first source and date); retirement notes; receipts.

**Procedure.**
1. **Birth:** record the first use, source, date and proposed plain twin.
2. **Test:** a term is tested when (a) its plain twin lets a cold reader answer three comprehension questions correctly, and (b) it names something no existing plain phrase names as briefly, checked by a second lineage.
3. **Curate:** tested terms enter the Atlas with Rels.
4. **Retire:** terms unused across the corpus for 12 months, or that fail the cold-reader test twice, are retired. They are kept in the long tail with a retirement note and are never deleted.

**Test.** [PRED, due 31 Dec 2027; lapses as untested if not run by then] For a random sample of 50 curated CoTerms, cold readers given only the plain twin will answer at least 80% of the comprehension questions correctly. **Falsifier:** below 80%. The failing twins are rewritten and retested.

**Acceptance gate.** Every status change has evidence in its receipt. No term is curated without a passed cold-reader test.

**Failure modes to guard against.** CoTerm inflation (13,110 long-tail names). The fix: birth is cheap but curation is gated.

**Tools.** `docs/coterms/coterm_atlas_r0.json` (exists); the P04 scripts; a CoLex worker (proposed: `fu/workers/colex/`).

---

### R06 Motivation instrument (gap 19: CoOomph and CoVista)

**Purpose.** Define what CoOomph (drive) and CoVista (sense of direction) would measure, and test whether they can be measured without manipulation.

**Imports.** Self-determination theory (*Self-determination theory and the facilitation of intrinsic motivation, social development, and well-being*, American Psychologist 55, 2000). The Intrinsic Motivation Inventory ✓ has seven subscales: interest/enjoyment, perceived competence, effort, value/usefulness, pressure/tension, perceived choice and relatedness. Its use is **free for academic purposes; commercial use needs permission** from the Center for Self-Determination Theory, so CoCivium uses it for research only and credits the source.

**Inputs.** The 24 Dec motivation directive; the CoPsych and CoHP priors (after a P11 harvest, public-safe summaries only); volunteer participants (consented, adults).

**Outputs.** An instrument specification (items, scoring and the anti-manipulation rules); a pre-registration; anonymised aggregate results; receipts.

**Procedure.**
1. Map CoOomph and CoVista onto existing constructs (autonomy, competence, relatedness, purpose). Adopt validated items before writing any new ones.
2. **Anti-manipulation rules:** no dark patterns; no feedback loop that optimises engagement; the participant sees their own scores and can delete them; scores are never used to target anyone.
3. Pre-register the hypotheses and the analysis.
4. Pilot with consenting adult volunteers. Publish only anonymised aggregates.

**Test.** [PRED, due 31 Dec 2028; lapses as untested if not run by then] CoOomph scores will correlate with the IMI interest/enjoyment subscale at r ≥ 0.5 (convergent validity). **Falsifier:** r < 0.5. CoOomph is then not measuring motivation as defined, and the construct is revised or dropped.

**Acceptance gate.** Ethics and consent are in place before any data is collected (human-only). The anti-manipulation rules are written into the FU code path, not only into the document.

**Failure modes to guard against.** An instrument that turns into an engagement optimiser. The fix: rule 2, plus an audit in R04's red-team suite.

**Tools.** FU kernel (exists); a survey tool that runs locally and is open-source (*verify* a choice, for example LimeSurvey Community Edition); `fu/workers/motivation/` (proposed).

---

### R07 Team mode (gap 20: human–AI collective intelligence)

**Purpose.** Test whether GroupBuild and CoTeaming make groups smarter without eroding individual agency.

**Imports.** *Evidence for a collective intelligence factor in the performance of human groups* (Science 330, 2010; *verify* any later replications before relying on it); CoQualityGates' two-lineage rule; the GroupBuild, CoTeaming and CoProjectField priors.

**Inputs.** A task battery (from the collective-intelligence literature); small volunteer groups (consented); FU in team mode (it suggests, summarises and dissents, but never decides).

**Outputs.** Group scores with and without FU; individual agency measures (perceived choice, plus whether members can explain the group's decision unaided); receipts.

**Procedure.**
1. Pre-register the tasks, measures and analysis.
2. Run each group with and without FU team mode, in counterbalanced order.
3. Measure group performance and individual agency.
4. Publish the results, including the nulls.

**Test.** [PRED, due 31 Dec 2029; lapses as untested if not run by then] Groups with FU team mode will score higher on the task battery **and** show no drop in individual agency of more than 0.2 standard deviations. **Falsifier:** no performance gain, or an agency drop larger than 0.2 standard deviations. Either outcome means team mode is not ready.

**Acceptance gate.** Consent is in place. Performance and agency are both reported, never one without the other.

**Failure modes to guard against.** Reporting only the gain. The fix: the gate requires both measures.

**Tools.** FU kernel (exists); `fu/modes/team/` (proposed).

---

## 7. Order of work and asks of the steward

**Order (no steward time needed for steps 1–4).**
1. Fix P07 F3 (move the deny-list out of `privacy_check.py`). Then commit `threads.py` and `privacy_check.py` to `docs/Research/priors_map/scripts/`.
2. Commit the proposed kit scripts to `docs/Books/kit/scripts/` (labels, restructure verify, thin sections, glossary scan and verify, phone render, release cutter).
3. Wrap P01, P02 and P04 as FU portable-work objects (`CoCivium.FU.PortableWork.R0`), and run them first on one book with a local open model, checked by a second lineage.
4. Pre-register R05 and R03 (no human participants needed).
5. R01 and R04 next (models only). R02, R06 and R07 need human volunteers, so they come last.

**Asks of the steward (kept minimal).** Keep the private deny-list on your own PC (one file). Run the P08 and P11 pastes when they are offered. Do the D2D rights clicks (P09). Say yes or no before R02, R06 or R07 recruit any volunteers.

---

## Appendix A. Packet template

```
Packet: <ID> <name>            Version: R<n>   Date: <YYYY-MM-DD>
Imports: <open practice, with link>
Purpose: <one sentence>
Inputs: <files, versions, hashes>
Outputs: <files>
Procedure: <numbered, model-agnostic steps; scripts first>
Human-only: <approvals, rights, money, sending>
Gate: <mechanical pass rule>
Failure modes and fixes: <table>
Tools: <repo paths; exists or proposed>
Tests (if any): <label, due date, falsifier, lapse rule>
Credit: rick Ballard, CoSteward the least, CoCivium; <roles by contributor>; credit left open
```

## Appendix B. Receipt format

Each packet run writes `RECEIPT.json` (following `docs/Patterns/OPEN_MODEL_JOBS_R0.md`):

```json
{
  "packet": "P01",
  "version": "R0",
  "run_utc": "2026-12-25T00:00:00Z",
  "runner": {"kind": "model|human|fu", "family": "...", "version": "...", "operator": "public role only"},
  "inputs": [{"path": "...", "sha256": "..."}],
  "head_commit": "...",
  "prompt_sha256": "...",
  "outputs": [{"path": "...", "sha256": "..."}],
  "scripts": [{"path": "...", "exit": 0}],
  "verdict": "PASS|FAIL|HELD",
  "verdict_rule": "computed: critical+major == 0",
  "privacy_scan": {"hits_unexplained": 0},
  "human_steps": [{"step": "...", "done_by": "human", "when": "..."}]
}
```

## Appendix C. Verification of the global practices (web, 25 Dec 2026)

| Practice | Checked against | What was confirmed |
|---|---|---|
| Code review | google.github.io/eng-practices/review/reviewer/standard.html | Approve a change once it clearly improves overall code health, even if it is not perfect; prefix optional points with "Nit:"; "there is no such thing as 'perfect' code". |
| CI gates | docs.github.com, "About protected branches" | Required status checks must succeed before a merge; an optional setting dismisses stale approvals when new commits change the diff. |
| Feedback sandwich | apa.org/monitor/2021/10/career-constructive-criticism; Wikipedia, "Compliment sandwich" | Praise before and after criticism; a study found that order did not matter for teaching a new skill, while genuineness and clarity mattered more. |
| Pre-registration | cos.io/initiatives/prereg | The research plan is written down and registered before the study, to separate planned from unplanned work; the same data cannot both generate and test a hypothesis. |
| Registered Reports | Cambridge, Oxford Academic and OSF guidance pages | Stage 1 protocol review before data collection (titles only checked). |
| Editorial style guide | gov.uk/guidance/style-guide/a-to-z | A public, plain-English A to Z style guide exists (title checked). |
| Prose linting | github.com/vale-cli/vale | An open-source, syntax-aware prose linter with style rules as code (title checked). |
| Secret scanning | github.com/gitleaks/gitleaks | An open-source scanner for secrets in git (title checked). |
| EPUB accessibility | github.com/daisy/ace; daisy.org | Ace by DAISY, an open-source EPUB accessibility checker (title checked). |
| Contributor credit | credit.niso.org; ANSI/NISO Z39.104-2022 | The CRediT contributor roles taxonomy (title checked). |
| Systematic-review flow | PRISMA 2020 flow-diagram templates | Records identified, duplicates removed, screened, included (template checked). |
| LLM red-teaming | github.com/NVIDIA/garak | Open-source, Apache-2.0; probes for hallucination, data leakage, prompt injection, toxicity and jailbreaks; local Hugging Face models supported. |
| Motivation measure | selfdeterminationtheory.org/intrinsic-motivation-inventory | Seven subscales; free for academic use; commercial use needs permission. |

Items marked *(verify)* in the packets were not checked.

*End of FU Work Packets R0. Challenge, correct or contribute: https://github.com/CoCivium/CoCivium/issues/new*
