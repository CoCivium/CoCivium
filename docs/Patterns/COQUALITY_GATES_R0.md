# CoQualityGates: how anything CoCivium makes is checked before it goes out (R0)

> **The mind that made it cannot be the only mind that checks it.**  
> *A CoCivium line, CoSHAT 2026-12-31*

*For every surface and every maker: Claude, ChatGPT, FU and its rels, open models, local models, humans. Books, code, FU releases, websites, emails, reports, diagrams, data. Born from the lessons of 21 December 2026 (see* docs/Books/COBOOKCRAFT_R1.md*), and meant to be general.*

## The lesson

The same mind that made a thing cannot be the only mind that checks it. When a model writes something and then "reviews" it by imitating reviewers, the errors it could not see while writing stay invisible while reviewing. That is how continuity breaks, logic holes and recycled ideas reached published Godspawn chapters. The same failure appears in code that "passes" tests its author wrote, in status reports that say VERIFIED about work nobody else has checked, and in plans that promise what was never built.

## The five gates (apply to everything)

| Gate | Rule | Examples |
|---|---|---|
| 1. **Rules first** | Before making, write down the rules the thing must keep: canon for a story, invariants and interfaces for code, facts and dates for a report, scope and consent for an email | Godspawn world rules; FU API contracts; a release's fixed-core hash |
| 2. **Independent check** | Someone who did not make it checks it cold, preferably another lineage (Claude ↔ ChatGPT ↔ open/local model ↔ human). A self-review may be used as a draft aid, never called a review | A fresh reviewer reading Parts I–IV in order; ChatGPT reviewing Claude's PR; a human reading a book before stores |
| 3. **Evidence, not claims** | "Done", "verified", "preserved", "production ready" only with something checkable attached: a commit, hash, test run, receipt, link. No phantom ACK | CI run ID with EPUBCheck pass; a release URL; a file hash |
| 4. **Finished at each release** | No "coming soon", no unkept promises, no placeholder menus, no TODOs in what users see. Unfinished parts are either finished, removed, or put in a labelled "open questions / not yet" section | Placeholder menu items; "to be added before publication" |
| 5. **Human at the public edge** | Anything that reaches other people, spends money, or cannot be undone gets one human go-ahead (CoPIA, PUSH IT ALL) and leaves a receipt | Store releases, sent emails, merges to shared repos |

## Severity and fixing

Reviewers list problems as **critical** (breaks the thing or misleads people), **major** (readers or users will notice and lose trust), or **minor**. Critical and major are fixed before release. Minor ones are logged for the next edition or version.

## Builds on our own priors

This note does not replace CoCivium's earlier review work; it is a short front door to it and adds one lesson (a maker's emulated panel is not a review):

- [CoReviewSpine R0](../Governance/COREVIEW_SPINE_R0.md): review is lifelong but proportionate; a missing review shows as HELD, never as PASS.
- [CoStageReview / CoReviewPanel R0](../Architecture/COREVIEW_PANEL_LIFECYCLE_R0.md): nine lifecycle stages, the evidence each needs, and the critic seats that belong there.
- [CoGuardian StateTruth](../COBUS_LITE/guardian/CoGuardian_StateTruth_v0.md): the guardian of what is actually true about state.
- [FU root assumptions](../../fu/ROOT_ASSUMPTIONS.md): every root choice written down with its alternative; accounts of decisions stay human-legible and auditable.
- [CoPIA release swarm](../Strategy/COPIA_RELEASE_SWARM_R0.md) and the [progress receipt gate](../../examples/cotalkitout/progress_receipt_gate_r0.py): one human go-ahead at the public edge, and receipts, not claims.

## Look global first, then evolve

Before inventing a pattern, find the open ones the world already uses, import them, credit them, and fork them to fit. Our gates are a thin local layer on top of these:

| Need | Open pattern to start from |
|---|---|
| Independent review | Google's open engineering practices on code review (google.github.io/eng-practices); the "four-eyes" or two-person rule |
| Definition of done / finishedness | The Scrum Guide's Definition of Done (scrumguides.org, CC BY-SA 4.0) |
| Evidence and provenance | SLSA build provenance (slsa.dev); reproducible builds (reproducible-builds.org) |
| Versions and change logs | Semantic Versioning (semver.org); Keep a Changelog (keepachangelog.com); Conventional Commits (conventionalcommits.org) |
| Docs that people can use | Diátaxis (diataxis.fr) |
| AI disclosure and content credentials | C2PA content credentials (c2pa.org) |
| AI risk | NIST AI Risk Management Framework (nist.gov/itl/ai-risk-management-framework) |
| Community conduct | Contributor Covenant (contributor-covenant.org) |
| Ebook quality and accessibility | W3C EPUBCheck and EPUB Accessibility (w3.org/publishing) |
| Fiction continuity | The writers' "story bible" practice used in publishing and television |

Every process starts the same way: search for the best open pattern, adopt it with credit, fork only what our work needs, and record why we changed it.

## Credits and disclosure (all surfaces)

Say who and what made it, openly and inclusively: the lead model, the reviewers, other models and open-source tools leveraged, and FU (Ficus Unbound), CoCivium's proto-IA. Leave the credit open to whoever improves it next.

## Carry forward

Every surface reads this before shipping. Every lesson learned the hard way gets added here, and the version goes up.
