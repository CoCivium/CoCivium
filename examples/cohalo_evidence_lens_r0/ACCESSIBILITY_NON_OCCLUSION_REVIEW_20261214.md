# CoHalo R1 reading-space / source-bound access review
2026-12-14 | X2-local automated verification, public candidate, **not human accessibility acceptance**

## Why change the existing prototype?

The original persistent, fixed bottom-right CoCivium badge collided with actual page text while scrolling. In a deliberately sampled automated Edge audit it failed **3 viewport non-occlusion assertions** (320px, 390px, 1280px); the remaining 21 of 24 access/keyboard cases passed. Exact original HTML SHA-256: `d321ca15b6c02eedeb26b1bc622c950112396181e77d1bb9f7502cac318a021d`.

This contradicts the proposed no-obstruction brand policy. Keep the negative original audit receipt privately. Do not claim that an earlier 25/25 functional pass established usability or non-occlusion.

## Reversible change (review branch only)

The persistent CoCivium evidence control now occupies its own **84px bottom rail** in a two-row CSS grid. The page copy scrolls inside a dedicated, keyboard-focusable region above it. The claim panel can still overlay the page intentionally when a visitor expressly opens it. Outside the open panel, the brand control no longer covers page copy or navigation. An opaque visual rail is a deliberate layout trade-off: it reduces the reading viewport height, which still needs human evaluation.

The original historically sourced three-halo SVG remains private and unapproved for public deployment. Only the prior schematic three-arc mark is used. All six claims, held priority/origin states, signature=false and absent reputation score remain unchanged.

## Method and exact results

- New generated HTML SHA-256: `8682e0345d857fae0a7bbd538a87b95929b2ffb23e4a08554787cbb022d3264a`.
- Python deterministic source/ledger suite: **16/16 PASS**.
- Offline real-Edge original interactive test, repinned to the new source: **25/25 PASS**. New receipt in `receipt_browser_qa_r2.json`.
- A first audit attempt against the grid still reported overlaps because it used raw element rectangles **without intersecting them with the scroll container's visible clipping region**. That is a test-method error, not evidence of visibly obstructed text. It is preserved privately as a hold.
- Corrected visibility audit intersected each potentially obscured text element with the actual scroll container's clipped viewport, then tested collision with the bottom badge through sampled scroll positions. **24/24 PASS**, **zero measured visible overlaps** at 320x720, 390x844 and 1280x820 in the sampled pages. Original receipt in `receipt_access_audit_r2.json`.
- Accessibility audit used real Chromium accessibility-tree roles/names, keyboard Enter/Tab/Escape, and the actual DOM. The dialog had a name; Escape returned focus; a visibly held claim remained accessible.
- No network calls were needed to open the static HTML. This is not a comprehensive accessibility, screen-reader, privacy or security audit.

## Reproduce

Use `python3 test_contract.py` for deterministic data/HTML checks. Node + Puppeteer + compatible Edge must already be installed for `test_browser_r2.cjs` and `audit_access_r2.cjs`.

On Windows, with dependencies available, run the source-pinned access audit from the example directory:

    $env:FU_PUPPETEER_MODULE_PATH = 'C:\path\to\puppeteer'
    $env:FU_EDGE_EXECUTABLE = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
    node audit_access_r2.cjs index.html local_access_audit.json

The audit creates its output exclusively and refuses a different HTML SHA. Do not rerun atop existing receipts; use a clean working copy. The original interactive regression test also writes a new exclusive receipt and three screenshots, and it must be run in a clean directory or adjusted under separate versioned output names.

## Unresolved and held

This is **same-host browser automation**, not consent from the original mark's rights holder, a human first-visit test, an NVDA/VoiceOver screen-reader session, independent user testimony, public site deployment, or authority to add the brand to other people's content. A reduced reading viewport is a tradeoff, not automatically an improvement for every reader. Compare comprehension and task completion with and without the fixed rail before any site-wide adoption.

The source/rights, global priority, trust scoring, verified-credential issuer, CoEx, canon, runtime and merged product claims remain explicitly held.

**Next safe deed:** A different consenting human or independent tester attempts to find one supported claim, one held claim, an antecedent, a correction route and the exit, without coaching. Record misunderstandings and time-to-evidence. The draft PR remains the single review gate.
