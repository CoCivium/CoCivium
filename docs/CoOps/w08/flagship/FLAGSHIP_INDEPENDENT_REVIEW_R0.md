# Three-flagship candidates: second-root readproof and browser falsification (W08, C4)
WorkIDs `W08:C4:J12:FlagshipReadproof:20261120`, `W08:C4:J13:IndependentBrowserCheck:20261120`. Observed 2026-11-20 UTC.
State: **INDEPENDENT_SOURCE_EVIDENCE · NOT RELEASE AUTHORITY · NOT HUMAN ACCEPTANCE**. No owner source was modified.

## Why this exists
The CoSites fan-in (`COSITES261120_THREE_FLAGSHIP_CONTRAST_FANIN_R0`) records that all of its evidence comes from one provider: GitHub Actions running the same lineage's scripts (`ONE_PROVIDER_NE_3IND`). This job adds **one** more root. It uses a different provider (an Anthropic cloud workspace), a different network, and a different toolchain: its own server and checks in headless Chrome 153, not axe and not the `three_flagship_*` scripts. One added root is still not three.

## J12 readproof: are the pinned bytes still what's pinned? (`FLAGSHIP_READPROOF_R0.json`)
The fan-in pins **branch + blob, not commit**. Branches move, so each head was resolved at read time and the path was fetched fresh.
| Object | Verdict |
|---|---|
| CoCivium R1 `ce97f53e`, InSeed contrast `94df1e42`, CoPolitic contrast `a6ef70f8` | PINNED_AT_HEAD |
| The three cited receipts (`07984e28`, `51f24977`, `a326d1c2`) | PINNED_AT_HEAD |
| InSeed PR1 `0effb59c`, InSeed PR2 `ed5dd73c`, CoPolitic PR1 `1ae823ad` | PINNED_AT_HEAD |
| **CoPolitic PR2** (`review/copol-human-first-r0-20261117`) | **DRIFTED**: arbitrated `f9033cde` (commit 443348ff) is now `351a070e` (commit 101bcda, 2026-11-20T00:08Z, "journalist-readable research and evidence entry"). The arbitration record for this alternative is stale. |
| W01 `cocivium-home-w01` | read only. Same provider lineage as W08, so it was not evaluated here. |

Commits holding the pinned sources (to pin by commit from now on): CoCivium `37ef1317`, InSeed `d732424e`, CoPolitic `6e7efc07`.

## J13 browser falsification (`INDEPENDENT_BROWSER_CHECK_R0.json`, `shots/`)
- **Scope:** 3 pinned candidates plus the drifted CoPolitic PR2 head, at 320/390/1365 px, with reduced motion. Served from 127.0.0.1 only; every off-host request is blocked and logged.
- **Validity:** the checker was itself falsified first. `negative_control/` plants known defects across 15 rule types, including a target-size case that must FAIL and one that must PASS by spacing. `test_independent_browser_check.py` asserts each one: 5 tests, all pass.

**Agreement with the existing CI (no failures found by this root):**
- **Contrast:** 0 failures by my own WCAG luminance math (33, 74, 65 and 73 text elements checked; 0 inconclusive).
- **Layout:** no horizontal overflow at 320 px.
- **Structure:** one h1, no heading skips, main/nav/header/footer present, working skip link, `lang=en`.
- **Focus:** visible on every tab stop (9, 15, 14 and 20 stops), and no focused element ends up off-screen.
- **Links and requests:** 0 broken in-page anchors, 0 broken relative links, 0 `http:` links, **0 third-party requests**, no local-path leaks in source.
- **Target size:** 6 targets are under 24 px, but all pass WCAG 2.2 SC 2.5.8 by its spacing exception, which is now computed. They're not reported as failures.

**Findings for site owners (decisions, not edits):**
1. **Self-falsifying release copy (CoCivium R1, CoPolitic).** Visible text such as "Editorial candidate · not publicly deployed", "This page is a testable site candidate" and "This repository edition is not verified as accessible at copolitic.org" becomes false once those bytes are served from cocivium.org or copolitic.org. Counts of state phrases: CoCivium 6, CoPolitic 5, CoPolitic PR2 6, InSeed 0 (its "Prototype" is a step name, not a state claim). Proposal: keep release-state text in one marked banner, and make the release object a separately hashed edition, so the preview tests exactly the bytes that will be released.
2. **Evidence links point at internal plumbing on a moving branch (CoCivium R1: 3 of 3 external links).** They lead to the CoOps landing contract, the ten-worker queue and a research candidate under `blob/candidate/…`. A visitor gets operations documents rather than evidence, and the links rot when the branch merges or is deleted. CoPolitic PR2 has 2 such links. Proposal: link to visitor-facing evidence at `main` or at a commit permalink.
3. **Indexing policy differs between candidates.** CoCivium R1 and CoPolitic PR2 carry `noindex`. The pinned InSeed and CoPolitic candidates do not, so a public preview of them would be indexable before release approval. Proposal: set `X-Robots-Tag: noindex` at the preview host instead of editing the release bytes.
4. **`/favicon.ico` 404** on all three pinned candidates. Cosmetic, but it adds an error line to every hosted visit's log. Proposal: add a real icon or `<link rel="icon" href="data:,">`.
5. **Pin by commit.** The fan-in should carry the commit as well as branch and blob. This job found an alternative that drifted about 2 hours after arbitration (17:05 → 19:08 -05:00).

## First-viewport read at 390 px (reviewer observation, not human acceptance)
- **InSeed** reads as a visitor-ready organisation page: plain claim, two clear actions, no operational jargon.
- **CoPolitic** has a strong headline and one action, but its first screen is dominated by a prototype disclaimer (finding 1).
- **CoCivium R1** has a clear headline, but the first screen spends its space on candidate status, and its evidence section is internal (findings 1 and 2).

## Not covered
Hosted domains (the www privacy incident belongs to CoToolbelt#5 and CoSteward#60, and was not probed here), real users, assistive technologies, CoCivium R12 (exists only locally on X2: UNKNOWN), and three independent roots.
