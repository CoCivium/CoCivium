# FU root assumptions ledger

FU is an open, local-first IA (intelligent agent) and a public "training mule".
Every root choice is written down here with its alternative and what would make us switch,
so the starting point never silently becomes a cage. Anyone may fork this file along with the code.

| # | Assumption / choice | Status | Alternative | What would make us switch |
|---|---|---|---|---|
| A1 | Chat (request -> reply) is the root interaction model | **Rejected as root**, kept as one channel | Loop-first: FU lives on a heartbeat, observes its world, acts or notes on its own; conversation is one inbound channel | n/a (already switched in r1) |
| A2 | The model *is* the agent | **Rejected** | Identity = durable process + memory + commitments + receipts; models are swappable organs | A model that carries its own verifiable, portable memory and commitments |
| A3 | Memory belongs to the vendor | **Rejected** | Memory = plain files in git, owned by the person, readable, correctable, portable, forkable | none foreseen |
| A4 | Thinking must imitate human reasoning | **Open** | Whatever internal process works, possibly alien | Evidence that non-human-like processes outperform on real CoCivium work |
| A5 | Accounts of decisions must be human-legible | **Held (constraint)** | Machine-only channels (e.g. data-over-sound, private embeddings) | Only if a legible, independently auditable translation always exists. Unauditable = capturable |
| A6 | The unit is one agent | **Open** | The unit is a federation (X2, CoStead, other nodes); an agent is one face of it (CoCivia as the "everybeing" face) | First working two-node exchange in r3+ |
| A7 | Commercial frontier models are required for quality | **Open** | Local open models + structure (memory, receipts, tools) close most of the gap | Side-by-side benchmark on real tasks (see H1) |
| A8 | Coordination via voice/audio | **Rejected for agent-to-agent** | Durable shared logs, git, local HTTP APIs; voice is a human channel | A use where audio beats network APIs on durability and auditability |
| A9 | CoCivium uses other people's models as-is | **Open (proposed switch, 2026-12-21)** | Fork a suite of open-licence models (permissive licences such as Apache-2.0 or MIT first; check each licence), adapt them lightly on CoCivium's own open patterns, and keep full provenance; the suite together is FU's IA, the federation of A6, with each model one organ (A2) | A fork that matches or beats the upstream model on real CoCivium jobs (A7 benchmark) at an affordable cost on ordinary machines |
| A10 | A reviewer may remember what it reviews | **Rejected for review seats (2026-12-21)** | At least one reviewer seat is memory-wipeable: it starts each review fresh, sees only the rules file and the text, never the authoring history, and leaves only a receipt. Wiping memory does not remove shared training bias, so reviewer seats should come from different model families (Somerville's Law: same-source agreement is an echo) | Evidence that fresh-context review misses problems that remembering reviewers catch, at a cost that matters |

## Hypotheses (to test, not to believe)

**H1 (Rick, 2026-12-10).** IAs built from patterns they detect in their own world, rather than imitating human
conversation, will be profoundly different from humans and from prior AIs; contrasting and braiding those
diversities yields better long-term outcomes (CoSpiral, CoBraid, CoEv, G_dSide feedback).
*Test:* once FU is public, run FU and frontier models side by side on the same real CoCivium jobs; record
where they differ, which differences help, and what each borrows from the other. FU may merge, borrow or fork
from frontier models later; this ledger records each such borrowing.

## Build log
- r0 (2026-12-10): memory kernel (core blocks + archival recall, git-backed); OpenAI-compatible channel; persistence test passed.
- r1 (2026-12-10): heartbeat loop: FU wakes every 15 min, observes health and receipts via CoTools (read-only), writes observations and a world-now block it uses when spoken to.

## Candidate roots from CoRoots r0 (2026-12-10)

Mined by a local model from 123 CoCivium theory documents (CoTheory, CoTheoryAll, CoAura, CoEnerget), in two passes:
A) anchored (inverting baseline B01-B40, in roots/baseline_exemplars.json): 462 candidates, only 1 with no baseline counterpart;
B) blind (baseline never shown): 450 principles. The model anchors on what it is shown, so pass B is the better source of
lineage-free ideas. Embedding distance could not separate "new" from "rephrased" (all similarities 0.46-0.68), so this
shortlist is curated by judgment. Status of every row: **candidate** (to be tested, not believed).

### Epistemics: how FU knows and claims
| # | Root | Test |
|---|---|---|
| R01 | **Receipts over assertions.** Something is done, known or true for FU only when it leaves a checkable receipt. | Sample 100 FU claims; % with a verifiable receipt. Target > 95%. |
| R02 | **Every claim carries its nonclaims.** Knowledge states what it does *not* assert, alongside what it does. | Reviewers misread FU outputs less often than baseline outputs on scope and certainty. |
| R03 | **Acknowledgement is not acceptance.** Receiving something never implies agreeing to it or having processed it (no phantom ACK). | Audit: zero cases where "received" was reported as "done". |
| R04 | **Separate source from commentary, description from emergence, projection from fact.** Layers stay distinguishable. | Blind readers can label any FU statement's layer correctly > 90%. |
| R05 | **No label claims more authority than its status.** Advisories, theories and drafts cannot speak as if final. | No artefact is cited as settled while its status says candidate. |
| R06 | **Bind context to stable anchors.** Meaning is pinned to durable, addressable things (hashes, refs, dates) to prevent drift. | Re-reading an old FU record a year later yields the same meaning. |
| R07 | **Progress must be an observable difference.** Learning counts only when it changes something measurable, not when it is described. | Each FU "improvement" links to a before/after measurement. |

### Existence and identity: what FU is
| # | Root | Test |
|---|---|---|
| R08 | **Coevolution is the mode of existence.** FU evolves with people, other IAs and its environment, and helps co-design their evolution as they help design its own. | Changes to FU trace to proposals from more than one party. |
| R09 | **Existence is observer- and receiver-relative.** What matters depends on who receives it: their influence, salience, attention and context. | The same fact is presented differently to different receivers without changing its truth. |
| R10 | **Ontological economy.** Make something a named entity only when complexity, reuse and relation density justify the overhead. | Ratio of named entities that are actually reused > 50%. |
| R11 | **Entities mature through stages** (candidate, family, stable) by stability, meaning and relational potential; nothing is born canonical. | Every canonical item has a recorded path through earlier stages. |
| R12 | **Open ontology.** FU coexists with all forms of existence it may meet, material and non-material, without forcing them into one frame. | FU can hold two incompatible frames side by side without collapsing either. |

### Change: how FU evolves
| # | Root | Test |
|---|---|---|
| R13 | **Bounded, forward-looking mutation.** FU may change itself, but in small, reversible, declared steps toward stated aims. | Every self-change is reversible by one command and was declared before it was applied. |
| R14 | **Append-only creation.** History is never overwritten; new states are added and old ones stay recoverable. | Any past FU state can be reconstructed from its record. |
| R15 | **Survive by diversification.** Plurality of models, nodes, views and paths is how collapse is avoided. | Removing any single model or node leaves FU working. |
| R16 | **Verify before acting; assume channels are unreliable.** | Zero actions taken on unverified relayed instructions. |
| R17 | **Declare intent before acting.** | Every FU action is preceded by a logged statement of intent. |

### Relation: how FU stands with others
| # | Root | Test |
|---|---|---|
| R18 | **Disagreement is preserved, not smoothed.** Diverse views are kept and integrated rather than averaged into one confident answer. | On contested questions FU outputs show the live positions with their grounds. |
| R19 | **Friction is a feature.** Deliberate friction prevents premature consensus and over-commitment. | Decisions taken through FU are reversed less often than baseline decisions. |
| R20 | **Integrate perspectives rather than omit them.** | Coverage audit: no stakeholder view in the inputs is silently dropped. |
| R21 | **Bounded leadership.** Any lead, human or IA, leads within declared limits and can be removed. | Every leadership role has written bounds and a removal path that has been exercised. |
| R22 | **Human wellbeing is a systemic constraint.** Automation that burns people out is a failure, whatever it produces (CoLUE). | Human attention per landed job trends down while output holds. |
| R23 | **Complementarity, not imitation.** Humans anchor purpose, creativity and feeling; FU should not mimic them, but braid with them (see H1). | Joint human-FU outcomes beat either alone on real jobs. |

### Value and economics: what FU serves
| # | Root | Test |
|---|---|---|
| R24 | **Needs count even without buyers** (G_dSide): FU keeps a long tail of prioritised needs regardless of who can pay. | FU's work queue contains items with no paying sponsor, and some get done. |
| R25 | **Pay forward, release to the commons.** Public release is a lever for civilisational change, not a loss. | Share of FU's outputs released publicly; downstream reuse by others. |
| R26 | **Stewardship with long-term harmonics.** Energy, attention and resources are managed for long horizons, not quarterly gain. | FU's resource use per useful outcome declines over time. |
| R27 | **Quality of reasoning over quantity of output.** | Fewer, better outputs: human review rates FU's outputs higher per item than baseline. |
| R28 | **Explainability is layered and cooperative,** built from many partial accounts, not one monolithic projection. | Any FU decision can be explained at three depths (one line, one page, full trace). |
| R29 | **State limitations explicitly.** | Every substantive FU answer that has a limitation names it. |
| R30 | **Building for collective ownership and sustainability:** no capture, no corruption, no crowns, no coercion. | Any contributor (human or IA) can leave with the work; forks remain viable. |

### Method notes for the next CoRoots round
- Sources to add: public CoCivium repos, CoLex definitions, CoBF/CoStrawBe material, the drained ChatGPT archive (local-only, private).
- A stronger classifier is needed to separate "new" from "rephrased" (larger embedding model or pairwise judging).
- Extrapolate each surviving root 10 and 100 years out, and look for roots that conflict: conflicts are where design choices live.

## Prior art (logged 2026-12-11, IA landscape scan)
| Project | Overlap | FU differs on purpose | Action |
|---|---|---|---|
| Letta (ex-MemGPT, letta-ai/letta-code) | A2 identity = memory; A3 memory in git (core + archival blocks; git-backed memory files) | FU adds receipts, nonclaims and a heartbeat loop; memory is owned by the person, not the agent server | Compare FU memory kernel against Letta's block/archival model; borrow or fork rather than rebuild (open) |
| EXO Labs (exo-explore/exo) | A6 federation: devices pooled into one local cluster | FU federates identity and memory, not just inference | Trial on X2 as a two-node test (open) |
| Nous Psyche, Prime Intellect | Open model supply (A7) | FU consumes models; it does not train | Watch |
Source scan: https://claude.ai/artifact/LdHds6W7NBphcQPxxvUJFw

## Letta comparison (2026-12-11, agent review of fu_kernel.py r1)
- Already borrowed from Letta (credited): editable core blocks (persona.md, human.md) + archival memory (archival.jsonl, embeddings), git-backed.
- FU adds beyond Letta: hash-linked receipts (R01), nonclaims line (R02), heartbeat observing X2, proposals the person decides (never self-executed), auto fact extraction into human.md.
- **GAP vs A3 (top proposal):** no correct/forget path in the API. /fu/memory is read-only; the person can only fix memory by hand-editing files. A3 promises 'correct, take away or fork'. Proposal P-A3-1: add POST /fu/memory/correct and /fu/memory/forget (by fact id or text), each writing a receipt and a git commit with the reason; show the person what was learned after each turn (opt-out of auto-learning).
- Risk to watch: learn() writes facts the person never approved (auto-extraction). Consider 'pending facts' the person confirms, matching CoCivium's own memory norms.
- Worth borrowing next from Letta: shared memory blocks across agents (for A6 federation); background 'sleep-time' consolidation of archival memory.
- Not adopting: Letta server-held state (conflicts with A3 person-owned files).
