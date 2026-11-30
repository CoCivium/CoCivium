# Re-check 2026-11-30: 200% text still fails on all six current flagship candidates

Status: ADVISORY, read-only, W05.c6.J1. Same probe and method as `../resize_text_20261120/`. No source modified.
Self-test only, so this is not independent validation, release or acceptance.

| Site | Repo @ branch (head) | File @ git blob | 320px, 2x text | Body text scales | 1280px |
|---|---|---|---|---|---|
| CoCivium W01 | CoCivium/CoCivium @ claude/w01-extver-r0-20261129 (6414033d) | cosites261118-preview/cocivium-home-w01/index.html @ c49e024f | **186px overflow** | **No** (`body{font:18px/...}`) | OK |
| CoCivium W01 r2 | same | cosites261118-preview/cocivium-home-w01/r2/index.html @ c1e066d3 | **148px overflow** | **No** (`body{font-size:18px}`) | OK |
| InSeed hotfix | CoCivium/InSeed @ claude/dispatcher-inseed-trust-hotfix-20261129 (fbe1bbd3) | index.html @ 86d9266c | **12px overflow**, `.signal` caption clipped | **No** (`16px`) | OK |
| InSeed front-door doc | CoCivium/InSeed @ docs/inseed-frontdoor-20261129 (c8228594) | index.html @ a0eda43e | **12px overflow**, caption clipped | **No** (`16px`) | OK |
| CoPolitic r2 | CoCivium/CoPolitic-site @ claude/dispatcher-copolitic-r2-integrated-20261129 (76f5f343) | index.html @ b00ad82d | **47px overflow** | Yes | OK |
| CoPolitic minimal | CoCivium/CoPolitic-site @ cosites/copolitic-minimal-public-20261121 (c33f00f6) | index.html @ 6ed84daa | **43px overflow** | **No** (`body{font:17px/...}`) | OK |

Since 2026-11-20, three candidates newly lock body text to pixels (WCAG 1.4.4 risk). Every overflow starts at the `h1`
or the hero, the same pattern as before.

## Remedies, verified by injection only (`remedy_*.json`: 0 findings, text scales, for all six)

These keep each design's size: px goes to the equal rem, 16px = 1rem.

```css
/* all six: wrap long words; let flex/grid children shrink */
body { overflow-wrap: break-word; hyphens: auto; }
main * { min-width: 0; }
/* body text in rem instead of px */
body { font-size: 1.125rem; }   /* CoCivium W01 and W01 r2 (was 18px) */
body { font-size: 1.0625rem; }  /* CoPolitic minimal (was 17px) */
body { font-size: 1rem; }       /* InSeed (was 16px), plus: */
a.button { display: inline-block; max-width: 100%; overflow-wrap: anywhere; }
.signal { height: auto; overflow: visible; }
```

A person should still check visually (InSeed decorative rings). The fixes are for each owner to apply in their own namespace.

## Suggestion
One shared rule, "body text in rem, never px, and `overflow-wrap:break-word` on body", in whatever site template or
checklist the three sites share would stop this recurring. `../../resize_text_r0.cjs` can gate it in CI.
