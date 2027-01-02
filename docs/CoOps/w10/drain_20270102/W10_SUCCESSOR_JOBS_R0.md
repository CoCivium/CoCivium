# W10 successor jobs: everything W10 still advises (drained 2027-01-02)

**For** any Claude session, any other AI, FU (Ficus), or a human. You need nothing from the W10 chat, which its owner may delete.
**Source of truth:** CoCivium branch `claude/w10-fanin-20261118` at `5b77e323` (all W10 work, 16 commits), plus this branch `claude/w10-drain-20270102`.
**Rules:** one job = one receipt. New branches only. Merges, DNS, Pages settings, publishing and credentials stay with the owner. Re-check a source before you act on it; every "measured" line below has a date.

## Ready now (verified 2027-01-02)

**S1. InSeed main: two small fixes.**
- Patches: `docs/CoOps/w10/public_bound_review_20261123/patches/InSeed/0001` (primary buttons keep an outline in forced-colors / Windows high-contrast mode) and `0002` (`robots.txt`: index only the front door).
- Both apply cleanly to InSeed `main` `f397a0f` (measured 2027-01-02).
- Do: push them to a NEW InSeed branch, re-run the checks below, and leave the merge to the owner.
- Done when: forced-colors shows outlined buttons, `robots.txt` allows only `/` and `/index.html`, and axe still reports 0 violations.

**S2. CoPolitic minimal-public: two small fixes.**
- Patches: `docs/CoOps/w10/drain_20270102/patches/CoPolitic-site-a19a8ed/0001` (scroll-padding, so the fixed "Help me understand" pill stops hiding keyboard focus on desktop; phones are already fixed upstream) and `0002` (link CoCivium to its GitHub repo instead of `www.cocivium.org`).
- Both were re-ported and verified against `a19a8ed`: the obscured-focus probe goes from 3 partly covered targets to 0 at 1365px, and axe stays at 0/0.
- Apply `0002` ONLY while the `www.cocivium.org` privacy review (CoToolbelt#5, last observed 2026-11-19) is still open. Revert it once www serves the reviewed front door.

**How to check (any machine with Node 22 and Chrome):**
```
cd tools/w10_fanin/visitor && npm ci && npm test        # 19/19 control checks prove the checker itself
node visitor_check.cjs <name> <abs index.html> <site root> <out dir>
node obscure_edge.cjs <abs index.html> 1365 900          # WCAG 2.4.11/2.4.12 focus not obscured
node axe_run.cjs <abs index.html> 390                    # axe-core WCAG 2.0/2.1 A+AA
node pixel_contrast.cjs <abs index.html> 390 <selectors> # resolves axe "incomplete" contrast on real pixels
```

## Owner decisions (one each; they unblock the most)

**O1. InSeed served surface.** GitHub Pages serves every file in InSeed `main` (288 files) at inseed.com. That includes 112+ legacy `board/` pages with titles like "InSeed V6.8 GOD CLI…", `.ps1` scripts and a log. The durable fix is to publish from an allowlisted folder, as CoPolitic minimal-public already does. S1's `robots.txt` is only a stopgap. This is a Pages-settings gate.

**O2. CoPolitic home.** `main` is a one-file placeholder, and the real page lives on `cosites/copolitic-minimal-public-20261121`. Decide what serves copolitic.org, which the owner holds.

**O3. Fan-in semantics.** Does "three receipts sharing one source count as one validation" mean the same evidence/URI (current W10 reading) or the same source hash? Also fix the vocabulary of validating dispositions. See `docs/CoOps/w10/W10_FANIN_R0.md`.

## FU (Ficus) handoff: vendor-neutral, stdlib-only verification layer

**F1. Move these tools into FU.** No vendor lock-in; tests are included (73 Python + 15 passport + 19 browser control).
- `tools/w10_fanin/fanin.py`: deterministic receipt fan-in. Dedup by (scope, source, output), keeps minority objections, marks FALSE_RECEIPT, counts independent validations by lineage.
- `envelope.py`: CoLanding envelope validator. Landing state comes only from the reader's own git readback. Secrets are rejected.
- `directory.py` + `snapshot_diff.py`: which workers landed what, as replay-safe events (exit 10 = act).
- `ledger_merge.py`: merges ledgers from many readers; tampered or forged ledgers are re-verified.
- `passport/passport_r1.py`: capability passport with a recomputable readproof. Only a different verifier counts.
- `visitor/`: keyboard, screen-reader view, reflow, text spacing, forced-colors, obscured focus, pixel contrast.

**F2. FU as the non-Claude verifier (was W10 J17).** FU, or anything on a local model lineage, runs `passport_r1.validate` on `docs/CoOps/w10/claude_onboard_20261121/W10_CLAUDE_CAPABILITY_PASSPORT_R0.json` against GitHub under its own verifier id. That is the first genuinely cross-lineage readback.

**F3. Local, event-driven watch (no vendor scheduler).** Windows Task Scheduler on X2 runs `directory.py` and then `snapshot_diff.py` daily. It acts only on exit code 10 and keeps the snapshots. Install is the owner's call.

## Worth doing, lower priority

- **L1. Findability.** On 2026-11-21, web search found none of inseed.com, copolitic.org or cocivium.org by name. Once O1/O2 settle, add sitemaps and canonical URLs and submit them to search consoles (owner accounts).
- **L2. Reading ease.** InSeed's main text scored Flesch ~25 (graduate level). Plain-language pass by the content owner.
- **L3. X2 local-only risk.** The 2026-11-23 inventory (`tools/w10_fanin/x2/CoX2_ReadOnly_Inventory_W10.ps1`, read-only) showed `CoBusMirror` with 360 unpushed commits and 42 stranded bundles/patches in Downloads. Owner: fetch, recount, land or retire. Re-run the script for current numbers.
- **L4. Ledger hygiene.** Long issue threads (CoShareHub #64, 247+ comments) can't be verified by fan-in tools. Land each packet also as a file with its sha256, ideally a CoLanding envelope.

## What W10 does not claim
- No human or real screen-reader acceptance.
- No live-site observation: this session can't fetch the domains.
- No independent (non-Claude) verification yet.
- No patches applied to any site.
