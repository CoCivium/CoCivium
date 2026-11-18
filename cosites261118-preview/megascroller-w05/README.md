# W05 MegaScroller prototype (candidate)

Status: CANDIDATE, placeholder content, noindex, not released. 2026-11-18.

One static page (`index.html`) presenting the same content at three depths:

1. **Summary**: always visible paragraph per section.
2. **Explanation**: native `<details>` (closed by default).
3. **Evidence**: native `<details>` holding verbatim quotes, each tagged `data-src`, plus line references.

No JavaScript, no forms, no tracking, no external requests. The only motion (summary marker rotation,
smooth scrolling) is inside `@media (prefers-reduced-motion: no-preference)`.

## Sources (quoted verbatim, pinned)

| Key | Path at CoCivium/CoCivium@a07f1544f83ccf13fad224328558fe77a176223b | Git blob |
|---|---|---|
| golden-braid | docs/CoTheoryAll/GOLDEN_BRAID_COF2B_COB2F_R0.md | 3c57cf584df3d3046f5d44956d035df225d58444 |
| release-rail | docs/CoPre/COF2B_RELEASE_RAIL_R0.md | 484963e0833578f910cc9c07f95f9caf002d04ca |

Summaries and explanations are W05 paraphrase, not source text.

## Tests

```
python3 -I cosites261118-preview/megascroller-w05/tests/test_megascroller.py
```

Stdlib only. Checks: one h1 and no skipped heading levels; every `<details>` starts with a non-empty
`<summary>` and labels are unique; no autoplay, marquee, animated image or CSS animation/transition/
smooth-scroll outside a reduced-motion guard; every `<img>` has alt (empty alt only with a decorative
role); SVG images carry `<title>`; no scripts or inline handlers; viewport, lang and no fixed width over
320px; noindex; every quote is a verbatim substring of its pinned blob (via `git cat-file`, skipped if the
blobs are unavailable). Ten negative fixtures confirm each checker fails on bad markup.

## Automated render check (run by W05, headless Chrome via Playwright, not part of the test file)

320 x 640 viewport, JavaScript disabled, reduced motion on: `scrollWidth` stays 320 with all
disclosures closed and with all open. Keyboard: Tab reaches the first summary after the skip link and
contents links; Enter and Space both toggle it.

Cycle 2 (axe-core 4.14.1 injected by the harness only, all disclosures open, rule tags wcag2a/aa,
wcag21a/aa, wcag22aa, best-practice): 0 violations and 0 incomplete in light, dark and emulated
forced-colors at 320px and 1280px (45 rules passing in each). Root text at 200% at 320px: no
horizontal overflow (scrollWidth 320). Fixes made in this cycle: headings and prose now hyphenate
instead of breaking mid-word, and tables stack below 34em (em-based, so it tracks the user's text
size). These are emulated checks; they do not replace the manual ones below.

## Manual checks not run

- Screen readers: NVDA + Firefox, JAWS + Chrome, VoiceOver on macOS and iOS, TalkBack on Android
  (announcement of expanded/collapsed state, table and blockquote navigation, the SVG alt text).
- Real mobile devices at 320px and with OS text size at 200%; real browser zoom to 400% on desktop
  (emulated only).
- Windows High Contrast on real hardware and user-chosen themes (forced-colors only emulated).
- Real OS reduced-motion setting toggled on a device (only emulated here).
- Fragment links into closed `<details>` (auto-expand support varies by browser).
- Print output (`::details-content` rule is progressive; older browsers may print closed sections closed).
- Comprehension testing with readers (hypothesis H2): not run; this page makes no claim about it.
