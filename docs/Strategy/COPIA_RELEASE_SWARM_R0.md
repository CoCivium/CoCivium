# CoPIA (Push It All): release swarm with one human go-ahead (R0)

**State:** working local tool, dry-run tested on CoPip edition-1.5 (2026-12-20: G0 PASS, G1 PASS, GitHub live, five store channels held). Not yet a qualified multi-channel release.

## Why

rick holds the accounts and the final say; Claude, ChatGPT and FU do the work. Release should need **one** human act, "Push It All", not a dozen courier steps, while every gate that protects people still holds.

## Builds on these priors (does not replace them)

| Prior | What CoPIA takes from it |
|---|---|
| [CoStageReview+](../Architecture/COREVIEW_PANEL_LIFECYCLE_R0.md) and `scripts/CoStageReviewGateR0.py` | RELEASE is one stage of nine; the review panel uses its seats (PROPOSAL, FORMAL_CHECK, EMPIRICAL_CHECK, CHALLENGE, PERSPECTIVE, PROVENANCE_CHECK, SYNTHESIS) and its nonclaims |
| [CoMVP+ / CoLockStep+](../Architecture/COMVP_COLOCKSTEP_SOURCE_RELEASE_R0_20261109.md) | keep the last qualified head live; a held release never overwrites it; roll back by exact revision |
| [CoFireworks readiness](../Launch/COFIREWORKS_READINESS_R0_20261024.json) | spark, first real flame, public fireworks: a store listing is not adoption |
| [PRELAUNCH](../../PRELAUNCH.md) | fair access: free or lowest price, no paid queue-jumping, early access is not early ownership |
| [CoTerms](../coterms/coterms-public-r0.json) | CoReceipt, CoDeed (one per channel), CoExPublic (the public edge stays explicit), CoGateway |
| [CoOmniVersa release](COOMNIVERSA_RELEASE_R0.md) and [distribution map](COOMNIVERSA_DISTRIBUTION_R0.md) | the loop and the channel list |
| [Game-first soft-quarantine stack](COGAMEFIRST_SOFT_QUARANTINE_STACK_R0.md) | CoPlay up to the gates; CoWork past them, where effects reach many people |

## Gates

1. **G0 FORMAL_CHECK:** the numbered release records a clean validator run (EPUBCheck 0 errors, or tests pass).
2. **G1 REVIEW PANEL:** the release records its panel: emulated seats plus a human where stakes are high.
3. **G2 HUMAN GO-AHEAD:** rick types `PUSH IT ALL` once for the whole swarm. Without it, CoPIA only dry-runs.
4. **G3 PER-CHANNEL EDGE:** API channels run; browser-only stores open with files staged, and the final Publish is rick's click or his "publish it" to Claude/FU.
5. **G4 CoRECEIPT:** one receipt per channel with explicit nonclaims (opened is not published; submitted is not live).

## Credentials

Never in scripts, repos or chat. Stores are reached through sessions rick has signed into; any vault use is rick unlocking it at run time. Identity checks, tax numbers and bank numbers are always rick's own entries.

## Run

```
pwsh -File scripts/CoPIA/CoPIA.ps1 -Pub CoPip          # dry run
pwsh -File scripts/CoPIA/CoPIA.ps1 -Pub CoPip -Go      # asks for PUSH IT ALL
```

The live copy runs from rick's `Documents\CoPIA`; this repo copy is the reviewed source.

## Successor jobs

- Flip Kobo (after review) and KDP (after ID check) to `live` in `copia.channels.json`.
- Add API runners where a store offers one (Internet Archive `ia` CLI; GitHub already automatic).
- Make the review panel a file per release (seat-by-seat) so G1 checks seats, not just a mention.
- FU: run CoPIA dry-runs on its own releases; add an FU channel set at FU r1.

## Local reading copies

scripts/CoPIA/Sync-Ebooks.ps1 keeps rick's latest readable deliverables in Downloads\ebooks (books by latest GitHub release, plus essays and submissions). Runs daily at 7:43am on the X2 (task CoCivium-Ebooks-Sync) and after every CoPIA push. Read-only on GitHub.
