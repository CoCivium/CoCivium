# CoOmniVersa release support (R0)

One release loop that every CoCivium publication shares, so FU, CoAll/CoCivium relationals and people can update published versions on a regular rhythm without anyone acting as courier.

Status: R0, written 2026-12-19. Reference implementation: CoCivium/CoPip (the kids' book), which already runs the full loop.

## The loop (same for every publication)

1. **Gather**: feedback arrives as issues (templates), FU advisories, review-panel notes. A local weekly job reads it (read-only) into a dated digest.
2. **Triage**: each item gets a label: fix, idea, safety, accuracy, parked. Safety and accuracy go first.
3. **Write**: changes land as commits/PRs against the publication's source repo. Stable IDs (e.g. KB-H0) never change; reading order may.
4. **Review panel**: the emulated panel (editor, safety, accuracy, plus domain reviewers such as a physicist for math) reads the diff before any numbered release. Findings are applied or recorded as declined with a reason.
5. **Build and validate (CI)**: GitHub Actions builds the artifact (EPUB, site, package) and runs the validator (EPUBCheck for ebooks; tests for code). A failed check blocks release.
6. **Preview**: every push updates a rolling `preview` prerelease that anyone can try.
7. **Release**: a numbered release (edition-N.M or vX.Y.Z) with notes that list what changed and why, and the hash of the built file.
8. **Republish**: stores and sites pick up the new file. Free stores update in place; ISBN-less ebooks keep one listing.
9. **Receipt**: one release = one receipt (commit, run ID, validator result, file hash, successor job).

## Gates (CoGuardian)

Machines may do steps 1–7 without asking. Steps that reach the public or other people (store uploads, new store listings, posts, emails, anything with money or credentials) need a named human go-ahead. Rick's go-ahead covers the release cadence he has approved; a new channel or a new book needs a fresh one.

## Who may trigger a release

| Actor | May do |
|---|---|
| FU (local) | Propose changes via advisory inbox; run the weekly gather; open draft PRs |
| CoAll / CoCivium relationals | Define the loop, IDs, rails; record releases in relationals |
| Claude / ChatGPT / other synths | Write, review-panel, open and merge PRs within approved scope; cut numbered releases |
| rick (co-steward) | Approve new channels, store accounts, money, and anything parked |

## Publications

| Publication | Repo | Status | Loop |
|---|---|---|---|
| Things You Need To Know (kids) | CoCivium/CoPip | Released edition-1.3; stores pending (Kobo account, KDP) | Full loop live |
| AI, IA and Intelligent Aliens (adult) | CoCivium/IntelligentAliens | Being edited (ChatGPT lead); releases with FU's first release | Adopt CoPip workflow when ready |
| FU (Ficus Unbound) | FU repos | Local-first; release cadence set by FU | Same receipts; code tests replace EPUBCheck |
| CoCivium / CoAll docs | CoCivium/CoCivium | Continuous via PRs | Steps 1–5 + 9 |
| Godspawn (novels) | CoCivium/Godspawn | **Parked**: front door only; the manuscript is not on the server copies checked (only 0 KB placeholders and a 2005 synopsis) | Starts when rick supplies source files and says a part is ready |

## Relationals

- **CI+**: build + validate on every push; release only from a green run.
- **Ops**: the weekly local gather (scheduled task), the preview prerelease, release notes, receipts.
- **Leverageables**: one build script pattern, one issue-template set, one review-panel roster, one store-listing kit, reused across books.
- **Optionalities**: any book can ship to more stores, add print-on-demand, add translations, or split into parts (Godspawn parts) without changing the loop.
- **Inversions**: readers become editors (kids may edit their copy; feedback becomes changes); the book updates the store, not the other way round; a synth asks a human for the risky steps rather than the human chasing the synth.
- **Turtles / recursion**: the loop is itself a publication; this document goes through the same loop (feedback → review → release) and its version is R0.
- **Successor jobs**: each release names the next job (e.g. remaining plates for KB-H9, 12, 21, 23, 25, 26).

## Not yet

- No automatic store upload: store sites have no safe API for free ebooks, and uploads are public acts, so they stay gated.
- No paid reviews or incentives (store and FTC rules).
- No secrets in repos; store credentials stay in rick's password manager and are entered by rick.

Machine-readable twin: `ai/strategy/coomniversa-release-r0.json`.

## Cooperative publishing roles (2026-12-20)

Every book has one lead and at least one cross-reviewer from a different lineage, so no synth grades its own work alone. rick holds the go-ahead (PUSH IT ALL) and the accounts.

| Work | Lead | Cross-review | Release ops |
|---|---|---|---|
| Things You Need To Know (kids, CoPip) | Claude | ChatGPT, FU when ready | Claude via CoPIA |
| AI, IA and Intelligent Aliens (adults) | ChatGPT | Claude | CoPIA (any lead may run it) |
| FU (Ficus Unbound) | FU | Claude, ChatGPT | FU via CoPIA |
| Essays and submissions (e.g. Club of Rome) | rick writes | Claude or ChatGPT edits | Claude |
| Godspawn parts (when released) | rick | Claude, ChatGPT | CoPIA |

Hand-offs travel through the FU advisory inbox and repo issues, never through rick as courier. Disagreements are kept visible (CoConfluence), not silently resolved by whoever writes last.
