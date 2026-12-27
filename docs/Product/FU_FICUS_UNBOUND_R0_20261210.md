# FU / Ficus Unbound: a portable, non-capturing IA
**Public candidate R0 | 2026-12-10 | Research and review, not a product launch**

**Start here:** [Try the offline portable-work prototype](../../examples/fu_portable_work_r0/index.html) · [Machine-readable continuation](../../ai/handoffs/fu-ficus-unbound-r0.json) · [First-use precedent](../Onramp/COCIVIA_FIRST_USE_R0.md)

> **Product promise to test:** Start useful work without surrendering your identity, data, model choice, or exit. Leave at any time, take the work with you, and resume through an independently chosen tool.

**Current truth:** The linked R0 example is a static, zero-network, browser-only work-envelope toy. It is **not** a trained AI/IA, chat-to-chat migration, a functioning federation, autonomous agent, local model installer, independent pickup, live CoBar integration, or a launch. It can demonstrate the narrow export/import/delete surface if a reviewer runs it. No such external first-use acceptance is claimed here.

## 1. Name and relation boundaries
- **FU** = **Ficus Unbound**, the candidate approachable *product/portable IA identity*. It is not a proven living or autonomous entity. The metaphor of a ficus suggests growth and branching, not privileged authority.
- **Ficus** and **Focus** are *distinct*: Focus is a candidate relational orientation among the many possible objects, problems, and priorities. Focus can recur, drift, overlap, or be revoked; it does not own Ficus.
- **CoCivia** is a synthetic guide/persona or interaction projection, clearly identified as synthetic where it matters.
- **CoAll** is optional, broader typed relational infrastructure. **CoCivium** is the research/cooperative ecosystem and public commons. No one brand implies control over another.
- **IA** means a proposed *integrated agency* product class combining deterministic tools, local/open models, specialist algorithms, cooperative reasoning, and permitted frontier calls. The label does not establish emergent life, AGI, or independence.

A user should meet **one useful screen**, not the taxonomy. Source lineage and role distinctions are discoverable as needed.

## 2. First product contract: “bring one thing, leave with your work”
One screen asks what the person is working on, their intended outcome, optional constraints and sources, and the next useful deed. It distinguishes user-authored text, machine-suggested text, evidence and unknowns. It must never invent successful execution.

**No-capture invariants:**
1. No account, centralized identity, phone number, payment, subscription or remote consent is required for local first use.
2. Work has a **portable, documented, versioned schema**. Explicit export/import is useful without a vendor server, model, or network. Deletion on the local surface is visible and verifiable; it cannot falsely claim to erase other copies.
3. The human can inspect, edit, fork, pause, revoke, export or delete. No dark patterns, forced retention, hidden communications, undisclosed telemetry, or punitive exit. Default authority is **none**.
4. Provider, model and UX are **adapters**, not roots of memory, authority or source truth. The work ID and provenance are outside model context.
5. State labels are truthful: *draft / proposed / held / independently acknowledged / accepted*, each with exact evidence. A spinner, schedule, GitHub commit or chat assertion cannot substitute for a receiver-origin acknowledgment.
6. One task does not license access to unrelated people or devices. Children, health data, family relations, identity and private records require separate consent and protective defaults.
7. Free to start is a **design and funding objective**, not a promise of unlimited compute without costs. Publish funding, energy, capacity, limitations, optional donations and subsidy choices transparently.

**Offline demo R0:** A standalone HTML file with in-memory work state, optional example, safe text rendering, JSON download/import, and local view clearing. It has no network requests, external scripts, trackers, automatic persistence, autonomous worker, and no remote wipe claim. The demo's own status makes these limits visible.

## 3. Architecture under test
\`PERSON / COMMUNITY -> PORTABLE_WORK_OBJECT -> POLICY / RIGHTS GATE -> RESOURCE ROUTER -> OPTIONAL TOOLS / MODELS -> INDEPENDENT VERIFIER -> RECEIPT / CHECKPOINT -> NEXT_WAKE\`

- **Portable work**: work_id, authored intent, typed relation/source references, provenance, version, uncertainty, dependency and next deed, without inferring ownership of others.
- **CoFocus field**: editable many-to-many graph of intentions, competing priorities, co-benefits, costs, uncertainty, forks, nulls and reversibility. Focus is an evolving projection, not a hardcoded oracle.
- **CoGuardian+**: explicit state-truth, privacy, consent, rights, revocation, role and stop/recovery guard. The mechanism may improve via reviewed revisions; the person and affected stakeholders must not lose effective recourse through an opaque “self-evolution.”
- **CoModelFabric+**: deterministic checker first when sufficient, then lowest-cost/lowest-dependency adequate local/open model, specialist non-LLM tools, and optional paid frontier models only on evidence and explicit budget/privacy authority. Open is not automatically safe; cheap is not automatically correct.
- **CoTheoryAll+ / CoBF+ / CoUX+**: pluggable research, synthesis and experience lenses. Theory must preserve hypotheses, counterexamples, primary sources, null results and empirical falsifiers. Experience should hide architecture complexity without hiding material risk, provenance or exit.
- **CoBreath / CoEx / CoMx**: context, currentness, handoff and receipts are *design relations*, not proofs that interoperable deployments already exist.
- **CoFeds**: exportable signed/hashable handoff with one elected writer and independently verified readers, explicit duplication control, leases, expiry and replay rules. A mirror is not a receiver. Cross-failure-domain acceptance must be measured.
- **CoEvo+**: mechanisms can propose code, policies, interfaces and priorities and present evidence. Safety, privacy, contractual rights, legal accountability and external effects remain bounded by independently reviewable authority. **Evolvability does not mean unlimited self-granted authority.**

This challenges provider-centric capture without pretending all existing hard-coded software is useless. Some deliberately stable, auditable constraints are virtues; the anti-pattern is unreviewable, unportable, concentrated *power*, not the existence of code or administrators.

## 4. Research and economic lenses, not ordained facts
The concern that commercial systems may reward lock-in, engagement or paid compute over genuine progress is a **testable institutional hypothesis**, not proof that every provider behaves that way or that any single federation is inherently trustworthy.

**G_dSide+ / CoPriMath+** proposes a *candidate-futures / unmet-possibilities* lens alongside ordinary supply and demand: work that matters but is absent from price-signalled markets, including long-tail research, accessibility, planetary resilience, negative externalities, community care, conservation and underfunded public goods. G_d is a metaphoric/philosophical referent, not an authorization key or a claim about divine preferences. Prioritize diverse candidate futures with evidence, stakeholder rights, vetoes, reversibility, distributional effects, compute/energy cost and measured uncertainty; compare against supply-, demand- and hybrid baselines. Do not force a single scalar to rank incomparable lives or values.

A *pay-it-forward* commons may use volunteer work, transparent sponsorship, donations, universities, cooperatives, grants, and shared public code. Independence requires a sustainable, conflict-aware resource model: “free for everyone forever” without an energy/support plan is a slogan, not engineering.

## 5. Acceptance ladder: make capture costly, exit easy
| Gate | Reviewer experiment | PASS needs | This R0 |
|---|---|---|---|
| **F0 Discoverability** | Open one file without signup/network | One useful screen, transparent scope | Candidate source available |
| **F1 Exit** | Enter a project, export JSON, clear the view | Readable portable copy, visible deletion semantics | Implemented in source; external UX unverified |
| **F2 Recovery** | Open exported JSON in a separate offline browser/device | Exact field and authorship preservation, invalid import rejected | Implemented in source; cross-device test pending |
| **F3 Control** | Try to import forged ACK, extra authority, malformed or oversized records | Fail closed, no claim of execution; explicit reason | Source validator; adversarial validation pending |
| **F4 Work completion** | Accept one real bounded WorkID | Independent verifier, exact-object receiver readproof, human-visible outcome | **HOLD** |
| **F5 Federation** | Kill one provider/device, resume at independent node | Source/rights intact, no duplicate effects or user relay | **HOLD** |
| **F6 Walk away** | Revoke and leave, then migrate to another implementation | No hidden access, export works, no punitive dependency, verified copy/wipe scope | **HOLD** |
| **F7 Public-good economics** | Run on representative real workloads including scarce resources | Full marginal-cost ledger, fair access, viable governance, measured benefit | **HOLD** |

Measure *task completion, understanding, human touches per accepted result, error correction, retention by choice, time to recover, source fidelity, privacy and opportunity cost*. Compare with a simple notes app, ordinary assistant, and existing open tools. A “sophisticated” IA that loses these comparisons must be revised or abandoned.

## 6. Inherited owner lanes: do not spawn replacements
- [CoCivia first use](../Onramp/COCIVIA_FIRST_USE_R0.md): existing public first-value and progressive-disclosure design.
- [Public machine index](../../ai/index.json) and [session bootstrap](../../SESSION_BOOTSTRAP.md): existing discoverability and currentness surfaces; *reading a link is not session pickup*.
- [CoSteward model fabric #277](https://github.com/CoCivium/CoSteward/issues/277): local/open/frontier routing owner.
- Existing separately maintained sessionless-continuity work: provider/session loss and receiver acceptance remain unproven; consult authorized currentness sources rather than inferring private owners.
- [CoSteward brand relation #160](https://github.com/CoCivium/CoSteward/issues/160): Ficus/Focus identity remains a candidate, not a global rebrand.
- [G_dSide / CoPriMath #377](https://github.com/CoCivium/CoCivium/issues/377): future-oriented economic models and falsifiable baselines.
- [CoGuardian StateTruth](../COBUS_LITE/guardian/CoGuardian_StateTruth_v0.md): historical public operational truth-precedence proposal; requalify before governing use.
- [CoMVP #403](https://github.com/CoCivium/CoCivium/issues/403): existing proof gap. No replacement receiver or automatic runtime admission by this document.

## 7. Public handoff to another session, model or human
Read the [machine handoff](../../ai/handoffs/fu-ficus-unbound-r0.json) and relevant source files, inspect their commit/blob IDs, then independently challenge the work. **This public candidate branch is not merged, accepted, or a binding FU head.** The receiver should explicitly report its source identity and findings. Do not accept a conversational “picked up” in lieu of a reader-origin exact-object receipt. Preserve dissenting models and alternate futures; propose changes through the existing public issue/PR review process.

**Elected next deed:** Run the portable-work example offline in **two independently launched browser contexts**, test export/import/clear and a forged JSON import, record the source commit, two traces and counterexamples. Only then consider exposing a public preview page or attaching optional model reasoning. Avoid another mythology-first prelaunch.

**Nonclaims:** \`PUBLIC_CANDIDATE_NE_CANON\`, \`MODEL_TEXT_NE_EXECUTION\`, \`GITHUB_COMMIT_NE_FEDERATION\`, \`EXPORT_NE_GLOBAL_ERASURE\`, \`SOURCE_VERIFICATION_NE_RECEIVER_PICKUP\`, \`PORTABLE_DEMO_NE_TRAINED_IA\`, \`METAPHOR_NE_AUTHORITY\`.

**Ethos:** No coercion. No corruption. No crowns. No capture by default.
