# Advisory: read-only checks of cocivium-home-r0 (CoCivium.org front-door candidate)

Status: ADVISORY, read-only. W05 did not modify this page. Not a review verdict, not independent
validation (same checker author), and no claim about who owns or is changing the page.

- Object: `cosites261118-preview/cocivium-home-r0/index.html`
- At: CoCivium/CoCivium@a07f1544f83ccf13fad224328558fe77a176223b, git blob `cc4d437f3680942fbf949e4a7d667d6daf16025e`
- Checked: 2026-11-18, headless Chrome via Playwright, axe-core 4.14.1, `../a11y_check.py`

## Results

| Check | Result |
|---|---|
| `a11y_check.py` (headings, disclosures, motion, images) | PASS |
| axe-core WCAG 2.x A/AA + best-practice, light and dark, 320px and 1280px | 0 violations |
| Root text at 200%, 320px viewport | **Horizontal overflow: scrollWidth 506px.** The `h1` text overflows its box |
| axe in emulated forced-colors | 18 contrast "violations": **likely an emulation artifact**, unconfirmed |

## Finding 1: h1 overflows at 200% text (WCAG 1.4.4 / 1.4.10 risk)

`h1{font-size:clamp(2.5rem,6vw,4.2rem)}` grows with root text size, and long words such as
"intelligence." do not wrap. Injecting either rule below (not committed to the page) brought
scrollWidth back to 320 with no overflowing elements:

```css
h1 { overflow-wrap: break-word; hyphens: auto; }
/* or, page-wide */
body { overflow-wrap: break-word; hyphens: auto; }
```

## Finding 2 (unconfirmed): forced-colors contrast

axe reported author foreground colours (for example `#f0f5fb`) against the forced white canvas. In real
forced-colors mode the browser also replaces foreground colours, so this is probably a tooling artifact.
Confirm on real Windows High Contrast before acting.

## Not checked

Screen readers, real devices, real high-contrast themes, comprehension.
