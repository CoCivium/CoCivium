# Advisory: three flagship candidates fail 200% text at 320px (WCAG 1.4.4 / 1.4.10)

Status: ADVISORY, read-only, W05.c5.J1. No flagship source was modified. Same author as the probe, so this is
not independent validation and not a release or acceptance claim.

## Gap in the existing CI

`COSITES261120_A11Y_ACCESSIBILITY_CI_RECEIPT_R0.json` runs axe at 390×844 and 1365×900, and
`three_flagship_browser_first_use_r0.cjs` checks overflow at 320px, both at default text size only. No job
enlarges the text. All three candidates pass those jobs and all three fail at 200% text.

## Sources (exact, fetched read-only 2026-11-20)

| Site | Repo @ branch | File | Git blob (matches the fan-in receipt) |
|---|---|---|---|
| CoCivium R1 | CoCivium/CoCivium @ candidate/copre-cof2b-release-rail-20261118 | cosites261118-preview/cocivium-home-r1/index.html | `ce97f53e7c28791319f7bca369c26fcac3ba7f36` |
| InSeed | CoCivium/InSeed @ candidate/inseed-contrast-stable-r0-20261120 (head d732424e) | index.html | `94df1e4233ff9093d5044d723ae833b4885d8c7a` |
| CoPolitic | CoCivium/CoPolitic-site @ candidate/copolitic-contrast-stable-r0-20261120 (head 6e7efc07) | index.html | `a6ef70f8bd8413175e0bf5af334ba2c725c6acbb` |

## Results as found (`as_found.json`)

Method: `../../resize_text_r0.cjs`, headless Chromium 153 using Chrome's own default-font-size setting doubled
(DevTools `Page.setFontSizes` 16→32) and, separately, `html{font-size:200%}`. Viewports 320×720 and 1280×800,
network blocked. Both methods gave identical numbers.

| Site | 320px, 2× text | 1280px, 2× text | Cause in source |
|---|---|---|---|
| CoCivium R1 | **148px horizontal overflow** | OK | `h1{font-size:clamp(2.3rem,6vw,4rem);max-width:17ch}`: long words do not wrap |
| InSeed | **12px overflow; body text does not grow at all**; `.signal` caption clipped | OK | `body{font:16px/1.62 …}` locks text to pixels (1.4.4); `h1`, `h2`, the `contact@inseed.com` button and `.signal{overflow:hidden}` |
| CoPolitic | **47px overflow** | OK | `h1` plus inline `strong`/`span` in `#pattern` inside flex items without `min-width:0` |

## Candidate remedies, verified by injection only (`remedy_*.json`: 0 findings each)

```css
/* CoCivium R1 */
h1 { overflow-wrap: break-word; hyphens: auto; }

/* CoPolitic */
body { overflow-wrap: break-word; hyphens: auto; }
main * { min-width: 0; }

/* InSeed: also replace the px body font with a relative size */
body { font-size: 100%; overflow-wrap: break-word; hyphens: auto; }   /* instead of font:16px/... */
main * { min-width: 0; }
a.button { display: inline-block; max-width: 100%; overflow-wrap: anywhere; }  /* the e-mail button */
.signal { height: auto; overflow: visible; }  /* let the caption grow; check the decorative rings */
```

Before/after screenshots at 320px with 2× text show cut-off words ("decision", "PRACTICAL", "systems")
before, and wrapped words after. A human still needs to review the InSeed `.signal` visuals (the rings may now
extend outside the panel) and a thin top strip seen after the fix. These remedies are proposals for each site's
owner to apply in their own namespace. W05 has not applied them.

## Proposed CI addition (not adopted)

`resize_text_r0.cjs` uses the same stack as the existing jobs (Node 22, `playwright-core@1.56.0`, no network,
blob-pinned input). It could run as one more matrix step:

```
node cosites261118-preview/megascroller-w05/resize_text_r0.cjs "$SITE" "$SOURCE_HTML" > resize.json
```

It exits 1 on any overflow, text clipping or px-locked text. It is tested by
`../../tests/test_resize_text_probe.py`, with a must-fail fixture, a must-pass fixture, and a remedy-injection
case that also showed a partial fix (fixed rem width) still fails.

## Not checked

Screen readers, real devices, real browser text-size menus on each OS, hosted URLs, human first-use.
