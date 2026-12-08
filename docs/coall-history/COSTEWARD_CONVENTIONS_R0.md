# CoSteward operating conventions (spec, R0, 2026-12-08)

How work on CoCivium's machines stays recoverable, checkable and independent of any one AI provider or session.

1. **HANDOFF.md**: the current state and next deeds of a work lane, in plain Markdown. Any session (any provider) resumes from it. Chat memory is not canon.
2. **receipts.jsonl**: one JSON line per job: `job`, `ts`, and the evidence (hashes, counts, PR/commit, pass/fail). One job = one receipt. Corrections are new receipts that supersede, never edits.
3. **TOOLBELT.md + TOOLS.md**: the read-first card for every session: how to reach the machine, services, scheduled jobs, scripts, landing pattern, what stays private. TOOLS.md is regenerated weekly by a scan, so tools are discovered, not remembered.
4. **Attention ledger** (`attention_turns.jsonl`): one line per human turn with `relay` = the human had to *do* something (paste, click) rather than *decide*. Targets: relay share < 10%, jobs per human turn > 5.
5. **CoHealth SLOs**: probes every 5 minutes (services up, triage answers, backup/discovery/rollup freshness, disk), 7-day availability and error budget per objective; the probe also heals its own services.
6. **Registry** (schema only): accounts and live sessions as metadata (provider, role, plan, status, which password-manager item holds the login). Never secrets or addresses.
7. **Landing**: isolated worktree from `origin/main` -> new branch -> secret/privacy scan -> push -> read-back -> PR -> merge only under standing approval -> receipt. Public repos are archived by Software Heritage on every push.
8. **Fail closed**: a check that cannot run blocks the action; every destructive change is preceded by a verified backup and comes with an undo line.
