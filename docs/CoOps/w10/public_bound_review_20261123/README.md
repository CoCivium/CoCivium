# W10 J18: review of what is now headed to the public (2026-11-23)

**Status:** source review only. Four patches are prepared but not applied. What is actually being served is unobserved from this session. LOCAL_ONLY.

**Inputs:**
- InSeed `main` `d4f63d0e` (the "human-first prelaunch front door", served at `inseed.com` via CNAME);
- CoPolitic `cosites/copolitic-minimal-public-20261121` `f0feaddb` (five files, aimed at a GitHub Pages URL).

| | InSeed main | CoPolitic minimal |
|---|---|---|
| axe A/AA | 0 violations; 9 colour-contrast checks undecided (decorative layer) | 0 / 0 (strict CSP, no scripts) |
| Those 9, measured on rendered pixels | all pass (6.4–13.6 at the 5th percentile) | n/a |
| Keyboard, screen-reader view, reflow, spacing | pass | pass |
| Focus not obscured (2.4.11/2.4.12) | pass | fixed help pill partly covers 4 targets at 390px |
| Forced colors | **primary buttons become bare text** | pass |
| Other | **286 repo files served beside the front door; 112+ indexable legacy pages; no robots.txt** | links visitors to privacy-held `www.cocivium.org` |
| Reading ease (Flesch) | 25 (hard) | 52 (fairly plain) |

**Patches** (`patches/`; each applies cleanly on the remote tip and causes no regressions):
- InSeed `0001`: forced-colors outline on buttons.
- InSeed `0002`: `robots.txt` indexing only `/`. This is advisory; the durable fix is an allowlisted Pages folder, as CoPolitic minimal-public already does.
- CoPolitic `0001`: `scroll-padding-bottom` so focus clears the help pill.
- CoPolitic `0002`: link CoCivium to its public repo until `www` is cleared.

**Tool:** `tools/w10_fanin/visitor/` now has `obscure_edge.cjs` and `pixel_contrast.cjs`, and the control test is at 19/19. My first version of the focus probe falsely flagged wrapped links; I fixed it and added a control case.
