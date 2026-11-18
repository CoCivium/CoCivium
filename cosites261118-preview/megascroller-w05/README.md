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

## Tests and reusable checker

```
python3 -I cosites261118-preview/megascroller-w05/tests/test_megascroller.py
python3 -I cosites261118-preview/megascroller-w05/a11y_check.py any/page.html [more.html ...]
```

`a11y_check.py` is stdlib-only and reusable on any static page (exit 1 on any problem). It checks:
- headings: one h1 first, no skipped levels, including `role="heading"`;
- disclosures: every `<details>` starts with a non-empty, unique `<summary>`;
- motion: no autoplay, marquee, meta refresh, SVG SMIL or animated images; CSS animation, transition
  and smooth scrolling only inside a no-preference guard, or neutralised by a real reduce block,
  including vendor-prefixed and longhand properties and local SVG files;
- images: alt present; empty alt only when decorative.

The page tests add: three depths per section, no scripts or handlers, viewport/lang/320px widths,
noindex, and verbatim quotes against the pinned blobs. The checker is itself tested: 22 must-fail
snippets, 7 must-pass snippets and 4 mutations of the real page.

Cycle 3 falsification: the cycle 1 checker missed 9 of 16 attack cases (most seriously, any
reduced-motion block, even an empty one, excused all motion). All are fixed and pinned as regressions.
A browser check confirmed the CSS claim: with reduced motion the marker transition is 0s and scrolling
is `auto`; with no preference it is 0.15s and `smooth`; `document.getAnimations()` is empty in both.

`advisory/` holds read-only findings from running these checks on other candidate pages.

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
