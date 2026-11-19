# Advisory sweep: all HTML pages at candidate/copre-cof2b-release-rail-20261118@2f8b5d2c

Status: ADVISORY, read-only. W05 changed none of these pages. Same author as the checker, so this is
not independent validation. It makes no claim about who owns or is changing any page.

- Ref: `2f8b5d2cb0d3dccc13651344315de52b0fe7e06c` (36 `.html` pages under `cosites261118-preview/`,
  `docs/Books`, `docs/CoTheoryAll/costrawbe-r0`, `docs/Evolution`, `examples/`)
- Run: 2026-11-19, headless Chrome via Playwright, axe-core 4.14.1 (WCAG 2.0/2.1/2.2 A+AA tags), `../a11y_check.py`.
  External requests were blocked; only `file://` loaded. All `<details>` opened before the scans.
- Raw results: `sweep_2f8b5d2.json`

## Flagship: CoCivium front door R1 (the browser render test the bootcard says is missing)

`cosites261118-preview/cocivium-home-r1/index.html`, commit `946d766735a3aba3295242493aab3dd660ab59ed`,
blob `ce97f53e7c28791319f7bca369c26fcac3ba7f36` (matches the bootcard readback).

| Check | Result |
|---|---|
| Static checker (headings, disclosures, motion, images) | PASS |
| axe at 320px and 1280px | 0 violations |
| 320px viewport | no overflow (scrollWidth 320) |
| JavaScript off | content renders (1,895 characters of text) |
| Running animations with reduced motion | 0 |
| **Root text at 200%, 320px** | **overflow: scrollWidth 468.** `h1` (`clamp(2.3rem,6vw,4rem)`, `max-width:17ch`) does not wrap long words |

Same defect as R0 (506px). Injecting `h1{overflow-wrap:break-word;hyphens:auto}` brought scrollWidth to 320
with no overflowing elements. This is a WCAG 1.4.4 / 1.4.10 risk and the one actionable item for R1. Not checked:
screen readers, real devices, real high-contrast mode.

## Findings confirmed by rendering (not only static parse)

| Page | Finding | Evidence |
|---|---|---|
| `examples/copredictiveinput/index.html` | `animation: blink 1s step-end infinite` ignores reduced motion | 1 running animation (`blink`) with reduced motion; also horizontal overflow at 320px (704px) |
| `examples/comap/megascroller-r0.html` | heading skip h2 → h4 ("CoMap+ projection" …); duplicate disclosure labels "Relations (0/1/2)" | runtime heading list; static parse |
| `examples/cogbx_ux_exemplar_r0/index.html` | no h1 (first heading is h2 "CoHereNow"); scrollable region not keyboard-focusable | runtime heading list; axe |
| `docs/CoTheoryAll/costrawbe-r0/index.html` | colour contrast (46–48 nodes); unguarded opacity/filter transition; 490px wide at 320px | axe; static |
| `examples/colensmedia/index.html`, `visual_prior_bridge.html` | accessible name does not contain the visible label (4 and 7 nodes); nested interactive controls | axe at 1280px; overflow at 320px (367 and 373px) |
| `examples/comap/source-weave-r0.html` | nested interactive; unguarded `r` transition | axe; static |
| `examples/coevseed/living-continuity-connected-r0.html` | target size below 24px (4 targets) at 320px | axe |
| `examples/conodcothumb/context_rail_r1/template.html` | prohibited ARIA attribute (2 nodes); `index.html` is clean | axe |
| `examples/cospeedo/needle-trails-r1.html` | scrollable region not focusable; unguarded width transition | axe; static |
| `examples/codemow/truth-gate-r0.html`, `-r1.html` | unguarded `width .3s` transition (minor) | static |

Narrowed: `examples/comail_r0/index.html` and `template.html` have an `h3` that is empty in the source
but filled in by script. It affects only readers with JavaScript off.

Cleared: `conav_navigator_r0.html` and `megascroller-r0.html` refused the injected axe script because of their
own Content-Security-Policy, which is good practice. Re-run with CSP bypassed in the harness only, both show 0 violations.

## Competing artifact: `examples/comap/megascroller-r0.html` vs W05

Both are MegaScroller candidates. Neither replaces the other; this records how they differ.
r0 is richer: a diagram of diagrams, many projections, relation lists, and it renders without JS (11,568 characters).
W05 is narrower and stricter: summary/explanation/evidence depths, verbatim source pins, no script, and tests
for exactly the two r0 defects above (heading skips, duplicate summary labels). A merged pattern could keep
r0's projections inside W05's three-depth contract. Proposal only.

## Not checked anywhere

Screen readers, real devices, real high-contrast themes, keyboard paths beyond axe's static rules, comprehension.
Static motion findings flag CSS that may be acceptable for very short transitions. They are listed, not judged.

## Per-page table

`st` = static checker problems, `axe` = distinct axe rules violated (320px or 1280px), widths in CSS px at a 320px
viewport, `anim` = running animations with reduced motion, `nojs` = visible text characters with JS off.

| Page | st | axe | width | width @200% text | anim | nojs |
|---|---|---|---|---|---|---|
| `cosites261118-preview/cocivium-home-r0/index.html` | 0 | 0 | 320 | 506 | 0 | 1742 |
| `cosites261118-preview/cocivium-home-r1/index.html` | 0 | 0 | 320 | 468 | 0 | 1895 |
| `docs/Books/CoCivia_Field_Guide_to_Thinking_Public_Preview_R0.html` | 0 | 0 | 355 | 708 | 0 | 13497 |
| `docs/CoTheoryAll/costrawbe-r0/index.html` | 1 | 2 | 490 | 964 | 0 | 5186 |
| `docs/Evolution/cotermforge-constellation.html` | 0 | 0 | 346 | 677 | 0 | 941 |
| `docs/Evolution/cowet-hero-experiment.html` | 0 | 0 | 320 | 320 | 0 | 807 |
| `docs/Evolution/frontier-atlas.html` | 0 | 0 | 320 | 422 | 0 | 456 |
| `examples/coandrewfirst/index.html` | 0 | 0 | 320 | 326 | 0 | 871 |
| `examples/coattractorpull/index.html` | 0 | 0 | 320 | 320 | 0 | 1011 |
| `examples/codemow/truth-gate-r0.html` | 1 | 0 | 320 | 459 | 0 | 2244 |
| `examples/codemow/truth-gate-r1.html` | 1 | 0 | 320 | 459 | 0 | 2319 |
| `examples/coevseed/living-continuity-connected-r0.html` | 0 | 1 | 320 | 320 | 0 | 1407 |
| `examples/cogbx_ux_exemplar_r0/index.html` | 1 | 1 | 327 | 327 | 0 | 1215 |
| `examples/cohuman/living-continuity-r0.html` | 0 | 0 | 320 | 409 | 0 | 1917 |
| `examples/colatch/colatch-proof-gauge-r0.html` | 0 | 0 | 320 | 320 | 0 | 970 |
| `examples/colensmedia/conav_navigator_r0.html` | 0 | 0 | 320 | 530 | 0 | 798 |
| `examples/colensmedia/index.html` | 0 | 2 | 367 | 898 | 0 | 745 |
| `examples/colensmedia/template.html` | 0 | 0 | 320 | 320 | 0 | 745 |
| `examples/colensmedia/visual_prior_bridge.html` | 0 | 2 | 373 | 716 | 0 | 840 |
| `examples/comail_r0/index.html` | 1 | 0 | 351 | 679 | 0 | 2192 |
| `examples/comail_r0/template.html` | 1 | 0 | 351 | 679 | 0 | 2192 |
| `examples/comap/colocal-source-lens-r1.html` | 0 | 0 | 320 | 416 | 0 | 1162 |
| `examples/comap/megascroller-r0.html` | 7 | 0 | 320 | 356 | 0 | 11568 |
| `examples/comap/source-weave-r0.html` | 1 | 1 | 320 | 322 | 0 | 1776 |
| `examples/conodcothumb/context_rail_r1/index.html` | 0 | 0 | 320 | 320 | 0 | 2647 |
| `examples/conodcothumb/context_rail_r1/template.html` | 0 | 1 | 320 | 320 | 0 | 2647 |
| `examples/conodcothumb/interstice_r0/index.html` | 0 | 0 | 320 | 377 | 0 | 2400 |
| `examples/conotspace/index.html` | 0 | 0 | 320 | 320 | 0 | 1364 |
| `examples/coprecursor/index.html` | 0 | 0 | 320 | 320 | 0 | 2000 |
| `examples/copredictiveinput/index.html` | 1 | 1 | 704 | 704 | 1 | 1727 |
| `examples/cospeedo/needle-trails-r0.html` | 0 | 0 | 320 | 320 | 0 | 2406 |
| `examples/cospeedo/needle-trails-r1.html` | 1 | 1 | 320 | 350 | 0 | 7001 |
| `examples/cosysall/reader-challenge-r0.html` | 0 | 0 | 320 | 320 | 0 | 1221 |
| `examples/cosysall/semantic-zoom-r0.html` | 0 | 0 | 320 | 320 | 0 | 2506 |
| `examples/covisual_finder_r1/index.html` | 0 | 0 | 322 | 612 | 0 | 2436 |
| `examples/cowet/hero-audio-r0.html` | 0 | 0 | 320 | 320 | 0 | 1706 |
