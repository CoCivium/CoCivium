# CoQualityGates: how anything CoCivium makes is checked before it goes out (R0)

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

## Credits and disclosure (all surfaces)

Say who and what made it, openly and inclusively: the lead model, the reviewers, other models and open-source tools leveraged, and FU (Ficus Unbound), CoCivium's proto-IA. Leave the credit open to whoever improves it next.

## Carry forward

Every surface reads this before shipping. Every lesson learned the hard way gets added here, and the version goes up.
