# Legacy inboxes and relays on X2, R0 (inventory, 27 December 2026, 11:58)

*Steward: we've had many inbox-like things and relays over time. Goal: one front door for incoming work (CoInbox, through FU's scheduler), with everything else migrated or retired at the source. Rule from today's patterns: retire the list, not the symptom, and keep a backup and a one-line undo.*

## Still firing

| Task | Cadence (observed) | What it seems to be | Proposed fate |
|---|---|---|---|
| CoPing_CopyBlock_InboxProcessor_1min_V05 | every minute, since June 2026 | Old copy-block inbox processor (CoCiviumExe era) | **Retire** once a check confirms nothing still drops files into its folder |
| CoBreather-Intake-R0-20261216 | frequent | Intake worker (CoBreath) | Read first; probably **migrate** into an FU scheduler job |
| CoDrain-Ingest | frequent | Ingests ChatGPT exports (ChatGPT-Carry) | **Keep for now**: does real work (the CoDrain lineage). Migrate into FU later |
| CoCGX02-ExportWatch | frequent | Watches for ChatGPT export files | **Merge** with CoDrain-Ingest (one ChatGPT-export lane) |
| CoHistoricalIntakeR0_20261201 | every 15 minutes | Historical-session intake behind a stopped gate | Read first; likely **retire** (its gate is stopped) |
| CoCiviaMentionLocalShadowHourly | hourly | Watches for CoCivia mentions (local shadow) | **Migrate** to an FU job, or retire if nothing reads its output |
| CoCivia-WeeklyDispatchDraft | weekly | Drafts a weekly CoCivia dispatch | Keep; check its output is still wanted |
| CoBackup-OpenWebUI | daily | Backs up CoChat (Open WebUI) | **Keep** (backups are never cosmetic) |

## Already stopped firing (last run 7-8 Dec 2026)

CoCPGuardedWakeR20, CoEvWakeR8, CoRunOvernightAuditR12 (the CoPingPong AutoPickup family). These are one-shot or expired triggers. **Retire**: unregister them, keeping exported XML backups.

## Also outside X2

The CoCivia agent inbox (cocivia@agentmail.to) emailed real people in November. Under today's rules, outreach is staged as drafts and sent only by rick. Any remaining automatic sending from it should be **confirmed off**.

## Method (Thursday round, or FU's self-job)

1. For each task: read its script, list what it reads and writes, and when its output was last used.
2. Classify it: keep, migrate into FU scheduler, merge, or retire.
3. Retire at the source: export the task XML to `ux_cleanup\` as a backup, unregister it, and add a line to the revert script. Remove it from W09's expected-state list if it's there.
4. Verify after one full day that nothing missed it, then log each one in the migration ledger.

**No task is removed before step 1.** Several of these were built to keep sessions from being lost, and those may still hold the only copy of something.

## Done 27 Dec 2026, 13:00 (reversible)

- **Disabled (not deleted):** CoPing_CopyBlock_InboxProcessor_1min_V05. It had run every minute since June, but its inbox had received nothing since 15 Aug 2026.
- **Disabled:** the three dead CoPingPong tasks.
- **Backup and undo:** task XML backups plus REVERT.ps1 in Documents\CoPIA\ux_cleanup\legacy_20261227.
- **Checked and left running:** CoHistoricalIntake. It is still writing state (CURRENT_R3.json at 12:54), so it's doing real work.

