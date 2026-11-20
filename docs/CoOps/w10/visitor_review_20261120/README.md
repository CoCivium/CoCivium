# W10 J14: independent visitor-readiness review of the three flagship candidates (2026-11-20)

**Status:** source-only review. The F1 patches are prepared but not applied. This is not human acceptance, not hosted and not public. It is LOCAL_ONLY because this session has no GitHub write access.
**Receipt:** `W10_VISITOR_REVIEW_RECEIPT_R0.json`. **Tool:** `tools/w10_fanin/visitor/` (`npm ci && npm test` runs the 16 control checks).

The inputs are the exact blobs pinned by `COSITES261120_THREE_FLAGSHIP_CONTRAST_FANIN_R0.json`, which match the branch tips at review time: CoCivium R1 `ce97f53e`, InSeed contrast-stable `94df1e42`, CoPolitic contrast-stable `a6ef70f8`.

## What passed on all three (320 / 390 / 1365 px, page network blocked)
- **Keyboard:** no traps, a visible focus indicator at every stop, nothing hidden under sticky or fixed content. InSeed and CoPolitic have a skip link to `<main>`.
- **Screen-reader view (accessibility tree):** banner, nav, main and contentinfo landmarks; sequential headings; no empty or ambiguous link names; `lang="en"`.
- **WCAG 1.4.10:** reflow at 320px with no overflow. **WCAG 1.4.12:** text spacing causes no clipping.
- **Other:** no animations; no broken fragment or relative links.
- **axe-core 4.14.1** (A and AA): 0 violations and 0 incomplete. This independently reproduces the incumbent's CI result.

## Findings
- **F1 (patched):** InSeed and CoPolitic primary call-to-action buttons lose their shape in forced-colors (high-contrast) mode. The fix is one declaration, `border: … solid transparent`, in each site's patch under `patches/`. Before and after: `screens/forced-colors-cta-before-after.png`.
- **F2 (advisory):** CoCivium R1 has no skip link. I wrote no patch because the R1/R12 owner election is pending.
- **F3 (advisory):** main text reads as difficult (Flesch 22–29). Plain-language review belongs to the content owners and real readers.

## Corrections to my own checker before reporting
Four false positives were found and fixed, and each now has a control case:
- landmarks were dropped by Puppeteer's simplified snapshot;
- measurements were taken mid smooth-scroll;
- the screenshot clip missed offset focus rings (CoCivium's ring is fine);
- decorative overflow was counted as text clipping.

## Still open (not W10's to close)
- Human keyboard and real screen-reader passes (NVDA, VoiceOver).
- Real-reader comprehension.
- CoCivium live-root privacy review (CoToolbelt#5 / CoSteward#60).
- Hosted preview: URL, log, screenshot and functional test.
