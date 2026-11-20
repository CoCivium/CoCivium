# W04-J8 visitor-readiness audit of the three flagship site candidates

**Status:** CANDIDATE evidence, LOCAL_ONLY until pushed and read back. One reviewer (W04, Claude); not an independent triple validation, not a usability test with real people, not a deployment check.
**As of:** 2026-11-20 (UTC). **Harness:** headless Google Chrome via Playwright, axe-core 4.14.1 (`axe.min.js` sha256 `29348999450cdf2849a8e70b7912fc2da85a849da39c0d0d5394f51d4a9ed95c`), rule tags wcag2a, wcag2aa, wcag21a, wcag21aa and best-practice. Viewports 1280×800 and 320×640. Each tree is served on 127.0.0.1 only, with all external requests blocked.

## Verdict

| Site | Pinned source | Automated gate |
|---|---|---|
| InSeed candidate | `CoCivium/InSeed@d732424e` `candidate/inseed-contrast-stable-r0-20261120` | PASS |
| InSeed **main** (what `CNAME inseed.com` points at) | `CoCivium/InSeed@1d096463` | **FAIL**: no `lang`, no `main` landmark; 46-word placeholder |
| CoPolitic review line | `CoCivium/CoPolitic-site@df8756e5` `review/copol-human-first-r0-20261117` | PASS |
| CoPolitic contrast line | `CoCivium/CoPolitic-site@6e7efc07` `candidate/copolitic-contrast-stable-r0-20261120` | PASS |
| CoPolitic **main** | `CoCivium/CoPolitic-site@0fb29d92` | no `index.html` (README only) |
| CoCivium constellation preview | `CoCivium/CoCivium@d32b34a9` `cosites261118-preview/index.html` | PASS (see finding 3) |
| CoCivium home R0 | `CoCivium/CoCivium@90d7db45` `cosites261118-preview/cocivium-home-r0/` | PASS (see finding 4) |
| CoCivium home W01 | `CoCivium/CoCivium@90d7db45` `cosites261118-preview/cocivium-home-w01/` | PASS |

"PASS" means zero serious or critical axe violations at either viewport, zero horizontal overflow at 320 px, zero broken internal links or fragments, and zero console errors. All six candidate pages also had **zero** axe violations of any impact, a lang attribute, exactly one `h1`, a `main` landmark, a skip link as the first Tab stop (except findings 3 and 4), and no images without alt text.

**Harness falsifier:** `negative_control/index.html` contains planted defects. It fails with seven axe rules (including color-contrast, image-alt, button-name and html-has-lang), 588 px overflow at 320 px and two broken links. Two full runs and one cold `reproduce.sh` run from fresh clones produced identical summaries.

## Findings (most consequential first)

1. **The release gap, not page quality, is the visitor blocker.** Every candidate passes, but the default branches that would actually be served do not: InSeed `main` fails the gate, and CoPolitic `main` has no page. Visitor value depends on an authorized merge/publish gate, which this audit does not grant and did not exercise. Live host state (DNS, Pages, TLS) was **not observable** from the audit sandbox.
2. **The two CoPolitic lines have diverged into two products.** `df8756e5` and `6e7efc07` share only `0fb29d92`. They have different headlines ("Evidence before allegiance." vs "Better public choices begin with checkable claims."), navigation and copy. The 320 px HOLD-identifier overflow fix (`443348f`) exists only on the review line, and the contrast remediation commits exist only on the contrast line. Both pass today. One line needs to be elected, with the other's fixes ported and re-tested, before any release. That is a steward/W03 decision; this audit takes no side.
3. **The constellation preview hyperlinks 40 unverified external domains, including 4 possible misspellings.** Its links `openname.com`, `openname.org`, `startupboard.com` and `yihead.com` conflict with MasterPlan `opename.com/.org`, `startupsboard.com` and `wihead.com`. If those are typos, visitors are sent to domains the project may not hold. Each link carries "Public availability unverified", but the page's own `PRIOR_RECONCILIATION_R0.md` gate 4 says not to put preview links on public sites as verified destinations. **Suggestion:** render unverified domains as plain text, not anchors, until DNS/TLS/ownership readback. The page also has no skip link; first Tab focus is the `ballardassociates.com` link. Full reconciliation is in `../domains-w04/inventory.json` R2, `count_gap`.
4. **CoCivium home R0 is a dead end:** zero links, nothing focusable (first Tab lands on `body`). Its successor `cocivium-home-w01` fixes this (8 internal and 14 external links, skip link first). Prefer W01 over R0 if one is promoted.
5. **Minor:** in the focused state the skip link briefly covers the eyebrow/banner text on CoPolitic review and CoCivium W01 at 320 px. Only CoPolitic review declares a meta CSP (`default-src 'none'`); the others declare none. This is a hardening option, not a violation.

## Not checked (explicit nonclaims)

Live domains, DNS, TLS and hosting; screen-reader behaviour; real-person usability; hover/focus contrast beyond axe; pages other than those listed; content accuracy of claims; correctness of external links; whether any line is the one the steward intends to ship.

## Files

- `visitor_audit.py`: harness. `targets.json`: pinned targets. `reproduce.sh`: cold reproduction from public clones.
- `audit_results.json`: full per-view results, including axe output, focus, overflow, links and screenshot sha256 (screenshots are kept in the local recovery package, not in git).
- `negative_control/`: planted-defect page and its expected FAIL result.
