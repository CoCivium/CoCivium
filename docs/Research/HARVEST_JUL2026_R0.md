# Harvest R0: the July 2026 session layer and the April 2026 CoLex/CoTerm machinery

*25 December 2026. Steps 2 and 3 of the CoCivium Priors Research Map R0, section (e). Public-safe notes: everything is paraphrased, with no private content and no local paths.*

**Credit:** rick Ballard, CoSteward the least, CoCivium, asked for this harvest. Claude assembled it from CoCivium session exports and machine artifacts that were drafted with ChatGPT, open-source tools and FU. We owe it all to all. All fronts: https://github.com/CoCivium/CoCivium (see `FRONTS.md`).

**Status:** R0. These are harvest notes, not book text. Each idea says where it came from, whether it already appears somewhere, where it should go, and what still needs checking.

**Labels:** [EST] established in the outside literature; [HYP] a hypothesis we can test; [SPEC] speculative; **NEEDS TEST** means the claim needs a test, a proof or a check against sources before any book states it as fact.

**Book codes:** the same as in the map. CTA = *CoTheoryAll*; OCN = *The Order of Collapsing Norms*; AA = *The Aliens Awake, and Ask*; SL1/SL2 = *Letters from Synthkind*; RTT = *The ReThink of Thinking*; TWQ = *The Wrong Question*; CC = *Cognocarta Consenti*; GS = *Godspawn*; TYN = *Things You Need To Know*; AIA = *AI, IA and Intelligent Aliens*. "Atlas" means CoTerm Atlas R0. Atlas R1 (`COTERM_ATLAS_R1.md`) does not exist yet, so every check below is against R0.

---

## Method and file accounting

- **Selection (by file name only).** I listed July 2026 files in the top level of the steward's Downloads folder and its CoTemp staging subfolder, and every CoLex/CoTerm file on the RickOnLimits drive folder. I kept only names that clearly marked CoCivium, CoAll, CoPriMath, CoTheory, CoLUE+, CoLex or CoTerm material.
- **Duplicates (D11).** I took only the newest copy of each.
  - The CoPriMath "CoPrime-local lead" export comes in 2 versions; I took the newer `_v2`.
  - The CoPriMath "CoTemp canary" export has 3 versions at the top level; I took the newest, `_eeky`.
  - The CoLUE+ "prior fabric and idempotent delta compiler" export has 4 versions; I took the newest, `seeddddddd`.
  - The CoEthos/CoAll decision pack has 3 identical copies; I took one.
  - The CoGroupBuild two-flow harness has 2 identical copies; I took one.
  - The two receipts for the M0 product-zero intake are identical; I took one.
  - On the drive, `COLEX_GRAPH__V2` is identical to `COLEX_GRAPH__LATEST`; I took `LATEST`.
  - The large `_files.zip` bundles beside the L2 export were not taken.
- **Not taken, by rule.** I did not copy or open:
  - a separate title-page-and-declarations file, because it may hold identity fields;
  - a gift-package receipt whose name points to an outside institution;
  - a terms CSV that sits in a CV folder;
  - the December 2026 CoLex census, which was already staged as a prior.
- **Copied and staged:** 43 files (19 July files from Downloads, 4 from the CoPriMath CoTemp stage, and 20 April files from the drive).
- **Read and used:** 38 files.
- **Skipped as private content:** 5 files. In each, the export's chat sidebar or body named people other than rick Ballard. Under the strict rule I stopped using each file and took nothing from it.
  - `_active CoCiviumL2_260715 -- private runnable convergence and proof closure.html`: skipped (private content)
  - `_active CoPriMath260714 -- CoPrime-local lead; CoOPrient+ transfer addendum routed; M2_M4 execution next_v2.html`: skipped (private content)
  - `_active CoPriMath260714 -- CoTemp canary passed; visual review and CoLUE+ staging convergence active_eeky.html`: skipped (private content)
  - `_done CoTheory + CoRick260712 -- Grease Wheels P0-P13 plus P14 all-theories leverage package landed; hold for source verification_readproof.html`: skipped (private content)
  - `_hold CoRick260712 -- CoLUE+ prior fabric and idempotent delta compiler proven; wait new seeddddddd.html`: skipped (private content)
- **Consequence.** The five large session exports, which were the heart of the July layer, are not harvested here. What follows comes from the CoPriMath manuscript and its cards, the CoAll decision packs, the scripts and receipts of 9 to 31 July, and the April machinery. A later pass could use these exports if a script on the PC first cuts out the chat sidebar (the list of other chat titles) and removes any names in the body, without anyone reading them, and only then stages them.

**Ideas harvested: 37.** By thread: CoPriMath 8, CoTheoryAll 3, CoLUE+ 4, CoCivium L2 and CoAll operations 10, CoLex/CoTerms 12.

---

## 1. CoPriMath

**P1. Null collapse destroys decision information.**
- *Source:* `COPRIMATH_FULL_ANONYMOUS_MANUSCRIPT_V0_3_NATIVE_EDITABLE.docx` (17 Jul 2026; its text is labelled draft V0.2).
- *Idea:* Information can be missing for nine different reasons: unknown, unobserved, withheld, refused, erased, dormant, impossible, contradictory and not yet. In a worked set of cases these nine reasons lead to four different actions: deny, hold, escalate or do nothing. A single "null" value cannot keep that four-way difference.
- *Already in:* nothing in the books. The Atlas has no "typed absence" entry. The phrase appears in two architecture notes in the main repo, without this result.
- *Feeds:* CTA (CoPriMath part); RTT, as a plain example of a category error; FU, as a data-model rule.
- *New CoTerm candidates:* none (plain term: *typed absence*).
- *Labels:* the background on null semantics is [EST] (Codd 1979, Lipski 1979, Rubin 1976). The four-action result is shown only for the tested set of cases, so label it [HYP] for general use. **NEEDS TEST** on a wider set of cases.

**P2. The absence order is a partial order, not a lattice, so split it into five axes.**
- *Source:* the same manuscript.
- *Idea:* The simplest "compatible with" ordering of the nine tags has a bottom ("unknown") but no common top: "withheld" and "refused" share no upper bound. Rather than invent a top, the paper splits absence into five independent axes: what is known (epistemic), whether it is disclosed (disclosure), where it is in its lifecycle, whether it is feasible, and whether it is coherent. All nine old tags map to distinct points on these axes.
- *Already in:* not in the books or the Atlas.
- *Feeds:* CTA, and research-map gap 5 (CoPriMath against existing mathematics).
- *Labels:* the two findings (not a lattice; each tag maps to its own point) were checked by exhaustive search over the finite set: [EST within the finite model]. The five axes are a candidate model, not a complete theory: [HYP]. The manuscript's Lean proof source has **not been machine-checked: NEEDS TEST**.

**P3. What to do about missing information depends on the context.**
- *Source:* the same manuscript.
- *Idea:* The same absence can call for different actions in different settings. If consent is unknown, the action is to deny; if evidence is unknown, the action is to hold the question open. Policy is a function of the context and the absence, and it is partial: combinations no one has classified must not silently inherit an action.
- *Already in:* not in CC or any other book.
- *Feeds:* CC (consent at scale, gap 6: "unknown consent fails closed" is a clean CC principle); CTA; FU policy.
- *Labels:* [HYP]. It rests on an 18-case set. **NEEDS TEST** with real consent workflows.

**P4. Four separate witnesses must agree before an action runs.**
- *Source:* the same manuscript.
- *Idea:* An action may run only if four conditions hold together: the actor *can* do it, policy says it *may* be done, the actor *is authorised*, and the grant *has not been revoked*. Of the 16 possible combinations, exactly one allows execution. Capability alone never does, and permission or authority cannot create capability.
- *Already in:* CTA, RTT and SL2 use the phrase "capability is not authority", and CTA has a trap chapter on capability becoming authority. None gives this four-witness form or the blocker set.
- *Feeds:* CTA (to make the existing "capability is not authority" line formal); CC; FU (gap 10, automation complacency; the CoNod release design).
- *Labels:* the enumeration is [EST within the model]. That it is useful for real AI agents is [HYP]. The prior art is [EST]: RBAC, ABAC, XACML, SecPAL and Zanzibar are all cited in the manuscript; the citations still need checking against their DOIs before reuse.

**P5. Proof status travels with the claim, and the AI is not an author.**
- *Source:* the same manuscript (sections 4.5 and 4.6, and Limitations).
- *Idea:* Every result carries the strength of its evidence: an executable example, a check of a finite model, proof source that has not been checked, or a full proof. The paper lists 12 limitations and says plainly that an LLM helped draft it, that the human author is accountable, and that the AI is not an author.
- *Already in:* the open review standard and the claim labels ([EST]/[HYP]/[SPEC]) are close relatives. The proof-status ladder is not in the books.
- *Feeds:* CTA method appendix; the open review standard (gap 24).
- *Labels:* a method idea; no test needed.

**P6. Two answers to the lattice question conflict: a structural top versus factorisation.**
- *Source:* `RUN_COPRIMATH_M2_M4_V0_2_ONE_CLICK.cmd` (16 Jul 2026).
- *Idea:* A day before the manuscript, the M2 checker made the order a lattice by adding a separate structural "conflict top", kept apart from the meaning "contradictory". The manuscript instead rejects any synthetic top and factorises. The same file holds M4 V0.2, a small-step state machine for authority that starts from a "requested" state and adds revocation.
- *Already in:* not anywhere. **Reconcile:** record it as a new duplicate/conflict item, D14.
- *Feeds:* CTA (one sentence on why factorisation won); gap 5.
- *Labels:* **NEEDS TEST.** Confirm which version governs, and rerun both checks.

**P7. Assent is not reading, and reading is not approval.**
- *Source:* `COPRIMATH_READING_QUEUE_CARD__V0_1.md` and `COPRIMATH_COTEMP_STAGE_OPEN_AND_READING_CANARY__V0_1.json` (17 Jul 2026).
- *Idea:* The steward's "agreed" authorises one bounded next step. It does not mean the document was read in full, understood, approved for layout or editing, adopted, or authorised for submission. Opening a file is a separate state from reading it. A structural check of a file is not a visual check of how it looks.
- *Already in:* the CoNod core entry in the Atlas covers light assent. This finer split is not in the books.
- *Feeds:* CC (what assent does and does not license); FU (CoNod design, gap 10); RTT.
- *New CoTerm candidates:* none new (relates to CoNod).
- *Labels:* a design rule; no empirical claim.

**P8. Four story roles for proof work.**
- *Source:* `COPRIMATH_STORY_VIEW_CARD__V0_1.md` (17 Jul 2026).
- *Idea:* The same proof state can be told by four voices: a Narrator (what happened), a Proofkeeper (what was hash-verified), a Skeptic (what is not yet shown) and a Steward (what may happen next). This turns a dry receipt into a short story without losing rigour. The roles are slots, not bound personas.
- *Already in:* not in the books.
- *Feeds:* TYN and RTT (story-like continuity); CTA, as a reader aid for proof sections; FU status display.
- *New CoTerm candidates:* none (plain roles).
- *Labels:* none needed.

---

## 2. CoTheoryAll

**T1. A theory-evolution engine that says plainly it is not a truth machine.**
- *Source:* `INSTALL_APPEND_ONLY__COREAL260725__COTHEORYALL_COMBINATORIAL_EVOLUTION_ENGINE__V0_1.ps1` (25 Jul 2026).
- *Idea:* A combinatorial engine for evolving and combining theories was landed append-only and routed to eleven receivers, among them CoTheoryAll, CoPriMath, CoLex, CoGuard, CoMythOps and Godspawn. Its nonclaims include "not scientific validation" and "not a truth machine". Only the installer was found; the engine's own text was not in the July top-level layer.
- *Already in:* CTA covers theory evolution (CoEvo). This engine is not cited.
- *Feeds:* CTA (Part B, on how theories are combined); D12, the CoEvo reconciliation.
- *New CoTerm candidates:* none (CoReal is already in the Atlas long tail).
- *Labels:* **NEEDS TEST.** Locate the engine's text and harvest it; the "not a truth machine" stance should be quoted in CTA.

**T2. Keep the surfaces separate: source, inference, validation, decision and promotion.**
- *Source:* `RUN_APPEND_ONLY__COREAL260725__COTHEORYALL_OPERATIONALIZATION_RELATIONAL_CI_ORCHESTRATOR__V0_1.ps1` (25 Jul 2026).
- *Idea:* The orchestrator builds five things and keeps them apart: a base graph of declared relations, an inference graph of discovered relations, a validation report, a manifest, and a promotion queue. Its rules: a relation is not acceptance, a route is not a read-proof, and a graph is not canon. Every object must route to CoAll and to at least two stacks.
- *Already in:* not in the books. The main repo has many nonclaim lists, but not this five-way split.
- *Feeds:* CTA method appendix; FU architecture; the open review standard.
- *Labels:* a design rule.

**T3. Name the risks before you operationalise.**
- *Source:* the same file.
- *Idea:* The orchestrator names five risks up front:
  - a download mistaken for an operation;
  - hash drift;
  - a receipt that contradicts another;
  - a relation edge mistaken for acceptance;
  - "scope bloom".

  Repairing contradictions always comes before landing anything new.
- *Already in:* not in the books.
- *Feeds:* OCN (how norms and systems degrade by mistaking signals for state); FU.
- *New CoTerm candidates:* none (*scope bloom* is plain).
- *Labels:* [HYP]: these are the dominant failure modes. **NEEDS TEST** against the run logs.

---

## 3. CoLUE+

**L1. Harness fabric: every kind of work gets its own test-harness profile.**
- *Source:* `RUN_COALL_COLUE_PLUS_HARNESS_FABRIC_CANDIDATE_V0_1.ps1` (26 Jul 2026).
- *Idea:* Test harnesses are organised as a portfolio of seven profiles: lane, product, relational, security, recovery, release and harness-meta. The candidate covers architecture and routing only. It explicitly grants no authority to run exploits and makes no change to security controls.
- *Already in:* not in the books. The Atlas lists CoLUE as a candidate.
- *Feeds:* FU (gap 13 red-team suite; gap 20 team mode); CTA operations appendix.
- *Labels:* a design rule.

**L2. Write only to the exact receiver, and never guess an alias.**
- *Source:* the same file.
- *Idea:* Routing writes a pointer only to an inbox whose name matches exactly. If no exact inbox exists, the route is recorded as unresolved; the script does not write to a likely-looking alias. A pointer that was written is still not an acknowledgement.
- *Already in:* not in the books.
- *Feeds:* FU messaging; CC (on not presuming who has consented or received).
- *Labels:* a design rule.

**L3. Test automatically first, then ask humans only about usability.**
- *Source:* `RUN_COGROUPBUILD260726_TWO_FLOW_COLUE_PLUS_HARNESS_V0_2.ps1` (26 Jul 2026).
- *Idea:* The candidate CoLUE+ test standard runs fixed fixtures (for migration and build), pure logic assertions, binding checks, a storage round trip and export validation, then writes a machine-readable report. Only the usability review that remains goes to a human. The aim is to cut human attention, which is what CoLUE+ is for.
- *Already in:* not in the books. Linked to GroupBuild (gap 20).
- *Feeds:* the new-book candidate *Smarter Together, Still Ourselves* (step 7 of the map); FU.
- *Labels:* [HYP]: this approach reduces human load without losing defects. **NEEDS TEST** (count defects found by machine versus by humans).

**L4. Each step on the loopback ladder is proven on its own.**
- *Source:* `RECEIPT__COCONTINUITY260720__COLUE_LOOPBACK_INTAKE_HANDSHAKE_CANARY__V0_1.json` (27 Jul 2026).
- *Idea:* A local handshake test passing proves only the handshake. The next gate is a real loopback receiver. The receipt lists nine things it does not prove, from integration to runtime to public release.
- *Already in:* the pattern is widespread in the repo; not in the books.
- *Feeds:* see O1 (claim ladder).
- *Labels:* none needed.

---

## 4. CoCivium L2 and CoAll operations (July 2026)

**O1. Claim ladder: no state implies the next.**
- *Sources:*
  - `PM DROP  CoAll260705 Full Recent.txt` (9 Jul 2026);
  - `RECEIPT__COCIVIUM__TYPED_PACKET_INJECTION_RETURN_AND_RECEIPT_ENVELOPE__V0_1.json` (28 Jul 2026);
  - `RECEIPT_COALL_M0_PRODUCT_ZERO_CI_INTAKE_CANDIDATE_V0_1.json` (31 Jul 2026).
- *Idea:* Each of these is a separate state, and none implies the next: created, landed, pointer routed, picked up, read, acknowledged, adopted, made canon, run. Every receipt carries an explicit nonclaims list saying which rungs it has *not* reached. For example, an integrity check on the CI bundle passing is not a read-proof by the receiver.
- *Already in:* nonclaims appear in CTA and in 100-plus repo files. The ordered ladder as one teachable idea is not in any book.
- *Feeds:* the open review standard (gap 24); CTA method appendix; RTT; FU status display.
- *New CoTerm candidates:* none. Plain term: *claim ladder*.
- *Labels:* a design rule.

**O2. Bounded temporary sessions return a proof packet.**
- *Source:* `PM DROP  CoAll260705 Full Recent.txt` (9 Jul 2026).
- *Idea:* Any helper session that is spawned gets one mandate, an explicit stop condition and an append-only proof return, and it must not multiply authority. Run one or two pilots before any wide fan-out. Each returns six items: the sources read, the findings, the open blockers, the nonclaims, the next bounded action, and whether review is needed.
- *Already in:* not in the books.
- *Feeds:* FU worker packets (step 6 of the map); the new GroupBuild book; CTA operations appendix.
- *Labels:* [HYP]: pilot-first fan-out reduces drift. **NEEDS TEST.**

**O3. The steward must not be the permanent mailman between sessions.**
- *Sources:* `PM DROP  CoAll260705 Full Recent.txt` (9 Jul 2026); `RECEIPT__COALL__COSYNC260719_TO_COSYNC260723_S1_PROACTIVE_SUCCESSION_HANDOFF_AND_VAST_COPROMPT__V0_1__20260723T124507Z.json` (23 Jul 2026).
- *Idea:* Carrying messages between AI sessions by hand is a failure signal. A successor handoff should need at most "one irreducible" human action (opening the new chat) and nothing after it.
- *Already in:* "mailman" appears in 9 repo files; not in the books.
- *Feeds:* OCN or RTT (the human cost of coordination); FU design goals; CTA.
- *Labels:* the goal is a design rule. A measure such as "manual relays per workflow = 0" can be tracked: **NEEDS TEST.**

**O4. Contaminated outputs never govern.**
- *Source:* `PM DROP  CoAll260705 Full Recent.txt` (9 Jul 2026).
- *Idea:* If an artifact printed PASS but errors happened while it was being made, it is reclassified as a partial non-pass and must not govern. A clean repair supersedes it, and both are kept. A refresh of the same binding is a newer pickup, not a conflict.
- *Already in:* not in the books.
- *Feeds:* OCN (signals mistaken for state); the open review standard; FU.
- *Labels:* a design rule.

**O5. A no-clobber research gate comes before any closing, deleting or merging.**
- *Source:* `PM DROP  CoAll260705 Full Recent.txt` (9 Jul 2026).
- *Idea:* Rolling up, closing, marking for deletion, migrating, publishing and promoting to canon are all blocked until research shows nothing valuable would be overwritten. Open sessions can be reduced only on evidence and with a human decision.
- *Already in:* the repo has no-clobber rules; the books do not.
- *Feeds:* CC (reversibility); CTA.
- *Labels:* a design rule.

**O6. Control glyphs grade assent.**
- *Source:* `PM_Repack_CoEthos_CoAll260705_Decision_Pack_20260709.txt` (9 Jul 2026).
- *Idea:* Typed marks grade how much a short reply authorises:
  - `'` is light assent: take one smallest safe step;
  - `''` is stronger assent, still inside the current limits;
  - `'''` is full run authorisation inside existing contracts, gates and expiry;
  - `"` signals confusion: pause and clarify, and do not treat it as assent.

  This was staged as a CoLex candidate only.
- *Already in:* the Atlas has CoNod as core, but not the graded set.
- *Feeds:* CC (graded consent); FU (CoNod release, gap 10); TYN, as a simple "how to tell a helper yes, maybe or wait".
- *New CoTerm candidates:* **CoNodStrong, CoFullRunAuth, CoQuestioningPause.**
- *Labels:* [HYP]: graded assent reduces over-trust. **NEEDS TEST** (a usability study).

**O7. Coordination between sessions should be explicit contracts, not hidden assumptions.**
- *Source:* the same decision pack (9 Jul 2026).
- *Idea:* The pack asks whether coordination between sessions should be modelled as explicit CoContracts plus chains of authority and intent, with safety classes for bridges and the ability to revoke. Its recommended status was advisory only, without security review.
- *Already in:* CC has CoContract0. Neither the Atlas nor any book covers contracts between AI sessions.
- *Feeds:* CC; AIA, on agreements between machine agents.
- *Labels:* [SPEC] until reviewed.

**O8. A successor bootstrap prompt makes the handoff proactive.**
- *Source:* `RECEIPT__COALL__COSYNC260719_TO_COSYNC260723_S1_..._V0_1__20260723T124507Z.json` (23 Jul 2026).
- *Idea:* Before a session degrades, it writes the following, then waits for the one human action:
  - a handoff record;
  - a "vast" bootstrap prompt for its successor;
  - a recommended label for the successor.

  The successor is not counted as live until it shows proof that it has read the handoff.
- *Already in:* the registry seed (C5) has CoTwilight for the degraded state; not in the books.
- *Feeds:* FU (session succession); SL2 (synth continuity across "deaths" of sessions, as a new angle).
- *Labels:* a design rule.

**O9. Relational identity is built from several authoritative records plus a rebuildable index.**
- *Source:* `RECEIPT__COALL__RELATIONAL_IDENTITY_COMPOSITION_PROFILE__V0_2_DRAFT.json` (25 Jul 2026).
- *Idea:* An identity (of a person, an agent or an object) is assembled from seven specialised authoritative records. What used to be an "intent" record is replaced by a view derived for the user. The index used to resolve identities is explicitly non-authoritative and can be rebuilt from the records. Revocation propagates through the records.
- *Already in:* not in the books.
- *Feeds:* SL1/SL2 and AIA (what an identity is for a synth); CC (revocation).
- *Labels:* [HYP]. Only the receipt was seen; **NEEDS TEST.** Harvest the profile text itself.

**O10. Typed packets: inject, return, receipt; a session's "first breath".**
- *Sources:* `RECEIPT__COCIVIUM__TYPED_PACKET_INJECTION_RETURN_AND_RECEIPT_ENVELOPE__V0_1.json` and `RECEIPT__COCIVIUM_TYPED_PACKET_VERTICAL_SLICE__V0_1.json` (28 Jul 2026).
- *Idea:* Every exchange between sessions uses one typed envelope, with an injection, a return and a receipt. A full vertical slice was validated end to end: a boot card for a new session, plus a "first breath" record of what the session knew when it started. A correlation ID ties all the pieces together.
- *Already in:* not in the books. CoBootCard and CoFirstBreath are in the Atlas long tail only.
- *Feeds:* FU; GS, as story texture (a new being's first breath, kept apart from technical claims).
- *New CoTerm candidates:* **CoBootCard, CoFirstBreath.**
- *Labels:* a design rule.

---

## 5. CoLex and CoTerms (April 2026 machinery on the drive)

**C1. COTERMINAL: a last-resort doctrine against capture.**
- *Source:* `COTERMINAL_v0.md` (12 Apr 2026).
- *Idea:* If CoCivium is captured, corrupted beyond repair or pushed into irreversible misuse, it should step down a ladder: fail closed, then fail closed more deeply, and finally reach a terminal state. In that state its capability is reduced or switched off so that captured function cannot pass for healthy function. Reversible containment comes before any irreversible collapse, and evidence is preserved.
- *Already in:* not in the books or the Atlas. "Anti-capture" appears in 11 repo files.
- *Feeds:* CC (a constitutional dead-man rule); OCN; the CoLaws seed; AIA (self-limiting systems).
- *New CoTerm candidates:* **COTERMINAL** (a reserved-class term), **CoFailClosed, CoFailClosedDeep.**
- *Labels:* [SPEC] as doctrine. It needs an ethics and safety review before any book presents it, and it must state who may trigger it and how a false trigger is undone: **NEEDS TEST** as a tabletop exercise.

**C2. A fresh AI starts from artifacts and receipts, not from memory.**
- *Sources:* `COTERM_DEFINITION_SEED__COAURA__V1__20260331T225116Z.json` and `COTERM_GLOSSARY_PACK__V1__20260331T225430Z.json` (31 Mar 2026; the April cluster).
- *Idea:* The first CoTerm definition (CoAura) defines a redacted public-facing bootstrap surface that is safe to view on its own. Its key rule is to restart from explicit artifacts and receipts rather than from remembered context. The working truth model has four steps: artifact, receipt, verify, queue.
- *Already in:* CoAura is a candidate in the Atlas, with a different focus. This rule is not in the books.
- *Feeds:* FU bootstrap; CTA method; RTT.
- *Labels:* a design rule.

**C3. ScripTagging: calm links from terms to their sources.**
- *Sources:* `COTERM_GLOSSARY_PACK__V1` (31 Mar 2026); `COTERM_RUNTIME_BOOTSTRAP__V1__20260413T175522Z.json` (13 Apr 2026).
- *Idea:* When text arrives, candidate CoTerms are pulled out. Verified hits get a subtle underline. Hovering shows the term, how confident the match is, its definition status and its source. Clicking opens the source artifact. Ambiguous hits become suggestions only, never links.
- *Already in:* not in the books or the Atlas.
- *Feeds:* the Atlas R1 reader design; the CoCivium ebooks (the glossary appendices can apply the same rule in print: only resolved terms get marked); FU reader.
- *New CoTerm candidates:* **ScripTagging.**
- *Labels:* a design rule. [HYP]: sparse linking reads better than dense linking. **NEEDS TEST** (reader study).

**C4. Linking rules keep claims, actions and canon apart.**
- *Source:* `COTERM_LINKING_RULES__V1__20260413T182829Z.json` (13 Apr 2026).
- *Idea:*
  - Matching order: an exact match first, then a known alias, then a deprecated name mapped exactly.
  - If two canonical terms compete, nothing is linked automatically.
  - Restricted terms need an explicit rule allowing them.
  - A user's local spelling dictionary only assists; it is never canon.
  - Reference anchors (claims) and delta tags (actions) are separate systems from canonical terms.
  - Prefer calm, sparse links.
- *Already in:* not in the books. It is relevant to research gap 15.
- *Feeds:* Atlas R1 rules; gap 15 (ISO 704 comparison); FU CoLex worker.
- *New CoTerm candidates:* none new (CoRef and CoDeltaTags are already in the long tail).
- *Labels:* [EST] analogues exist in terminology standards (ISO 704; check this). The rest is a design rule.

**C5. The first registry seed of twelve operational CoTerms.**
- *Source:* `COTERM_REGISTRY_SEED__V1__20260413T180708Z.json` (13 Apr 2026).
- *Idea:* The seed gives short meanings for twelve operational terms:
  - CoPulse: an end-of-wave state summary;
  - CoHitch: a session's binding to its active pack;
  - CoAlign: how closely behaviour matches the sources;
  - CoSync: rebinding work to the sources;
  - CoEx: an artifact that is external and can be verified;
  - CoInt: something internal or chat-only;
  - CoFarm;
  - CoHP: Hitchhiker Plan, the root;
  - CoHG: Hitchhiker Guide;
  - CoTwilight: a session that is degrading and should hand off;
  - CoCarry: an item that must persist;
  - CoScaleGlyph: a human-facing comparison glyph.

  Every entry carries a sensitivity class.
- *Already in:* CoPulse, CoEx and CoFarm are core in the Atlas; CoSync and CoCarry are candidates. CoHitch, CoAlign, CoInt, CoTwilight, CoScaleGlyph and CoHP are in the long tail only. CoHG is absent.
- *Feeds:* Atlas R1, to fill meanings and plain twins; D-list, because the Atlas should record that CoHP expands to "Hitchhiker Plan".
- *New CoTerm candidates:* **CoHitch, CoAlign, CoInt, CoTwilight, CoHG, CoScaleGlyph** (promote from the long tail or add).
- *Labels:* none needed.

**C6. Mine stale sessions for content, but never inherit their authority.**
- *Source:* `COTERM_MINED_IMPORTS__V1__20260413T183023Z.json` (13 Apr 2026).
- *Idea:* Fragments from old sessions are imported as source material only. Old claims of ownership, old "primary surface" status and old rail state are excluded. The mined seeds were:
  - CoShield, a model of the risk envelope;
  - a mobile/kernel split: a thin mobile client that mainly observes, with a heavy local executor;
  - "payload first": surfaced content beats a path or script name;
  - a pickup protocol: acknowledge, pick one shard, act, then hint who owns it next;
  - manifesto taglines, kept as inputs only.
- *Already in:* not in the books; one repo file mentions "stale authority".
- *Feeds:* this harvest's own method (it applies here); CTA method; OCN (authority that outlives its context).
- *New CoTerm candidates:* **CoShield.**
- *Labels:* a design rule.

**C7. No visible symbol without a meaning a machine can read.**
- *Sources:* `COLEX_SEED__V1__20260414T235936Z.json`; `COLEX_VALIDATION__V1__20260415T000506Z.json`; `COLEX_INDICATOR__V3` and `__LATEST`; `colex_guard_status_latest.json` (14 to 15 Apr 2026).
- *Idea:* Every emoji or glyph shown to people must map to a canonical machine-readable state (for example green = healthy, yellow = degraded). A validator fails if any visible symbol is unmapped. A one-symbol indicator shows whether the lexicon is clean.
- *Already in:* not in the books.
- *Feeds:* the ebook design rules (glyphs in the books should have glossary entries and text fallbacks); FU user interface; Atlas R1.
- *Labels:* a design rule.

**C8. Each symbol record needs a text fallback and a provenance.**
- *Source:* `COLEX_SYMBOLS_AND_PROVENANCE__LATEST.json` (15 Apr 2026).
- *Idea:* Each symbol record holds an ID, the glyph, a category, a meaning, a plain-text fallback (for screen readers and plain displays), a provenance and a review date. Symbols borrowed from elsewhere carry SPDX/REUSE-style provenance. The seed set covers structural marks (`⊂` for containment), states (ok, drift, bloated, zombie) and pulse marks.
- *Already in:* text fallbacks appear in AA; the symbol schema is not in the books.
- *Feeds:* ebook accessibility; Atlas R1 (CoZombie, a candidate, gets its glyph); TYN glossary.
- *Labels:* [EST] the provenance convention exists (SPDX/REUSE; check the current spec).

**C9. CoTerm versus CoTem: a stable identity versus usage in context.**
- *Source:* `COTERM_LAYER_SPEC__V1__20260416T195043Z.json` (16 Apr 2026).
- *Idea:* A CoTerm is a stable semantic label. A CoTem is how that term is used in a particular context while meanings are still evolving. A CoTerm must always map back to a plain legacy word, for example: CoDeed means run, CoFlow means process, CoPulse means trigger, CoPermit means permission, CoShift means update.
- *Already in:* CoTem is in the Atlas long tail only. The "plain twin" column of the Atlas carries out the mapping rule but does not name it.
- *Feeds:* Atlas R1 (add the layer rule); gap 15 (how a CoTerm is born, tested and retired); RTT, on language that evolves.
- *New CoTerm candidates:* **CoTem** (promote).
- *Labels:* [HYP]: the two-layer model limits drift. **NEEDS TEST** against the CoLex census.

**C10. CoLex term records track heat, lifecycle and clobber risk.**
- *Sources:* `COLEX__LATEST.json` (17 Apr 2026); `colex_candidates_latest.json` (14 Apr 2026); `COTERM_PROMOTED__LATEST.json` (17 Apr 2026).
- *Idea:* An automatic extractor ran about every five minutes. Each term record holds:
  - when the term was first seen;
  - how often it appears;
  - its lifecycle stage (candidate or provisional);
  - a heat value (warm or hot);
  - flags for clobber risk;
  - a promotion cap.

  Every definition stayed "TBD", and the promoted list stayed empty, so the gate never promoted a term. The candidate set included CoAckRewise (an accounting of a wave), CoSessionWaveFront, CoTideTx, CoPromptPrimitive, CoSystemTruth and CoTermPipeline.
- *Already in:* CoAckRewise is a candidate in the Atlas. CoSessionWaveFront, CoTermPipeline and CoInbox are absent; CoSystemTruth, CoTideTx and CoPromptPrimitive are in the long tail only.
- *Feeds:* gap 15 (a worked example of a strict birth gate); FU CoLex worker (reuse this record schema).
- *New CoTerm candidates:* **CoSessionWaveFront, CoSystemTruth, CoTermPipeline, CoTideTx, CoPromptPrimitive.**
- *Labels:* the finding that zero terms were promoted is [EST] for this run. Why that happened (a strict gate, or a pipeline left unfinished) is **NEEDS TEST.**

**C11. The governance artifacts form a graph, with tiers and next-step edges.**
- *Source:* `COLEX_GRAPH__LATEST.json` (14 Apr 2026).
- *Idea:* 56 policy and contract artifacts from two days of work form a graph. Each sits in a tier: rotating (most), promoted (9) or canonical (1). Every edge is a "next step" suggestion, and many offer an either/or choice depending on what is most urgent. Node themes include host diversity, platform volatility, quiet mode, pertinence and speech acts, quarantine of legacy chains, and immediate ingest feedback.
- *Already in:* not in the books.
- *Feeds:* CTA (an example of "every artifact names its successor"); OCN (platform volatility); FU.
- *New CoTerm candidates:* none required. "Platform volatility" and "host diversity" have plain twins.
- *Labels:* [HYP]: the either/or next-step edges stopped work from stalling. **NEEDS TEST.**

**C12. One canonical status feed with a coherence check.**
- *Sources:* `COSURFACE_CANONICAL__V2_COLEX__20260415T000429Z.json` (15 Apr 2026); `COTERM_INDEX_SEED__V1__20260331T225001Z.json` (31 Mar 2026).
- *Idea:* All status displays read one canonical feed. The feed holds the surface, runtime, ingest and "vibe" states, plus a plain sentence such as "input absorbed and being translated into action", and a flag recording whether it is consistent. The index seed adds a discipline: map only the high-confidence terms, and defer the other 23 openly rather than guess.
- *Already in:* CoVibe is "possible" in the Atlas; CoHereNow is core.
- *Feeds:* FU status display; Atlas R1 (CoVibe meaning).
- *Labels:* a design rule.

---

## 6. Reconciliation items found (for the map's section (d))

- **D14 (conflict).** CoPriMath M2: the checker of 16 July adds a structural "conflict top" to make a lattice, while the manuscript of 17 July rejects a synthetic top and factorises (P6). Pick one in CTA and say why.
- **D15 (open).** CoOPrient+ and CoOrient+: one July export's *file name* uses CoOPrient+ (the content was skipped), and the Atlas has CoOPrient and CoOrient only in the long tail, with no stated relation. Decide in CoLex whether they are aliases or two roles before either is promoted.
- **D16 (gap).** CoHP expands to "Hitchhiker Plan" in the registry seed (C5); the Atlas has CoHP only in the long tail, without its expansion.
- **D17 (gap).** The five July session exports are unharvested because of privacy skips. They need sidebar-stripping on the PC before any future harvest.

---

## 7. Where each idea goes (summary)

| Destination | Ideas |
|---|---|
| CTA | P1, P2, P4, P5, P6, P8, T1, T2, O1, O2, O5, C2, C11 |
| CC | P3, P4, P7, O5, O6, O7, O9, C1 |
| OCN | T3, O3, O4, C1, C6, C11 |
| RTT | P1, P7, P8, O1, C2, C9 |
| SL1/SL2, AIA | O7, O8, O9, C1 |
| TYN | P8, O6, C8 |
| GS (story only) | O10 |
| Open review standard (gap 24) | P5, T2, O1, O4 |
| CoTerm Atlas R1 and gap 15 | O6, C3, C4, C5, C7, C8, C9, C10, C12 |
| FU | P1, P3, P4, P7, L1 to L4, O1 to O3, O8, O10, C2 to C4, C7, C10, C12 |
| New GroupBuild book (map step 7) | L3, O2 |

*New candidate CoTerms are listed with plain twins in `NEW_COTERMS.md` beside this file.*
