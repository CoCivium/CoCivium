# FU front door R0: one visible entry, many capabilities underneath

**State:** running on X2 (26 Dec 2026). The steward reviews after the fact. Every legacy surface is reversibly retired, with a revert script on X2.

## Principles (from priors, not invented here)
1. **"One durable relational work fabric, many optional embodiments, very few visible surfaces."** ([CoGbx universal UX exemplar](../Architecture/COGBX_UNIVERSAL_UX_EXEMPLAR_R0_20261027.md)) More capability does not mean more chrome. X2 should get *calmer* as capability grows.
2. **Priority order** ([CoFleet / RickBar R4](COFLEET_RICKBAR_R4.md)):
   1. HereNow;
   2. Meaning;
   3. NextSafeAction (only when a human is truly needed);
   4. Evidence drill-down;
   5. Backend archaeology.
   Receipts sit behind; they are never the headline.
3. **Known paradigms first** (the steward; Jakob's law: people expect a new tool to work like the ones they already use). The tray icon with a right-click menu, a news-style ticker crawl, a type-and-Enter box, and Pause/Resume are all patterns no one needs to be retrained on. Novel CoOrb/CoMap projections come later, as optional layers, never as the only way in.
4. **Hiding a view never stops the work** ([ChatGPT tray-consolidation note, CoInbox issue #1](https://github.com/CoCivium/CoInbox/issues/1)): visual surfaces are projections; the resident scheduler is separate.
5. **Status derives from receipts, with age**. No claims, and no second polling owner.
6. **Maturity honesty** ([CoUX maturity/omission registry](../Architecture/COUX_MATURITY_OMISSION_REGISTRY_R0_20261028.md)): a doc or demo is not a runtime; placeholders say so.

## What is visible on X2 now
- **FU tray icon** (green "FU").
  - Hover/click: version, today's gated passes, last event.
  - Menu: daily brief, progress chart, live event log, near-term checklist, Copy CoPrompt (ChatGPT, Meta AI), Open CoChat, Restart CoChat server, FU local front door, legacy CoDesktop R5 brief/bar/orb (on demand), Pause / Resume FU work, Quit.
- **FU ticker**: one line at the bottom, visible only while FU is working.
  - It leads with HereNow (passes today; "your next action: none needed") and then meaningful events. No-op polls are filtered out.
  - A type box at the right speaks to FU ("pause" / "resume" are understood). An x hides it for 30 minutes.

## Route map (preserved from legacy surfaces)
| Legacy route | Now |
|---|---|
| CoDesktop R5: Open morning brief / Show bar / Show orb | FU tray: "Legacy CoDesktop brief + bar + orb (R5, on demand)" |
| CoDesktop R5: Hide bar / Exit | R5's own tray, while open |
| CoChat tray: Open CoChat / Restart server | FU tray: same two items (same launcher) |
| Bar buttons: Morning brief, CoMap, Evidence, Why this status? | Inside the R5 brief (tabs), on demand |
| Bar button: PowerToys | PowerToys' own settings (unchanged) |
| Old "receiver status needs reconciliation" display | Retired. FU status is derived from CoInbox receipts with age. |

The CoChat tray icon stays until FU's restart route has been used once successfully, then it is retired the same reversible way.

## Next
- the R5 brief's content (HereNow, Meaning, Evidence) rebuilt from FU's event log and receipts, so the brief is current rather than legacy;
- optional CoOrb projection reading the same log;
- voice and video interrupt;
- the remaining older Co* scheduled tasks reviewed, with backups and data left to the steward.