# W01 C3-J1 | Falsification audit: CoCivium front-door candidates R1 and W01

State: CANDIDATE evidence, LOCAL_ONLY. One worker, one session lineage. **Not an independent review**, and not a vote for either candidate.
Date: 2026-11-18. Method and raw results: `test_w01_render.py`, `TEST_OUTPUT_C3_20261118.txt`.

## Inputs
| Candidate | Location | Git blob |
|---|---|---|
| R1 | `cosites261118-preview/cocivium-home-r1/index.html` @ candidate tip `2f8b5d2c` (commit `946d7667`) | `ce97f53e7c28791319f7bca369c26fcac3ba7f36` (matches the bootcard readback) |
| W01-C2 | this folder, commit `40c380be` | `1fa217a6854e477f0f481bb624d005556fcd09ed` |
| W01-C3 | this folder, after the C3-J2 fix | see `COLANDING_W01.json` |

## Method
The same seven rendered checks ran against each page in headless Chrome, offline, at 1200px and 375px. The checks: horizontal overflow; in-page anchors that point to real targets; link names; keyboard Tab reaching every link with a visible focus outline; heading order; contrast against WCAG AA; link targets at least 24px tall on mobile (WCAG 2.5.8); and commit-pinned external links.

## Results
| Check | R1 | W01-C2 | W01-C3 |
|---|---|---|---|
| No horizontal overflow | pass | pass | pass |
| Anchors resolve, links named | pass | pass | pass |
| Keyboard reach and visible focus | pass | pass | pass |
| Heading order | pass | pass | pass |
| Rendered contrast AA | pass | pass | pass |
| Mobile targets ≥24px | **fail, 2 links** | **fail, 17 links** | pass |
| External links commit-pinned | **fail, 3 of 3 use a branch ref** | pass | pass |
| Reaches CoAcademy relay/civic-integrity, InSeed, CoPolitic | no (CoCivium only) | yes | yes |

## Findings
1. **W01 defect, fixed in C3-J2.** At 375px, 17 links were shorter than 24px. The fix adds vertical padding to links and a minimum size to nav links. A stdlib test guards the CSS, and the render test checks the result.
2. **R1: links follow a branch, not a commit.** All three R1 links use `/blob/candidate/copre-cof2b-release-rail-20261118/`. If that branch is renamed, deleted or force-pushed, the targets change or break. W01 used to have a milder version of this risk (pins on a candidate-only commit); C2 fixed it by pinning to commits that `main` can reach.
3. **R1: links aimed at insiders.** R1 links to the worker queue, the landing contract and a theory document. Those are internal operations files. They don't give a first-time visitor anything to try, and R1 doesn't reach the civic-education experiments or the companion repos.
4. **R1's strengths should survive any fan-in:** a header nav visible from the first screen, a numbered five-step method, an explicit "What remains unproven?" list, and a `role="note"` status box. W01 has none of these.

## What could falsify this audit
- The render checks measure link boxes, not the full WCAG 2.5.8 exceptions. Some R1 and W01-C2 failures are inline links in sentences, which the "inline" exception may excuse.
- These checks are automated proxies. Nobody with assistive technology has tried either page.
- Whether the GitHub URLs answer with HTTP 200 is still unverified from this environment (see `EXT_VER_20261118.log`).
- Same author, same model, same session lineage: this counts as one check, not three.

## Recommendation for CoFanIn (not a decision)
Keep both candidates. A combined R2 would take R1's header nav, method list and unproven-claims list, and W01's commit-pinned visitor paths into CoAcademy, InSeed and CoPolitic, plus its target-size fix and tests. Promotion stays behind CoGuardian and three independent reviews.

## Correction (C4-J5, 2026-11-20T20:49:27Z), keeping the original text above
The pinned project scanner (`three_flagship_a11y_r0.cjs`, blob `c453e2ed`, axe-core 4.10.3) gives R1, W01-C2 and W01-C3 **0 violations and 0 incomplete** at 390 and 1365 widths. The R1 control reproduces CI run 44647186047. With `wcag22aa` added, axe's `target-size` rule (WCAG 2.5.8, including its spacing and inline exceptions) **passes all three**. So the "17 failures" for W01-C2 and "2 failures" for R1 under "Mobile targets ≥24px" above came from a stricter heuristic that ignores those exceptions. They are not WCAG violations. The C3 change is a usability improvement for tapping, not a conformance fix. The pinning finding (R1's links follow a branch) and the reach finding stand. Evidence is in `c4j5/`.
