# The Session You Own

## Continuity and portability beyond vendor lock-in

rick Ballard, CoSteward the least, CoCivium (github.com/CoCivium). Draft 0.1, 26 Dec 2026.

---

**Contribution statement.** The ideas, research direction and core hypotheses come from rick Ballard's 26.5 years of R&D. This draft was written by Claude (Anthropic) for his revision, drawing on CoCivium's public materials. Credit stays open to all contributors, past and future. rick Ballard directs this work, reads and edits it, often after a draft is public, and answers for it (his statement, 31 December 2026). [Nobody types alone any more](../Credits/WHO_MADE_THIS_R0.md).

---

## How to assess this paper

This framework is offered beside, not in place of, any university's or journal's criteria. It is open: anyone may use it, adapt it or reject it. It asks six questions. A reviewer may score each 0 (absent), 1 (partial) or 2 (met), with one sentence of reasons. The scores are for discussion, not a pass mark.

1. **Originality relative to the named prior work.** Does the paper name the strongest existing work on its question and say plainly what it adds? A new name for an old idea earns nothing.
2. **Falsifiability.** Does every hypothesis state what observation would count against it, and how someone could make that observation?
3. **Evidence actually presented.** What evidence does the paper itself contain, as distinct from evidence it proposes to gather? A study design is not a result.
4. **Honest labelling.** Is each claim labelled by status ([EST] established in the cited literature, [HYP] a hypothesis with a stated falsifier and test, [INT] an interpretation or way of reading, [SPEC] speculation with no test yet), and does each label match the support given?
5. **Usefulness to others.** Could another researcher use a method, distinction, test or design from this paper without adopting its vocabulary?
6. **Contribution transparency in AI-assisted work.** Does the paper say who or what contributed the ideas, the drafting, the sources and the checking? Can a reader tell where the human contribution lies?

This paper sets out a research programme. It does not report results.

---

## Abstract

Work with AI assistants accumulates in sessions. In single-vendor products the session lives on the vendor's servers, in its format, behind its usage caps. This paper argues [INT/HYP] that a local, open-source agent environment can supply continuity and portability that such products do not. Its example is FU, CoCivium's open-source prototype: memory in plain files, an append-only log with receipts, swappable models, and planned fork, merge and federation. The paper is fair to the other side: vendors are adding memory import and open protocols, and law pushes toward portability. It separates portable *context* from portable *capability*; frontier reasoning stays rented. It names what the claim rests on, three inversions, a falsifier and a blind continuity test, and states a dying norm: "Your context belongs to the platform." No test has been run. In plain words, it would be wrong if work restarted from a person's own files came out clearly worse than work that was never interrupted.

---

## 1. The problem

A multi-day task builds up state: decisions, attempts, files, preferences. Three things can break it.

**Session limits.** Past a finite context window, products drop or summarise older material by rules the person does not set [INT].

**Caps and outages.** Metered services pause at usage caps. CoCivium recorded that its own work stopped whenever a vendor cap was hit in December 2026 (CoCivium, 2026b, card CS-32): one project's experience, not a measurement.

**Exit costs.** Leaving a vendor means leaving the session. Exports carry records, not a working session [INT]: ChatGPT's export is a ZIP file with conversations in JSON; its help page does not say whether saved memories are included (OpenAI, 2026). Switching costs give a vendor power over existing customers, and firms compete hard for the market before using it (Farrell and Klemperer, 2007) [EST].

rick Ballard reported rebuilding a rented AI stack's schedulers from externalised storage alone, with matching hashes (rick Ballard, RickPublic, 2026-10-06). The post calls itself "public but NOT validated": motivation, not evidence.

## 2. The session you own

### 2.1 Context and capability, separated [INT]

A session has two layers. The **durable layer** is everything that should outlast one model call: the log, memory, commitments, files and open questions. The **capability layer** is the model that reasons over that material on a given turn. Single-vendor products bundle the two. The proposal: the person owns the durable layer, and the capability layer becomes a changeable supplier. Portable context is not portable capability. The hardest reasoning will, for now, be rented (section 5).

### 2.2 FU's design, and what exists

FU's design note sets out the pieces (CoCivium, 2026a):

- **Person-owned memory in plain files.** [EST, builders' check] Core blocks plus an archival JSON Lines file in a local git repository.
- **An append-only log with receipts.** [EST, builders' check] A receipt for every reply, heartbeat, proposal and decision, each carrying a hash of the previous line; three chained receipts were checked. They are not yet signed or anchored, so they reveal accidental change, not a determined rewrite (rick Ballard, 2026b).
- **Swappable models.** [EST] Each model is set by an environment variable. R0 calls only local open models.
- **Context assembled per turn.** [SPEC → R1 target] Category 16, added on 26 December 2026, describes "the everlasting session": working context rebuilt each turn from the log, "never the whole history." *Cleaning to restart* means rebuilding a fresh context from the log without losing anything.
- **Fork and merge.** [SPEC → R1 target] Workers on models from different makers start from a named checkpoint; their results are folded back through a reconciliation step (CoRegroup) that keeps conflicts as history.
- **Federation via CoStax+.** [SPEC] CoStax+ is a CoCivium working name, still marked "possible" in its own term atlas, used here for a stack of person-run nodes that share work. No such fleet exists; FU does not federate at R0.

The note puts it plainly: the session "belongs to the person, not the vendor," and "no allowance reset ends the session" (CoCivium, 2026a, category 16).

### 2.3 Fair to the vendors [EST]

Vendors are moving the same way. In March 2026 Anthropic opened memory to free users with an import tool: a prompt run in another chatbot, whose answer is pasted into Claude's memory (MacRumors, 2026). In December 2025 Anthropic, Block and OpenAI contributed MCP, goose and AGENTS.md to the Linux Foundation's new Agentic AI Foundation, "a neutral, open foundation" (Linux Foundation, 2025). [INT] Portability is becoming a competitive feature, so open tools cannot claim it alone. The claim is narrower: a vendor grants portability and can narrow it later; a person-owned log starts with it.

### 2.4 The law points the same way [EST]

The GDPR gives a right to receive personal data "in a structured, commonly used and machine-readable format" and pass it to another controller (European Union, 2016, Article 20). EU guidance reads this as covering provided and observed data, not data the controller inferred (Article 29 Working Party, 2017). The Digital Markets Act requires designated gatekeepers to offer effective data portability, "including by the provision of continuous and real-time access to such data" (European Union, 2022, Article 6(9)), and free interoperability with certain features (Article 6(7)). [INT] Neither was written for agent sessions, and whether any assistant falls within the DMA is for regulators. A person-owned log meets the direction by construction.

## 3. Hypotheses

**H1, continuity survives a clean restart (the R1 test) [HYP].** A session cleaned and restarted from its log continues a multi-day task as well as one that never stopped, judged blind.
*Falsifier:* blind judges rate the restarted arm worse than the continuous arm by more than a pre-registered non-inferiority margin (half a point on a 7-point scale; the unit of analysis is the task, not the judge).
*Diagnostic, not falsifier:* judges also guess which arm was restarted. Chance is 50% with two arms and 33% with three, and the report states which applies. Detecting a restart is not by itself a loss of quality: a restarted session may be detectably different yet just as good. A detection rate well above chance is reported as a finding about *how* restarts show, not as failure of H1.
*Test:* section 4. Category 16 sets no date; this paper proposes 30 April 2027, the date of FU's other R1 tests.

**H2, context moves between model families [HYP].** Replaying a half-finished task's log into a model from another maker loses no more quality than the gap between the two models on fresh tasks of the same kind.
*Falsifier:* the hand-over loss exceeds that gap by more than the H1 margin, showing the context is bound to the model that wrote it.
*Test:* a third arm in section 4. To separate a mismatch between models from a poor summary, the swap is run in both directions (A to B and B to A). Each model also gets fresh-task controls under the same context and token budget and the same task set. A loss that appears only in one direction points to the model; a loss in both points to the hand-over record.

**H3, real exit [HYP].** Ten volunteers each move their FU memory and work to another operator, or to no FU at all, in under an hour, with no loss found in an audit: marker M2 in FU's design note, due 31 December 2028 (CoCivium, 2026a).
*Falsifier:* any volunteer loses data or needs the original operator's help.

**Two claims, two falsifiers.** This paper makes a technical claim and a market forecast, and they fail differently.
- *The technical claim* (owned sessions keep work going across restarts and models) fails if H1 or H2 fails.
- *The market forecast* (vendors will not offer this themselves) expires if, by the end of 2030, at least two major single-vendor assistants offer full session logs in an open format, verified replay into rival models, and exit that passes the H3 audit. That would not mean local continuity failed. It would mean the need was met another way. That outcome would be welcome, and CoCivium should say so plainly.

## 4. Test design for H1 and H2

A design for review; nothing has been run.

- **Tasks.** Twenty pre-registered tasks, each needing at least three working days (for example, revising a long document against reviewer comments), each with a rubric fixed in advance.
- **Arms.** (A) *Continuous:* one session left running, with the harness's own context management; human input is scripted from the same brief in every arm. (B) *Clean restart:* context discarded at each day boundary and rebuilt from the log alone. (C) *Restart with model swap:* as B, alternating model families. A and B use one model.
- **Judging.** Three judges per task, unconnected with CoCivium, score outputs blind to arm, and guess which came from a restarted session.
- **State the harness must show.** Each arm logs explicit states for lost context, rollback and unknown state; any dropped modality (an image or file the next model could not read); any denied network egress; and whether a paid route was needed. A run that silently fell back to a paid service is recorded as such.
- **Receipts.** Prompts, model versions, rubrics and hashes are published, so anyone, vendors included, can re-run the test. Session logs are published only for synthetic tasks, or as redacted artefacts with the participant's consent. No real user's data is published.

## 5. Turtles and inversions

### 5.1 What the claim rests on [INT]

1. **Frontier models.** Hard reasoning still calls rented models; owning the log does not own the mind that reads it.
2. **Hardware.** Local models need enough memory; local logs need disks that do not fail silently.
3. **Open-model progress.** Since January 2026 the most capable open-weight models have lagged closed frontier models by about four months on average (Epoch AI, 2026a). Laptop-sized open models took 11.2 months on average to match the frontier, a gap that widens over time (Epoch AI, 2026b) [EST]. Their makers' release policies can change.
4. **The person's own security skills:** encryption, backups, keys, updates. Most people do not practise them.

### 5.2 Inversions

**What if open models never close the gap? [INT]** The claim shrinks but survives: the person owns the context, rents the reasoning and can switch landlords, so a cap becomes a downgrade, not a loss (H2). Hope of a self-sufficient personal stack does not survive, and rationed minds (section 6) remain.

**What if local storage is less secure than a vendor's? [INT]** For many people it will be. The answer is to separate *ownership* from *custody*, as Solid does: personal data stores hosted by a provider of the person's choice and movable between providers (Sambra et al., 2016). If person-owned logs suffer more breaches than vendor-held sessions, at matched user populations, the design has moved risk onto those least able to carry it.

**What if fragmentation costs outweigh lock-in costs? [INT]** Lock-in has a twin: incompatible "open" formats. Firms likely seek incompatibility too often (Farrell and Klemperer, 2007); open projects can too. The defence is CoCivium's "look global first" rule: plain text, JSON Lines, git, MCP, PROV-style receipts, no new formats. The test is cost: if keeping an owned session costs a typical user more hours a year than switching vendors would, the design fails on its own terms.

## 6. The dying norm, and the rationed-minds card

*The Order of Collapsing Norms* lists twenty breaking assumptions (CoCivium, 2026b). This paper proposes a candidate, not one of the twenty, in the book's format.

- **The norm:** "Your context belongs to the platform." What an AI service learns of you and your work stays with it; leaving means starting again.
- **Date range [INT, our judgement]:** Earliest 2026 / Central 2030 / Late 2035. "Central" means most regular users in connected countries could move a multi-week working context to another provider in under an hour.
- **How it dies** [EST for the first two steps, INT for the order]. Partial exports appear; rivals build imports to win switchers; shared protocols free tools from any one model; person-owned logs make each vendor one reader among many.
- **What would push it later.** What Doctorow (2025) calls enshittification: platforms serve users first, then extract from them once they are locked in. [INT] Today's import tools may be the "competition for the market" phase, with exit narrowed afterwards (Farrell and Klemperer, 2007). A person-owned log makes the classic remedy, adversarial interoperability (Doctorow, 2019), less needed.
- **Line to carry away:** *Keep the log; rent the reasoning.*

**The rationed-minds card.** Card CS-32, "Rationed minds make rationed commons" [INT], is falsified if open-source models do CoCivium's core workflows without metering by 2028 (CoCivium, 2026b). An owned session ends the rationing of *continuity*, not of *capability*, which the card's falsifier measures. H2 links the halves: if context moves cleanly between model families, a cap becomes a change of supplier rather than a stop.

## 7. Prior work

**Local-first software.** Kleppmann and colleagues set out seven ideals, including "the long now" and "you retain ultimate ownership and control," noting that when a cloud service shuts down, "data created with that software is lost" (Kleppmann et al., 2019) [EST]. This paper applies them to agent sessions; CRDTs supply merge without a central owner (Shapiro et al., 2011).

**Solid.** In Solid, "users' data is managed independently of the applications that create and consume this data" (Sambra et al., 2016) [EST]. Here the model is one more application reading the store.

**Letta (MemGPT).** Packer et al. (2023) proposed "virtual context management," paging information between context window and external storage as an operating system does [EST]. FU borrows Letta's memory blocks; the difference is who owns the store.

**LangGraph checkpointing.** LangGraph checkpointers "persist a thread's graph state as checkpoints," support "time travel," and offer a local SQLite store (LangChain, 2026) [EST]. This paper adds a default of person ownership across vendors and a blind test of whether restarts lose anything.

**Event sourcing.** Fowler (2005) described capturing "all changes to an application state as a sequence of events," so that state can be rebuilt or queried at any past point [EST]. *Cleaning to restart* is event sourcing applied to an agent's context; git's branch and merge model is the template for fork and merge.

**Adversarial interoperability and enshittification.** Doctorow (2019, 2025) argues that locked-in platforms decay, and that interoperability, permitted or not, is the check [INT, his argument]; adversarial interoperability means tools that plug into a platform without its permission.

**Surveillance capitalism, and its critics.** Zuboff (2019) argues that platforms claim human experience as raw material for behavioural data and prediction products [INT, her thesis]. Morozov (2019) argues that she stresses surveillance at the expense of capitalism; Doctorow (2020), that the core problem is monopoly, not surveillance's power to persuade. One reviewer called the book "a decent history, but a bad call to arms" (DiBella, 2019). [INT] Person-owned context answers part of each reading, since vendors hold less and switching costs fall, but none fully: every prompt to a rented model still leaves the person's hands. Concern about lock-in crosses political lines: privacy advocates, competition economists and market-minded critics of incumbency all have reason to want exit to be cheap.

**Portable agent memory: the closest work, found late.** An earlier draft of this paper missed it. Several groups proposed portable AI memory in 2026, before this draft was written [EST].

| Who and when | What it does | What it covers that we thought was ours |
|---|---|---|
| Ravindran, May 2026 (arXiv 2605.11032) | An open protocol for moving an agent's memory between different models, with cryptographic checks. Shown between GPT-4, Claude, Gemini and Llama | Moving *working state*, not only facts, between vendors |
| Verma, 2026 (*Engram*, SSRN 6878038) | An open protocol for signed context, governed by the user, that any AI can fetch | Context owned by the person, apart from the model |
| W3C community group on AI agent memory interoperability, charter adopted 19 June 2026 | Working toward a shared specification across vendors | The call for a common standard |
| MacPaw Research, July 2026 (*Portable Memory*) | An open file format, two working implementations, import from ChatGPT and Claude, and deletion that can be verified | Plain, local, vendor-neutral memory |

*Search note: one general web search and the abstract or project page of each item below, 30 December 2026. The full papers have not been read. Some terms and numbers may need correcting once they are.*

**What this paper adds, after that search [INT].** Less than an earlier draft claimed. Person-owned, portable context separated from the model is **not** new here. What we did not find in those pages is a *behavioural* test of continuity: whether a person, judging blind, can tell that the work was interrupted and moved. The protocols above report tests of the software and the format. If a full reading finds such a test, this paper's remaining contribution is its list of inversions and its plain framing for non-specialists. **The sensible next step is to run the blind test on one of those existing formats, and not to invent another.**


## 8. Limitations

- **No evidence is presented** beyond small checks by FU's builders; none is independent.
- **Most of the design is unbuilt:** per-turn assembly, fork and merge, and federation are [SPEC].
- **Author proximity.** The section 4 test should be run and judged outside CoCivium.
- **Burden shifts.** Ownership brings backup and security duties many people cannot carry unaided.

## What remains

*Added 31 December 2026. A paper that knows its own gaps is easier to help. This one is a working draft: the argument and the tests are here, and the results are not, except where the text says so.*

1. Run the restart test once, on one of the open memory formats that others published in 2026, and not on a new one of ours.
2. Read the four closest 2026 projects in full, and cut whatever they already cover.
3. Have a stranger move house: take their work to another machine with nobody helping.

*Smallest honest next result:* one task, stopped and restarted five times, judged by one person who does not know which version is which.

**Want to take one of these?** [Open an issue](https://github.com/CoCivium/CoCivium/issues/new). You would be credited, and you may disagree in print.

## References

- Article 29 Working Party (2017). Guidelines on the right to data portability. WP 242 rev.01, revised 5 April 2017.
- CoCivium (2026a). FU capability categories R0, with category 16 added 26 Dec 2026. github.com/CoCivium/CoCivium, docs/FU/FU_CAPABILITY_CATEGORIES_R0.md (commit 464fa74).
- CoCivium (2026b). *The Order of Collapsing Norms*, living edition 5, draft of 26 Dec 2026; card CS-32 in Appendix D. github.com/CoCivium/CollapsingNorms
- DiBella, S. (2019). Book review: *The Age of Surveillance Capitalism*. LSE Review of Books, 4 November 2019.
- Doctorow, C. (2019). Adversarial interoperability. EFF Deeplinks, 2 October 2019.
- Doctorow, C. (2020). *How to Destroy Surveillance Capitalism*. OneZero (Medium), August 2020.
- Doctorow, C. (2025). *Enshittification: Why Everything Suddenly Got Worse and What to Do About It*. MCD / Farrar, Straus and Giroux.
- Epoch AI (2026a). Data insight on the capability gap between open-weight and closed models (Epoch Capabilities Index), 29 May 2026. epoch.ai/data-insights/open-closed-eci-gap
- Epoch AI (2026b). Yen, A. Frontier AI performance arrives in laptop-sized open models approximately 11 months later. Data insight, 22 December 2026. epoch.ai/data-insights/laptop-open-models-eci-gap
- European Union (2016). Regulation (EU) 2016/679 (General Data Protection Regulation). *Official Journal* L 119, 4 May 2016.
- European Union (2022). Regulation (EU) 2022/1925 on contestable and fair markets in the digital sector (Digital Markets Act), 14 September 2022.
- Farrell, J., and Klemperer, P. (2007). Coordination and lock-in: competition with switching costs and network effects. In M. Armstrong and R. Porter (eds.), *Handbook of Industrial Organization*, vol. 3, ch. 31, 1967–2072. Elsevier.
- Fowler, M. (2005). Event sourcing. martinfowler.com/eaaDev/EventSourcing.html, 12 December 2005.
- Kleppmann, M., Wiggins, A., van Hardenberg, P., and McGranaghan, M. (2019). Local-first software: you own your data, in spite of the cloud. *Proceedings of Onward! 2019*, ACM, 154–178.
- LangChain (2026). LangGraph persistence and checkpointers. docs.langchain.com/oss/python/langgraph/persistence (accessed 26 December 2026).
- Linux Foundation (2025). Linux Foundation announces the formation of the Agentic AI Foundation. Press release, 9 December 2025.
- MacRumors (2026). Anthropic adds free memory feature and import tool to lure ChatGPT users to Claude. 2 March 2026.
- Morozov, E. (2019). Capitalism's new clothes. *The Baffler*, February 2019.
- OpenAI (2026). Exporting your ChatGPT history and data. help.openai.com/en/articles/7260999 (accessed 26 December 2026).
- Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., and Gonzalez, J. E. (2023). MemGPT: towards LLMs as operating systems. arXiv:2310.08560.
- MacPaw Research: Kryvoblotskyi, S., Stulova, N., and Hamolia, V. (2026). Memory belongs to the user: Portable Memory, an open standard proposal for cross-vendor AI memory. 6 July 2026. research.macpaw.com/publications/portable-memory
- Ravindran, S. K. (2026). Portable Agent Memory: a protocol for cryptographically-verified memory transfer across heterogeneous AI agents. arXiv:2605.11032.
- Verma, A. (2026). Engram: an open protocol for portable, governed AI memory. SSRN 6878038.
- W3C (2026). AI Agent Memory Interoperability Community Group, charter v1.0, adopted 19 June 2026. w3.org/community/ai-agent-memory-interop
- rick Ballard, RickPublic, 2026-10-06. I fired my AI providers tonight. Here is the receipt. https://rickpublic.substack.com/p/i-fired-my-ai-providers-tonight-here
- rick Ballard (2026a). Rendered mathematics. CoCivium white paper WP02, draft 0.1.
- rick Ballard (2026b). Correctable memory and receipts. CoCivium white paper WP06, draft 0.1.
- Sambra, A. V., Mansour, E., Hawke, S., Zereba, M., Greco, N., Ghanem, A., Zagidulin, D., Aboulnaga, A., and Berners-Lee, T. (2016). Solid: a platform for decentralized social applications based on linked data. Technical report, MIT CSAIL and Qatar Computing Research Institute.
- Shapiro, M., Preguiça, N., Baquero, C., and Zawirski, M. (2011). Conflict-free replicated data types. *Stabilization, Safety, and Security of Distributed Systems (SSS 2011)*, LNCS 6976, 386–400. Springer.
- Zuboff, S. (2019). *The Age of Surveillance Capitalism: The Fight for a Human Future at the New Frontier of Power*. PublicAffairs.

## Appendix Z: Beyond flat-pack

This paper is flat and serial: one column of text, read top to bottom. WP02 names three properties of such media (flat, sequential, symbolic) and argues that they shape what can be found and shown (rick Ballard, 2026a). Its hypothesis H3, that an interactive rendering changes what learners can do, is untested. What follows is therefore [SPEC], with one testable suggestion.

**What the flat form loses here.** A session is not a line. Its log branches at forks, rejoins at merges, changes model at swaps and breaks at restarts. Prose tells that shape one event at a time, and the reader must hold the branches in mind.

**What a CoRelagram would show.** A CoRelagram is CoCivium's term for a relational diagram that types its relations and marks evidence and uncertainty. A session CoRelagram would draw the log as a trunk, forks as branches labelled by model family, merges as rejoinings with conflicts marked, and restarts as breaks bridged by the log alone.

**What an interactive model would show.** A reader could scrub the timeline, rebuild the context at any point, and compare two model families' use of it.

**What CoPriMath notation would add.** The central separation, with equality avoided:

```text
⊂ session rests_on (log ⊗ context_assembly ⊗ model_k)
⊂ swap(model_k → model_j) ⇒ keeps(log), ¬keeps(capability)
```

**What sound would add.** Model families as timbres, swaps as changes of instrument, restarts as rests: a listener might hear whether the task's melody carries across a rest.

**A test [HYP].** Give matched readers this paper as prose or as an interactive session CoRelagram, and ask them to predict where H1 restarts would lose quality. *Falsifier:* the richer surface does not improve prediction accuracy by a pre-registered margin.

30 Dec 2026: outside references checked, one date corrected ([record](evidence/REFERENCE_CHECK_20261230.md)).

Self-review: majors 0
