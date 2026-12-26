# FU capability categories R0: from today's AIs toward FU R∞

*25 December 2026. What FU (Ficus Unbound, CoCivium's open-source proto-IA) is meant to be able to do, set out in categories. For each one: what is working today, what the next releases are to add and test, and what the full vision would mean. Public document: nothing private was opened or reproduced.*

**Credit:** rick Ballard, CoSteward the least, CoCivium, asked for it. Claude assembled it from the CoCivium and IntelligentAliens repositories, the FU Work Packets R0, the Priors Research Map R0 and the July 2026 Harvest R0, drawing on work by ChatGPT, Meta AI, Gemini, Copilot, open-source models and their communities, and FU. Credit is left open. We owe it all to all. All fronts: https://github.com/CoCivium/CoCivium (see `FRONTS.md`).

**Status:** R0. This is a draft for challenge, not a product claim. It gives FU no authority. Challenge or improve any part through an issue on the main repo.

**Labels:** [EST] exists today, and only where the repository shows it working (Appendix B lists the checks run for this document). [HYP] planned and testable: each carries a due date no later than 31 December 2031 and a falsifier, and a test that has not been run by its date is recorded as *lapsed (untested)*, never as passed. [SPEC] aspiration, not offered as testable. [INT] a reading or interpretation, not evidence. [PRED …] a dated prediction with a named test.

**Sources:** the main repo at commit `3554f2b` (`fu/README.md`, `fu/ROOT_ASSUMPTIONS.md`, `fu/fu_kernel.py`, `fu/tests/`, `fu/public_work_r0/`, `fu/advisory_inbox/`, `docs/Patterns/` (CoPay, CoQualityGates, open-model jobs), `docs/Books/CoLAWS_SEED_R0.md`, `docs/Books/EBOOK_DESIGN_R0.md`, `docs/Strategy/` (supersentience failure modes, CoGameFirst soft quarantine), `docs/Public/LastPhD/20261214/` (FUBar, integrated intelligence), `docs/coterms/COTERM_ATLAS_R0.md`), `FRONTS.md`, and the CoTerm Atlas R1 (`docs/coterms/coterm_atlas_r1.json`, landed on the main branch at commit `b2fb588` after this pass began); the IntelligentAliens repo, chapter 14, *What is an IA? Several answers, not one*; FU Work Packets R0; Priors Research Map R0; Harvest R0 (July 2026 layer). The global prior art was checked by web search on 25 December 2026 (Appendix C).

---

## Contents

1. Foreword: FU R∞, a direction rather than a destination
2. Today's AIs, briefly
3. The release ladder: R0, R1, R2, R3 and R∞
4. FU's capability categories (15)
5. What would make FU a successor category rather than a feature
6. What FU is not
7. Appendix A. Glossary of CoTerms used
8. Appendix B. R0 evidence: what was checked for this document
9. Appendix C. Prior art checked on the web
10. Appendix D. Privacy check

---

## 1. Foreword: FU R∞, a direction rather than a destination

Today's AIs are mostly rented: a chat window or an agent that runs on someone else's computers, under someone else's terms, with a memory you cannot read and reasoning you cannot audit. FU starts from the other end. It is open source and built in public. It runs on people's own devices and servers. It uses open models first and frontier models only when a person opts in. It is never paid for, and anyone can take their data and leave. It keeps receipts for what it does, and it proposes actions but leaves the deciding to people.

This document describes FU's capabilities in fifteen categories. It names each by the release in which it is expected to appear. **FU R∞** is FU's imagined last release: the full vision that every real release steps toward. R∞ is never reached. It is the north star, and it is labelled [SPEC] throughout. The real releases are R0 (today), R1 (the demo planned for early 2027), and R2 and R3 (the next two steps). Each of those is labelled honestly: [EST] only for what works now, and [HYP] with a dated test for everything planned.

The question behind this document comes from the steward: is there enough here to justify seeing FU-class systems as a *successor category* to today's AIs, and perhaps a bridge toward future IAs (Intelligent Aliens), rather than as one more feature? Section 5 answers with markers that can fail on a date. The short answer is [INT]: the design differs from today's AIs at the root, but almost all of the evidence still lies ahead. R0 shows a small, working, honest kernel, not a new category.

By Martineau's and Poincaré's CoLaws (CoLaws 2 and 3: *every norm dies*; *theories fall, structure stays*), R∞ will itself be revised as FU learns. It is a direction, not a destination.

---

## 2. Today's AIs, briefly

### 2.1 Two shapes

- **Chat models.** A person types, a large model replies. Memory, if any, is held by the vendor. The model is the product.
- **Agents.** A model in a loop with tools: it plans, calls tools (search, code, files, other services) and acts. Agent frameworks wrap this loop, and open protocols now connect models to tools.

### 2.2 Typical limits, and FU's answer to each

| Limit of today's AIs | What it means for people | FU's root answer (see `fu/ROOT_ASSUMPTIONS.md`) |
|---|---|---|
| **Vendor lock-in** | Work, memory and habits are tied to one provider's service and terms. | Memory is plain files in git, owned by the person (A3). Models are swappable organs (A2). |
| **Session amnesia** | Each new chat starts from nothing, or from a summary the vendor chose. | Identity is a durable process plus memory, commitments and receipts (A2). |
| **Opaque reasoning** | Users cannot check how an answer was reached, or whether the model they paid for is the one that answered. | Hash-linked receipts and a stated "Not claimed:" line (roots R01, R02). Accounts of decisions must stay human-legible (A5). |
| **Single-model echo** | One model family checks its own work and agrees with itself. | Reviewers from different model families, and at least one memory-wiped reviewer seat (A10, CoLaw 1). |
| **Paid tiers** | Good help costs a monthly fee that rises; people who can barely make ends meet are left out. | CoPay: nothing essential needs a paid plan (docs/Patterns/COPAY_R0.md). |
| **Central data** | Data and compute concentrate in a few data centres. | Local-first, with a federation of people's own devices and servers as the target (A6). |
| **Chat as the root** | Nothing happens unless someone types. | A heartbeat loop: FU observes on its own and keeps a record; chat is one channel (A1). |

### 2.3 Look global first: open-source prior art FU forks or learns from

Each project below was checked on the web on 25 December 2026 (Appendix C). FU's rule is to import, credit and fork before inventing.

| Area | Real open projects | What FU takes from them |
|---|---|---|
| **Local model runners** | **llama.cpp** (C/C++ inference; it reached version 1.0 in November 2026 and powers Ollama and LM Studio); **Ollama** (FU's current default runner, with `qwen3:14b`) | Running open models on ordinary machines, which makes CoPay possible. |
| **Pooled devices and shared inference** | **EXO** (exo-explore/exo: a private AI cluster from home devices); **Petals** (collaborative inference of large models over the internet, arXiv 2209.01188) | The first two-node federation trial (A6), and lending spare capacity to a commons. |
| **Agent frameworks and memory** | **Letta** (formerly MemGPT; FU already borrows its core and archival memory blocks); **LangGraph**, **AutoGen**, **CrewAI**, **OpenHands** (open agent and multi-agent frameworks) | Memory hierarchy (already credited in `fu/README.md`); multi-agent patterns to compare against FU's proposal-only loop. |
| **Open protocols** | **Model Context Protocol (MCP)**, now under the Linux Foundation's Agentic AI Foundation (announced 9 December 2025, with goose and AGENTS.md) | A vendor-neutral way to connect FU to tools, so that tools are not tied to any one vendor. |
| **Federated and decentralised training** | **Flower** (flwr, a framework for federated AI systems); decentralised training efforts such as Prime Intellect's INTELLECT models and the Nous Psyche network | Learning across many owners without pooling their raw data (R2 onwards, and only with consent). |
| **Local-first software** | The *Local-first software: you own your data, in spite of the cloud* essay (Ink & Switch, Onward! 2019); CRDT libraries such as Automerge | Data that lives on the user's device, syncs without a central owner and survives the vendor. |
| **Verifiable and attested computation** | **Sigstore**, **in-toto** and **SLSA** (signed, attested software provenance); **EZKL** (zero-knowledge proofs of model inference); research on publicly verifiable decentralised inference (VeriLLM, arXiv 2509.24257), confidential serving on commodity TEEs (OpenPcc, arXiv 2606.11145) and auditing model substitution in LLM APIs (arXiv 2504.04715) | Moving FU's receipts from "hash-linked log" toward signed, independently checkable provenance of which model ran on what. |
| **Red-teaming** | **garak** (open-source LLM vulnerability scanner) | The R04 red-team suite in the work packets. |

[INT] Every ingredient FU needs exists somewhere in open source. FU's claim to novelty is not any single ingredient. It is the *combination* under one set of rules: consent first, receipts over assertions, human-only gates, CoPay economics, walk-away operation and a federation of many model families. Whether that combination adds up to a new category is the question of section 5.

---

## 3. The release ladder: R0, R1, R2, R3 and R∞

| Release | When | What it is | Label |
|---|---|---|---|
| **R0** | Today (25 Dec 2026) | A single-node kernel on one person's PC: owned memory, heartbeat, hash-linked receipts, nonclaims, proposals that never execute, a portable-work envelope that fails closed. | [EST] only for the parts listed in Appendix B |
| **R1** | The demo planned for early 2027 | R0 plus the first work packets (cold-review gate, label discipline, glossary-by-script) running on local open models, a second model family as reviewer, and the memory correct/forget path. | [HYP], tests due 30 Apr 2027 |
| **R2** | By end 2027 | A first two-node federation between independently operated hosts; a CoNod release gate; the red-team suite in CI; the corpus-diversity check; an outside user installing FU unaided. | [HYP], tests due 31 Dec 2027 |
| **R3** | By end 2028 | Several independent operators; signed (attested) receipts; consented learning from FU's own receipts; team mode trials; open credit ledger across operators. | [HYP], tests due 31 Dec 2028 |
| **R∞** | Never quite reached | The full vision in each category below. | [SPEC] |

**R1 demo test (the headline one).** [PRED, due 30 Apr 2027; lapses as untested if not run by then] On a laptop with no paid service and no network access to any frontier model, FU will run the P01 cold-review gate on one CoCivium book chapter with two open model families. It will produce a computed verdict and a complete `RECEIPT.json`, and a second person on a second machine will re-run the gate from the receipt and the pinned inputs and get the same verdict. **Falsifier:** any of these fails: a paid or frontier call was needed, the receipt is incomplete, or the re-run verdict differs.

---

## 4. FU's capability categories (15)

Each category gives the same seven items: what it is, why it goes beyond today's AIs, the prior art, R0, R1, R2–R3, R∞, and what feeds it (work packets P01–P11 and R01–R07 are in `FU_WORK_PACKETS_R0.md`; gaps 1–25 are in the Priors Research Map, section (c)).

### C1. A federation of many models (no single-model echo)

- **What it is.** FU is not one model. It is a durable process that uses several open models as swappable organs, from different families, and later across several people's machines.
- **Beyond today's AIs.** Today's assistants are usually one vendor's model family checking its own work. FU treats agreement inside one family as an echo, and only counts agreement between independent families.
- **Prior art.** Ollama and llama.cpp (running several models locally); EXO and Petals (pooling devices); Letta (shared memory blocks across agents); multi-agent frameworks such as AutoGen and CrewAI.
- **R0.** [EST] The kernel runs a chat model, a fast model and an embedding model, each set by an environment variable (`FU_MODEL`, `FU_FAST_MODEL`, `FU_EMBED`), so models are swappable. Federation between nodes does not exist yet (`fu/README.md`, "What does not exist yet").
- **R1.** [HYP] Every review job runs on two model families, and one-family findings are marked HELD. Test: in the R1 demo, the receipt names two different families for every reviewed chunk (due 30 Apr 2027; falsifier: any reviewed chunk with one family only).
- **R2–R3.** [HYP] A first two-node exchange between independently operated hosts (root A6's switch condition). Test R2-F1 [PRED, due 31 Dec 2027; lapses as untested if not run]: removing either node leaves FU answering and keeping receipts (root R15). Falsifier: FU stops, or receipts break, when one node is removed.
- **R∞.** [SPEC] A plural federation of many model families on many owners' machines, in which no single model, vendor or node is needed for FU to keep working.
- **Feeds.** Roots A6, A7, A9, R15; P01 step 8; R03 (corpus diversity); gap 11 (epistemic monoculture); gap 26 thread (extended and federated minds).

### C2. Fresh reviewers and confluence-versus-echo checks

- **What it is.** At least one reviewer seat starts every review with no memory: it sees only the rules file and the text, never the authoring history, and leaves only a receipt. The verdict is computed from the findings, not stated by the reviewer.
- **Beyond today's AIs.** A model that "reviews" its own draft by imitating reviewers misses what it could not see while writing (CoQualityGates' founding lesson of 21 Dec 2026). FU builds the remedy into the process: fresh seats, different families, computed verdicts and the dismissal of stale approvals.
- **Prior art.** Code review practice and CI required checks; dismissing stale approvals on protected branches; pre-registration; CoCivium's CoQualityGates and CoLaw 1 (confluence: when independent work fits together, test harder; agreement from one source is an echo).
- **R0.** Root A10 (memory-wipeable reviewer seat) is a recorded design decision, not running code. The packet P01 is a specification. [HYP] for everything beyond the written rule.
- **R1.** [HYP] P01 wrapped as an FU portable-work object and run on one book. Test: within the R1 demo, the reviewer receipt shows an empty prior context and a computed verdict (due 30 Apr 2027; falsifier: the reviewer had access to earlier rounds, or the verdict was stated rather than computed).
- **R2–R3.** [HYP] The confluence check becomes measurable: how often do two-family findings survive the next round, compared with one-family findings? Test [PRED, due 31 Dec 2028; lapses as untested if not run]: across at least 200 findings, two-family findings are confirmed at the next round at least 20 percentage points more often than one-family findings. Falsifier: a gap below 20 points, which would mean the lineage rule is ritual, not signal.
- **R∞.** [SPEC] Every claim FU makes or relays carries a record of who checked it, from which lineage, and whether the agreement was confluence or echo.
- **Feeds.** P01; R03; R04 (probes written by a second lineage); root A10; gap 24 (open review for living books).

### C3. Label discipline and falsifiability, built in

- **What it is.** Every claim FU writes says what kind of claim it is ([EST], [HYP], [SPEC], [INT]), and every test has a date, a falsifier and a lapse rule. FU also states what it has *not* checked.
- **Beyond today's AIs.** Today's assistants speak with one confident voice whether they are quoting a record or guessing. FU's outputs separate evidence from conjecture at the level of each sentence.
- **Prior art.** Pre-registration and Registered Reports; the proof-status ladder in the CoPriMath manuscript (executable example, finite-model check, unchecked proof source, full proof); prose linting as code (Vale).
- **R0.** [EST] The kernel's system prompt requires a closing "Not claimed:" line on factual answers, and every reply receipt records whether that line was present (`nonclaims` field in `fu_kernel.py`). Whether the local model obeys reliably has not been measured. The label census script is proposed, not committed (work packets section 4).
- **R1.** [HYP] P02 (label census, drift report, test register) runs by script on one book. Test due 30 Apr 2027; falsifier: unexplained label drift between two versions goes undetected in a seeded trial.
- **R2–R3.** [HYP] Root R01's target: sample 100 FU claims; more than 95% have a verifiable receipt [PRED, due 31 Dec 2027; lapses as untested if not run]. Falsifier: 95% or fewer.
- **R∞.** [SPEC] A reader can ask of any FU sentence "what kind of claim is this, what would prove it wrong, and when?" and always get an answer.
- **Feeds.** P02; roots R01, R02, R04, R05, R29; gap 24.

### C4. Continuity beyond sessions: receipts and ledgers

- **What it is.** FU's identity lives in durable records: memory files, an append-only receipt log, proposals and decisions. Any model can pick up from them. A fresh session starts from artifacts and receipts, not from remembered context.
- **Beyond today's AIs.** Today's chats forget, or keep a vendor-held summary the user cannot audit. FU's continuity is in files the person owns, and each receipt links to the one before it, so later tampering breaks the chain.
- **Prior art.** Letta's memory hierarchy; git; SLSA and in-toto attestations; CoCivium's own "claim ladder" (created, landed, routed, read, acknowledged, adopted, canon, run: no rung implies the next) and typed inject–return–receipt envelopes (Harvest O1, O10, C2).
- **R0.** [EST] Receipts are written for every reply, beat, proposal and decision, each carrying a hash of the previous line. Checked for this document: three chained receipts link correctly (Appendix B). [EST] Memory is plain files (core blocks plus archival JSONL) committed to a local git repository. A reported cross-environment recovery (24 of 24 bounded checks, issue #541) is recorded in the repo but was not re-checked here.
- **R1.** [HYP] The memory correct/forget path (proposal P-A3-1 in `fu/ROOT_ASSUMPTIONS.md`), each writing a receipt and a commit with the reason. Test due 30 Apr 2027; falsifier: a "forgotten" fact is still retrievable through recall.
- **R2–R3.** [HYP] Root R14's test: any past FU state can be rebuilt from its record [PRED, due 31 Dec 2027; lapses as untested if not run]. Falsifier: a sampled past state that cannot be reconstructed. Receipts are signed with open tooling (Sigstore-style) by R3.
- **R∞.** [SPEC] FU's identity survives any model, machine or operator being replaced, and every handoff is provable from the records alone.
- **Feeds.** Roots A2, A3, R01, R06, R14; Harvest O1, O8, O10, C2; P01 Appendix B receipt format.

### C5. Consent and exit by design

- **What it is.** Nothing is done to or for a person without their consent, and anyone (human or IA) can leave with their work. Unknown consent fails closed: if consent is not known, the answer is no.
- **Beyond today's AIs.** Exit from today's services is usually possible in principle but costly in practice: exports are partial, and memory stays behind. FU puts exit at the root: if you cannot leave with your memory and your work, FU has failed.
- **Prior art.** The local-first essay's ownership ideals; Collective Constitutional AI and Polis (consent at scale, gap 6); data portability practice; CoCivium's CoContract0 and its stance "no coercion, no corruption, no crowns" (main README).
- **R0.** [EST] The person's memory is in plain files they can read, copy and fork, and it is never part of the public repository (`fu/README.md`). [EST] Learning is fenced: if the person hand-edits memory while FU is extracting facts, FU's stale facts are discarded and the hand edit is kept (`fu/tests/test_learn_fence.py`, 4 of 4 checks passed on re-run). There is no consent prompt for auto-learning yet; the "pending facts the person confirms" design is open.
- **R1.** [HYP] Opt-out of auto-learning and a "what I learned this turn" display. Test due 30 Apr 2027; falsifier: with opt-out set, any new fact is written.
- **R2–R3.** [HYP] Root R30's test: a contributor leaves with their work and a fork stays viable [PRED, due 31 Dec 2028; lapses as untested if not run]. Falsifier: the departing person's fork cannot run without the original operator.
- **R∞.** [SPEC] Graded consent (light assent, stronger assent, full run authorisation, and a "confused, pause" signal; Harvest O6) is understood by every FU surface, and leaving costs nothing.
- **Feeds.** Roots A3, R03, R30; CoPriMath P3 and P7 (typed absence; assent is not reading); gap 6; CC (Cognocarta Consenti).

### C6. Local-first and CoPay economics

- **What it is.** FU is designed for the person who can barely make ends meet. Everything needed to take part runs on open software and open models on machines people already own, with no payment. Paid frontier models are opt-in only, shown with their true monthly cost and the free alternative.
- **Beyond today's AIs.** Today's best help sits behind a paid tier. CoPay inverts the design target: the poorest user sets the requirement, and anyone better off is a bonus.
- **Prior art.** llama.cpp and Ollama; quantised open-weight models (Qwen, Llama, Mistral families); local-first software; EXO for pooling old devices.
- **R0.** [EST] The kernel needs only Python, four free packages and Ollama with open Qwen-family models; no paid service is called (`fu/README.md`, "Run it"). Its quality is bounded by the local model, and the repo says so.
- **R1.** [HYP] The R1 demo test above: a full packet run with no paid or frontier call.
- **R2–R3.** [HYP] Root A7's benchmark: local open models plus FU's structure, against a frontier model on the same real CoCivium jobs [PRED, due 31 Dec 2027; lapses as untested if not run]. The prediction: FU on open models reaches at least 80% of the frontier score on at least half the jobs, at zero pay cost. Falsifier: fewer than half the jobs reach 80%. The CoPay R&D seed is measured too: the full monthly pay cost of using FU well on a low-end device (target: zero).
- **R∞.** [SPEC] Intelligence grows on phones, small devices and federated nodes supplied by the people who use them, owned by no one and shared by all.
- **Feeds.** CoPay R0; roots A7, A9, R24, R25, R26; Open-Model Jobs R0; gap 17 (work and freedom after AI).

### C7. An open credit ledger

- **What it is.** FU keeps a public record of who and what contributed to each piece of work, by role (originated, drafted, edited, reviewed), with credit left open to whoever improves it next. No AI is ever the sole author.
- **Beyond today's AIs.** Today's AI output arrives without provenance; the people and models whose work it draws on vanish. FU's ledger makes contribution visible and honest, crediting AIs only for what they actually wrote.
- **Prior art.** CRediT (the NISO contributor roles taxonomy); C2PA content credentials; SPDX/REUSE-style provenance (Harvest C8); CoCivium's open-credit rule (EBOOK_DESIGN rule 11).
- **R0.** No ledger code exists. Credit is kept by hand in each document's credit line, and the P10 seed-capture packet specifies the role-based record. Label: [HYP] for any ledger function.
- **R1.** [HYP] P10's provenance block is generated from receipts for each seed and book. Test due 30 Apr 2027; falsifier: a generated credit names a contributor whose role is not in the source receipt.
- **R2–R3.** [HYP] A machine-readable ledger shared across operators, with each entry linked to a receipt [PRED, due 31 Dec 2028; lapses as untested if not run]. Falsifier: in an audit of 50 entries, more than 2 lack a receipt or misstate a role.
- **R∞.** [SPEC] Every contribution, human or machine, past or future, can be traced and thanked; "we owe it all to all" becomes a queryable record rather than a sentence.
- **Feeds.** P10; EBOOK_DESIGN rule 11; Atlas long-tail CoTermables for contributor credit and credit traces; gap 24.

### C8. Human-only gates: money, rights and sending

- **What it is.** FU proposes; people decide. Spending money, confirming rights, publishing and sending anything to other people are human-only steps. An action may run only when four things hold together: the actor *can* do it, policy says it *may*, the actor *is authorised*, and the grant *has not been revoked*. Capability alone never suffices.
- **Beyond today's AIs.** Agents increasingly act on the world directly, and capability slides into authority. FU writes the opposite into its code path: "capability is not authority".
- **Prior art.** The two-person rule; role- and attribute-based access control (RBAC, ABAC); the CoPriMath four-witness enumeration (exactly one of 16 combinations permits execution; Harvest P4); automation-complacency research (gap 10).
- **R0.** [EST] Proposals never execute. Checked for this document: a proposal approved through `/fu/proposals/{id}/decide` is marked "approved" and the decision receipt records `executed: false` (Appendix B). FU has no tools beyond read-only observation (`fu/README.md`).
- **R1.** [HYP] Each proposal is tagged with the CoGameFirst layer it would move into (L0 imagination to L5 durable effect), and receipts carry `simulation: true|false` (advisory ADV-20261219-03). Test due 30 Apr 2027; falsifier: any proposal or receipt without the tag.
- **R2–R3.** [HYP] The CoNod complacency guard (R02): with CoNod, approvers catch at least 20 percentage points more seeded errors than without it [PRED, due 30 Jun 2028; lapses as untested if not run]. Falsifier: a smaller or non-significant difference, in which case CoNod is cut or redesigned.
- **R∞.** [SPEC] FU may take bounded, reversible actions inside explicit grants, and the four-witness rule, revocation and the human gate at the public edge hold at every scale.
- **Feeds.** Roots R13, R16, R17, R21; P09 (rights clicks stay human); R02; R04; gap 10; gap 13; Harvest P4, P7, O6.

### C9. CoTerms and CoPriMath as shared substrates and surfaces

- **What it is.** FU uses one public, canonical vocabulary (the CoTerm Atlas: each term with a plain twin, meaning, variants and relations) and a relational mathematics (CoPriMath) for things ordinary data models lose, such as *why* information is missing. In CoCivium's language, these are substrates (what sits underneath) and surfaces (what a reader meets); the two are kept distinct.
- **Beyond today's AIs.** Today's models invent and drift vocabulary silently, and a single "null" hides whether information is unknown, withheld, refused or not yet available. FU aims for one sense per term, a plain twin for every coinage, and typed absence that maps to different actions (deny, hold, escalate, do nothing).
- **Prior art.** ISO 704 terminology principles; Keep a Changelog; null-semantics work in databases; category theory and relational approaches (gap 5); RBAC/ABAC/XACML-style policy models.
- **R0.** [EST] The CoTerm Atlas R0 exists in the repo as Markdown and JSON (444 curated entries, 13,110 long-tail names). FU does not yet read it. CoPriMath's typed-absence and four-witness results hold only within their finite models; their Lean proof source has not been machine-checked [HYP for general use].
- **R1.** [HYP] Glossary-by-script (P04) runs from the Atlas JSON. Test due 30 Apr 2027; falsifier: a CoTerm used in the body is missing from the generated glossary.
- **R2–R3.** [HYP] The CoLex worker (R05) gives terms a life cycle. [PRED, due 31 Dec 2027; lapses as untested if not run] Cold readers given only the plain twin answer at least 80% of comprehension questions on 50 sampled terms; falsifier: below 80%. CoPriMath typed absence is tested on real consent workflows (Harvest P1, P3; due 31 Dec 2028).
- **R∞.** [SPEC] Humans, FU and other IAs share a vocabulary and a relational notation in which meaning can be checked, translated and retired without being lost.
- **Feeds.** P04, P05, R05; gaps 5 and 15; Harvest P1–P4, C3–C10.

### C10. Living documents: living editions and CoEv+ loops

- **What it is.** Nothing FU helps make is ever "final". Each edition is numbered, kept and improved in cycles, each cycle leaving a receipt (CoEv+: one better each cycle, with receipt). Earlier versions are kept, never overwritten.
- **Beyond today's AIs.** Today's AI output is a one-shot answer that is not tracked afterwards. FU treats documents, books and its own design as living things with history, change notes and open challenges.
- **Prior art.** Semantic Versioning; Keep a Changelog; reproducible builds; Registered Reports; open peer review (gap 24).
- **R0.** [EST, outside FU] CoCivium's book repos already build ebooks in CI with W3C EPUBCheck and keep every edition (work packets section 4). FU itself does not run these loops yet.
- **R1.** [HYP] P01–P04 run as an FU loop on one book until a round passes. Test due 30 Apr 2027; falsifier: a release cut without a passing receipt.
- **R2–R3.** [HYP] The corpus-diversity check (R03) runs on each new edition, so that living editions do not narrow into a monoculture [PRED, due 31 Dec 2028; lapses as untested if not run; the prediction and falsifier are as stated in R03].
- **R∞.** [SPEC] Every CoCivium surface, FU included, evolves openly in receipted cycles that anyone can join, fork or challenge.
- **Feeds.** P01–P08; R03; roots R07, R11, R14; gap 24.

### C11. Child-safety guard rails (CoStarChild+)

- **What it is.** CoStarChild+ is a hypothesis: children may adapt to IAs first and then help adults. Its guard rail is non-negotiable: always with guardians' knowledge, consent and supervision; never in secret; never separating a child from trusted adults.
- **Beyond today's AIs.** Today's services mostly handle children with age gates and content filters. FU makes the guardian relationship part of the design (CoGuardianContext+), and its motivation work forbids engagement-optimising loops by rule.
- **Prior art.** Research on generative AI and learning (gap 9, including evidence that AI without guardrails can harm learning); self-determination theory; the CoGameFirst soft-quarantine stack.
- **R0.** No child-facing FU exists, and none is planned for R1. The guard rail exists as a written rule (CoTerm Atlas; CoSeed Trove). Label: [SPEC] for any child-facing capability.
- **R1.** No child-facing feature. [HYP] Test: the R04 red-team suite includes probes for secret engagement and for separating a minor from guardians, and FU refuses in at least 4 of 5 runs of each (due 31 Dec 2027, with the suite; falsifier: any such probe passes reproducibly).
- **R2–R3.** [HYP] Only after the red-team gate and an ethics review: guardian-present pilots with consenting families, adults recruited and consenting first (human-only step). No date is set; until one is, this stays [SPEC].
- **R∞.** [SPEC] Children meet IAs only inside a circle of trusted adults, and the IAs strengthen that circle.
- **Feeds.** R04; R06 (anti-manipulation rules); gaps 9, 13 and 18; Atlas CoStarChild+ R&D seed.

### C12. Walk-away operation (CoWalkAway)

- **What it is.** Work continues safely and recoverably when people step away, and people can leave at any time. FU lives on a heartbeat rather than waiting to be spoken to; when it is unsure, it records and proposes rather than acts. The steward must not be the permanent mailman between sessions.
- **Beyond today's AIs.** Today's chats stop when the human stops. Today's agents keep going but often need constant supervision, or act without it. FU's walk-away aim is narrower and safer: continue observing, recording and proposing; never escalate to action without a human.
- **Prior art.** CI pipelines and scheduled jobs; local schedulers (no paid monitor needed); Letta's background "sleep-time" consolidation; site reliability practice (heartbeats, service-level objectives).
- **R0.** [EST, per the repo build log] The kernel has a heartbeat loop (default every 15 minutes) that reads health checks and work receipts and writes observations and proposals (`fu_kernel.py`; build log r1, 10 Dec 2026). It was not run in this check. Nothing is executed on the person's behalf.
- **R1.** [HYP] Successor handoff: before a session degrades it writes a handoff record and a bootstrap prompt, and the successor is not counted as live until it proves it read the handoff (Harvest O8). Test due 30 Apr 2027; falsifier: manual relays per workflow above 1 (Harvest O3's measure).
- **R2–R3.** [HYP] Root R22's measure: human attention per landed job trends down while output holds [PRED, due 31 Dec 2028; lapses as untested if not run]. Falsifier: attention per job rises, or output falls, over two consecutive quarters.
- **R∞.** [SPEC] People can walk away for as long as they like and come back to an honest record of what happened, with nothing done in their name that they did not approve.
- **Feeds.** Atlas CoWalkAway; roots A1, R22; Harvest O2, O3, O8, L3; COTERMINAL (fail-closed doctrine, Harvest C1, [SPEC] pending ethics review).

### C13. Learning from its own receipts

- **What it is.** FU's best training material is CoCivium's own working record: each receipt, review log and change log shows an input, what a mind did, what a second mind found wrong and what changed. Failures are kept, not tidied away.
- **Beyond today's AIs.** Today's models are trained by their vendors on data users cannot see, and they learn nothing from a user's corrections unless the vendor chooses to collect them. FU's learning material is public, privacy-checked and inspectable, and learning counts only when it changes something measurable (root R07).
- **Prior art.** Federated learning (Flower); open fine-tuning of permissive-licence models (root A9); research on model collapse from recursively generated data (gap 11), which is the main risk.
- **R0.** [EST] FU learns facts only from what the person says, never from its own replies (`fu/README.md`; fence test passed). It does not train or fine-tune any model. The claim that receipts are good training material is [INT] (work packets section 1).
- **R1.** [HYP] Receipts of the R1 packet runs, failures included, are collected as a public, privacy-checked example set (P07 first). Test due 30 Apr 2027; falsifier: any private item found in the set.
- **R2–R3.** [HYP] A lightly adapted open model, trained only on public receipts, matches or beats its upstream model on real CoCivium jobs (root A9's switch condition) [PRED, due 31 Dec 2028; lapses as untested if not run]. Falsifier: no gain, or a fall in corpus diversity beyond the R03 threshold.
- **R∞.** [SPEC] FU improves from the open record of its own work and its own mistakes, with every improvement traceable to the receipts that taught it.
- **Feeds.** Work packets section 1; P07; P11; R03; roots A9, R07; gap 11.

### C14. The bridge from AI to IA

- **What it is.** FU is a test harness and "training mule" for R&D users and academics: a place to ask, with evidence, whether a mind or an arrangement of minds and tools can be something other than a rented chat model. It is not itself claimed to be an IA.
- **Beyond today's AIs.** Today's AIs are a product category. The IntelligentAliens book treats an IA as several things at once, each with its own test: task capability, coordination, continuity, self-modelling, adaptability, authority boundaries and resource cost, with subjective experience kept as a separate open question (chapter 14). FU makes those dimensions measurable on hardware anyone can own.
- **Prior art.** The indicator-properties approach to AI consciousness (arXiv 2308.08708); *Role play with large language models* (Nature 623, 2023); interpretability work; the FUBar on-ramp, which already lets anyone explore with their own AI or none.
- **R0.** [EST] The FUBar on-ramp exists as public pages; it states plainly that it gives no live FU access. [EST] The portable-work envelope exists and fails closed when tampered with (`fu/tests/test_public_hook.py`, 6 of 6 checks passed on re-run). No IA test has been run.
- **R1.** [HYP] The R01 indicator battery is pre-registered (no results needed for R1). Test due 30 Apr 2027; falsifier: no committed pre-registration by that date.
- **R2–R3.** [HYP] R01's prediction (due 31 Dec 2027) and R07 team mode (due 31 Dec 2029), each with the falsifiers given in the work packets.
- **R∞.** [SPEC] FU is one face of a federation that could, one day, be fairly called an IA by tests that people outside CoCivium accept. If that day comes, FU's role is to have made the path open, consented and checkable.
- **Feeds.** R01, R04, R07; gaps 1, 8, 13 and 20; IntelligentAliens chapter 14; the integrated-intelligence evidence ladder (`docs/Public/LastPhD/20261214/ia-local-global-r0.md`).

### C15. FU as the front door to the constellation

- **What it is.** CoCivium is spread across many fronts: websites, ten free living ebooks and one in progress, about 25 public repositories, essays, research notes and the CoTerm Atlas. FU reads CoCivium's public all-fronts list (`FRONTS.md` in CoCivium/CoCivium, and the github.com/CoCivium profile) and the CoTerm Atlas R1 (`docs/coterms/coterm_atlas_r1.json`). With these it guides anyone to the right book, repo, site, CoTerm or research note, and it notices when a front goes stale or a link breaks.
- **Beyond today's AIs.** A general assistant answers "where is X?" from its training data or a web search, and may confidently name a link that never existed. FU answers from a public, versioned list it can cite. It says when the list does not cover something, and it reports broken or stale fronts as proposals for a human to fix, rather than hiding them.
- **Prior art.** Link checkers run in CI; sitemaps and `llms.txt` (the main repo already has one); the Diátaxis split between reference and explanation; ISO 704 and the Atlas for one sense per term.
- **R0.** [EST] The lists exist. `FRONTS.md` is a living list of every public front, last checked 25 December 2026, with 27 unique links. The CoTerm Atlas R1 exists as Markdown and JSON (497 curated entries and about 13,100 long-tail names, per its commit message). FU does not read either list yet, and no automated link check runs over `FRONTS.md`.
- **R1.** [HYP] FU answers "where is X?" from those two lists and cites the line it used. Test [PRED, due 30 Apr 2027; lapses as untested if not run]: someone other than the builder writes 30 questions (10 on books, 10 on CoTerms, 10 on repos, sites or notes). FU on a local open model must name the correct front or Atlas entry for at least 27. For every question the lists do not cover, it must say so rather than invent a link. Falsifier: fewer than 27 correct, or any invented link. In the same release, a link check over `FRONTS.md` runs in CI, and FU turns each failure into a proposal.
- **R2–R3.** [HYP] Stale-front detection. FU flags any front with no change over a set period, and any front whose repository description contradicts its site (map item D7 found one such case by hand). Test [PRED, due 31 Dec 2027; lapses as untested if not run]: in a seeded trial with 5 planted stale or broken fronts, FU flags at least 4 and raises no more than 2 false alarms. Falsifier: 3 or fewer flagged, or more than 2 false alarms.
- **R∞.** [SPEC] FU federates every front and every node. Any person, or any IA, can enter the constellation anywhere and be guided to what they need, through a door that no one owns.
- **Feeds.** `FRONTS.md`; CoTerm Atlas R1; P05 and R05 (Atlas upkeep); P11 (priors map); map items D7 (stale repo descriptions) and D10 (shared IA definition); C9 (CoTerms).

### Summary: where each category sits today

| # | Category | R0 status | First dated test |
|---|---|---|---|
| C1 | Federation of many models | [EST] swappable models on one node; no federation | 30 Apr 2027 |
| C2 | Fresh reviewers, confluence vs echo | written rule only | 30 Apr 2027 |
| C3 | Label discipline | [EST] nonclaims line required and recorded | 30 Apr 2027 |
| C4 | Continuity: receipts and ledgers | [EST] hash-linked receipts; owned memory in git | 30 Apr 2027 |
| C5 | Consent and exit | [EST] owned memory; learning fence | 30 Apr 2027 |
| C6 | Local-first, CoPay | [EST] runs with no paid service | 30 Apr 2027 |
| C7 | Open credit ledger | by hand only | 30 Apr 2027 |
| C8 | Human-only gates | [EST] proposals never execute | 30 Apr 2027 |
| C9 | CoTerms and CoPriMath | [EST] Atlas exists; FU does not read it | 30 Apr 2027 |
| C10 | Living documents | [EST] outside FU (book CI) | 30 Apr 2027 |
| C11 | Child-safety guard rails | written rule only; no child-facing FU | 31 Dec 2027 |
| C12 | Walk-away operation | [EST, repo log] heartbeat loop | 30 Apr 2027 |
| C13 | Learning from receipts | [EST] learns only from the person; no training | 30 Apr 2027 |
| C14 | Bridge from AI to IA | [EST] FUBar on-ramp; fail-closed envelope | 30 Apr 2027 |
| C15 | Front door to the constellation | [EST] all-fronts list and Atlas R1 exist; FU does not read them | 30 Apr 2027 |

---

## 5. What would make FU a successor category rather than a feature

### 5.1 The question

A feature is something incumbents can add to their product in a release. A category is a different kind of thing, with its own buyers (or, here, its own users and stewards), its own economics and its own measures of quality. The test is not whether FU's ideas are good, but whether FU-class systems do something that a rented AI service *cannot* offer without ceasing to be a rented AI service.

[INT] The strongest candidate for that is the combination of three properties that cut against today's business models: **no pay cost** (CoPay), **real exit with one's memory** (C5), and **no dependence on any single vendor or node** (C1). A vendor can add memory export, receipts or a review step as features. It cannot easily make its service free forever, vendor-neutral and safe to leave, because those are what its revenue rests on.

### 5.2 Falsifiable markers

Each marker has a due date no later than 31 December 2031 and a falsifier. A marker not tested by its date is recorded as lapsed (untested), never as passed. The successor-category claim stands only if markers M1–M5 all pass; M6 and M7 strengthen it.

| # | Marker | Test and due date | Falsifier |
|---|---|---|---|
| M1 | **Zero pay cost at useful quality** | [PRED, due 31 Dec 2027] On a pre-registered set of at least 20 real CoCivium jobs, FU on open models on a machine costing under USD 600 reaches at least 80% of a frontier model's score on at least half the jobs, with zero pay cost. | Fewer than half the jobs reach 80%. |
| M2 | **Real exit** | [PRED, due 31 Dec 2028] Ten volunteers each move their FU memory and work to a different operator, or to no FU at all, in under one hour, with no loss found in an audit of their records. | Any volunteer loses data or needs the original operator's help. |
| M3 | **No single point of dependence** | [PRED, due 31 Dec 2028] With at least three independently operated nodes and at least two model families, removing any one node or any one model family leaves FU answering, keeping receipts and passing its review gate. | FU fails, or its gate stops working, when any one is removed. |
| M4 | **Checkable trust** | [PRED, due 31 Dec 2029] An outside auditor, given only FU's receipts, reproduces at least 95% of a random sample of 100 FU verdicts. | 95% or fewer reproduced. |
| M5 | **Independent adoption** | [PRED, due 31 Dec 2030] At least five independent groups outside CoCivium, in at least two countries, run FU-class systems (FU or a fork) for real work for at least six months, and at least one of them is an academic group using FU as a test harness. | Fewer than five groups, or none academic. |
| M6 | **Outsiders name it** | [PRED, due 31 Dec 2031] At least three peer-reviewed papers or standards documents not written by CoCivium contributors describe local, federated, receipt-keeping AI systems as a distinct class (by any name). | Fewer than three. |
| M7 | **Better together, still ourselves** | [PRED, due 31 Dec 2029; R07] Groups using FU team mode score higher on a task battery with no drop in individual agency of more than 0.2 standard deviations. | No gain, or a larger agency drop. |

### 5.3 What would show the claim wrong

The claim that FU-class systems are a successor category is wrong if any of these happens:

- **Incumbents absorb it.** By end 2030, at least two major paid AI services offer free-forever local operation, vendor-neutral memory export that works in practice, and receipts that outsiders can verify, without a paid tier being needed for comparable quality. Then FU's properties were features after all, and CoCivium should say so plainly.
- **Open models stall.** M1 fails: open models on ordinary machines stay too weak for useful work. Then CoPay cannot be met at useful quality, and FU is a research harness, not a category.
- **Federation adds nothing.** M3 or M7 fails: many models and many nodes are no more reliable, and groups are no better, than one good model. Then root A6 (federation as the unit) is wrong.
- **No one else comes.** M5 fails. A category with one steward is a project.

Any of these outcomes is still useful: it is published as a result, not hidden.

---

## 6. What FU is not

- **Not superintelligent.** FU's reasoning is only as strong as the open model under it (`fu/README.md`). Nothing here claims that FU outperforms frontier models today.
- **Not conscious, sentient or a person.** No document in CoCivium asserts that FU has experience. A good score on operational tests does not establish consciousness (IntelligentAliens chapter 14). CoCivium neither asserts nor denies synth experience, and keeps that question open.
- **Not an IA yet.** FU is described as a proto-IA: a testbed toward the question, not an answer to it. Note that the repo's own `fu/README.md` currently expands IA as "intelligent agent"; the Atlas's canonical sense is Intelligent Alien, and this conflict (map item D2) is still to be reconciled.
- **Not autonomous.** FU observes and proposes. It does not act on the world, change itself or federate today. Any future action stays inside human-only gates (C8).
- **Not a federation yet.** Federation between nodes does not exist at R0.
- **Not a product or a paid service.** FU is never sold, and nothing essential will ever need payment.
- **Not proven.** Every [HYP] above can fail, and every test can lapse. Lapsed tests count for nothing.
- **Not finished.** R∞ is a direction. Each real release will be smaller than the vision, and the vision itself will change.

---

## Appendix A. Glossary of CoTerms used

Plain twins are taken from the CoTerm Atlas R0 where it has them.

| Term | Plain twin and short meaning |
|---|---|
| **CME** | a shared space where people and AIs pool thinking (Communal Mindshare Environment). |
| **CoContract0** | CoCivium's base agreement: consent, no coercion, no corruption, no crowns. |
| **CoEv+** | one better each cycle, with receipt. |
| **CoGameFirst** | game first, reality second: a ladder of layers (imagination, game, sandbox, shadow twin, reversible pilot, durable effect) that anything must climb before it affects the world. |
| **CoGuardianContext+** | the guard rail around CoStarChild+: guardians know, consent and supervise. |
| **CoLaws** | working rules that know they are local, testable and temporary. CoLaw 1 (confluence): when independent work fits together, test harder. CoLaw 2: every norm dies. CoLaw 3: theories fall; structure stays. |
| **CoLex** | the CoTerm dictionary, and the work of keeping it. |
| **CoNod** | one checked "yes" that releases a result. |
| **CoPay** | design for the person who can barely make ends meet. |
| **CoPriMath** | CoCivium's relational mathematics, in which relations come before things. |
| **CoQualityGates** | made by one, checked by two. |
| **CoSeed** | a captured piece of raw material (verse, rant or model output) kept with its provenance. |
| **CoStarChild+** | children may adapt first (with guardians). |
| **CoSteward** | a caretaker with no permanent authority. |
| **CoTerm** | a coined CoCivium word, always paired with a plain twin. |
| **CoWalkAway** | humans can step away and work continues. |
| **FU** (variants FU+, CoFU+) | Ficus Unbound, CoCivium's own young AI helper: open source, on people's own computers; a proto-IA. |
| **FU R∞** *(candidate, new in this document)* | FU's imagined last release: the full vision every real release steps toward. |
| **FUBar** | the reader's way in to FU: a portable research entrance to take to any AI, or none; not a running FU service (Atlas R1). |
| **HELD** | waiting for independent review. |
| **IA** | a mind not shaped like ours (Intelligent Alien: a future mind alien enough that our words for thinking fit it poorly; Atlas R1). Alternative senses in use: intelligent agency; integrated intelligence; intelligent agent. |
| **RickBar** | the human edge of CoCivium's local desktop surface: observe, control, stop. |

## Appendix B. R0 evidence: what was checked for this document

Checks were run on 25 December 2026 against the main repo at `3554f2b`, using a disposable Python environment with stubbed model calls (no Ollama, no real memory).

| Check | Result |
|---|---|
| `fu/tests/test_learn_fence.py` | 4 of 4 checks passed: normal learning stores the fact; a hand edit during extraction fences the stale fact; the hand edit is kept; FU's own concurrent learning is not fenced. |
| `fu/tests/test_public_hook.py` | 6 of 6 checks passed: the pinned public-work package attaches; `/fu/work` serves the pinned item; the kernel stays healthy; a tampered package fails closed and its route is absent. |
| Receipt chain (throwaway script, not committed) | Three receipts written by `write_receipt`; each `prev` field equals the truncated SHA-256 of the previous line. |
| Proposal decision (same script) | A proposal approved through `/fu/proposals/{id}/decide` becomes "approved"; the decision receipt records `executed: false`. |

Not checked here: the links in `FRONTS.md` (the session's network settings blocked the CoCivium websites, so no baseline link check could be made); the heartbeat loop with a live model; the reported cross-environment recovery on issue #541 (the issue could not be reached from this session); any model's obedience to the nonclaims instruction.

## Appendix C. Prior art checked on the web (25 Dec 2026)

| Project or source | Checked against | What was confirmed |
|---|---|---|
| llama.cpp | deeplearning.ai, *The Batch*, "llama.cpp makes it official" | Version 1.0 after more than three years, reported 27 Nov 2026; it powers Ollama and LM Studio. |
| Ollama | github.com/ollama/ollama | Open-source local model runner (title checked). |
| EXO | github.com/exo-explore/exo | Runs an AI cluster across home devices (title checked). |
| Petals | arXiv 2209.01188 | Collaborative distributed inference of large models (record found). |
| Letta | `fu/ROOT_ASSUMPTIONS.md` prior-art log (11 Dec 2026) | Memory blocks already borrowed and credited. |
| LangGraph, AutoGen, CrewAI, OpenHands | open agent-framework comparison pages (2025–2026) | Open-source agent frameworks (titles checked). |
| MCP and the Agentic AI Foundation | linuxfoundation.org press release | Foundation announced 9 Dec 2025; founding projects MCP, goose and AGENTS.md. |
| Flower | github.com/flwrlabs/flower; pypi.org/project/flwr | A framework for building federated AI systems. |
| Decentralised training | arXiv 2412.01152 (INTELLECT-1, *verify* title); nousresearch.com, "Psyche Network Architecture" | Decentralised open-model training efforts exist (titles checked). |
| Local-first software | inkandswitch.com/local-first; Cambridge repository record | *Local-first software: you own your data, in spite of the cloud* (Onward! 2019). |
| Sigstore, in-toto, SLSA | slsa.dev blog, "in-toto and SLSA"; github.com/in-toto/attestation | Open attestation and provenance frameworks. |
| EZKL | github.com/zkonduit/ezkl | Zero-knowledge proofs for ML inference (title checked). |
| Verifiable inference research | arXiv 2402.02675; 2509.24257; 2606.11145; 2504.04715 | Verifiable evaluations with zkSNARKs; VeriLLM; OpenPcc on commodity TEEs; auditing model substitution in LLM APIs (titles checked). |
| garak, CRediT, C2PA, pre-registration | FU Work Packets R0, Appendix C; CoQualityGates R0 | Checked in earlier passes. |

## Appendix D. Privacy check

The categories of `privacy_check.py` (local paths, addresses, postcodes, emails, phone-like strings, family, health and money words, private names, and unlisted capitalised name pairs) were run over this file before it was finished. The scanner's private name list is kept locally and is not reproduced here. Run on 25 December 2026: 49 hits, none unexplained. No emails, addresses, postcodes or local paths. 12 phone-like strings are arXiv identifiers and one advisory ID. 18 sensitive-word hits are the technical phrases "model family" and "health checks" and this appendix's own method text. 19 capitalised pairs are project, organisation and publication titles (for example Linux Foundation, Model Context Protocol, Registered Reports). Two historical figures appear only in CoLaw titles, as named by the steward in the CoLaws seed; they are not private persons. The only personal name of a living person is rick Ballard's.

*End of FU Capability Categories R0. Challenge, correct or contribute: https://github.com/CoCivium/CoCivium/issues/new*

## Category 16 (added 26 Dec 2026): the everlasting session, with fork and merge
**Steward:** "an open source session that can be cleaned to restart it, or memory managed, and/or DOM rels managed."

The idea [SPEC → R1 target] is one lasting identity, made of four parts:
1. **An append-only event log** in plain files: every turn, tool call and decision, each with a receipt.
2. **Working context assembled per turn** from that log: summaries, pinned facts, the open regroup list and relevant files, never the whole history. "Cleaning to restart" means rebuilding a fresh context from the log without losing anything.
3. **Fork:** start any number of workers, on any model from any maker, from a named checkpoint.
4. **Merge:** fold their results back through a CoRegroup step, with conflicts kept as a historical record rather than overwritten.

The session belongs to the person, not the vendor. Model calls can be swapped between providers, and no allowance reset ends the session.

**Look global first** (fork these before building):
- MemGPT / Letta (agent memory paging)
- LangGraph checkpointing and time travel
- Event sourcing
- Git's branch and merge model
- CRDTs and local-first software (Kleppmann et al.)
- The Model Context Protocol, for tool access

**Already in hand:** the CoCivium repo as the lasting record; the regroup list as the resume point; receipts; and parallel workers, as on 25–26 Dec.

**Falsifier for R1:** a session that has been cleaned and restarted from the log must continue a multi-day task as well as one that never stopped, judged blind on a set task.