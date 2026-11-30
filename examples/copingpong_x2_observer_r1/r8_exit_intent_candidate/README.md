# R8: explicit-exit vs Windows-session-ending recovery candidate

**Observed on X2:** 2026-11-30 at approximately 15:43–15:47 UTC.  
**Current effect:** `VERIFIED_LOCAL_R8_SOURCE_CANDIDATE_AND_SYNTHETIC_POLICY`. **No live R8 promotion or scheduled-task change.** The elected CoBar remains R7 in PID 59440 at the last sampled check.

## The defect, not another name for the same promise

The deployed native R7 starter writes `last_exit.json.state=STOPPED` from its unconditional `finally` block whenever ordinary .NET/PowerShell cleanup runs. The code does not distinguish:
- A person choosing **Exit all surfaces**;
- A source-bound controlled maintenance stop;
- A smoke-test exit;
- A Windows sign-out/shutdown that raises a WPF session-ending event; or
- An unclassified process exit.

Its current Guardian R3 recovery decision appropriately HOLDs on a matching clean `STOPPED` receipt after reboot. That avoids silently violating user intent, but can also block the next boot. **Registering a logon trigger alone cannot settle this semantic ambiguity.**

## What this candidate changes

[`Start-CoDesktopR5_R8.ps1`](Start-CoDesktopR5_R8.ps1) is a **separate, versioned, non-elected source successor**, constructed only after verifying the exact SHA-256 of R7 and its four supporting files. Its additive exit code tags the *process-authored* `last_exit.json` receipt:

| Exit origin | Typed `exit_reason` | Default recovery disposition |
|---|---|---|
| Native bar/orb menu **Exit all surfaces** | `USER_EXIT` | HOLD, honor explicit person stop |
| Native StopRequest (controlled maintenance) | `CONTROLLED_STOP` | HOLD until authorized successor election |
| Synthetic timed smoke-test exit | `SMOKE_STOP` | HOLD |
| WPF `Application.SessionEnding` event while no explicit stop is recorded | `OS_SESSION_ENDING` | Eligible *only if* real OS boot epoch and all source/receiver checks independently agree |
| Unclassified cleanup | `UNCLASSIFIED_EXIT` | HOLD |

The source marks an OS session-ending **candidate** only if its event is actually raised. That event could be missed, process cleanup could fail, and it does not amount to a cryptographically authenticated OS shutdown. No claim of operational recovery follows merely from subscribing to it.

[`Resolve-CoR8PostBootDecision_R0.ps1`](Resolve-CoR8PostBootDecision_R0.ps1) is a **pure test policy**, *not* installed into the existing Guardian task. It explicitly requires a prior qualified native receiver, exact WorkID and source-ACK provenance supplied by the caller, a real boot-time discontinuity, no other live native owner, bound exit timestamps and a recognized exit origin.

The R7 WorkPad and native adapter files copied into the X2 candidate directory were byte-for-byte pinned. The draft review source relies on the previously committed [R7 native source and dependencies](../r5_auto_r7/README.md); it is not a standalone installer.

## Evidence

- [`Test-R8ExitSourceR0.ps1`](Test-R8ExitSourceR0.ps1): **9/9 PASS**; native PowerShell parser, WPF `System.Windows.Application.SessionEnding` event reflection, modified UI/StopRequest/smoke exit sites, default unknown, unchanged WorkPad dependency.
- `Start-CoDesktopR5_R8.ps1 -WorkPadTestOnly`: **15/15 PASS**, including native synthetic input/button paths and no live R7 mutation. This test was observed in the X2 tool session; its raw test JSON is not treated as a persistent real user acceptance receipt.
- [`Test-R8ExitDecisionR0.ps1`](Test-R8ExitDecisionR0.ps1): **32/32 PASS**; user-stop and controlled-stop suppression, new/old process distinctions, duplicate owners, wrong WorkID, insufficient exact ACK, invalid times and event provenance.
- [Source qualification receipt](R8SourceQA_20261130T1545547367Z.json), local SHA-256 `883fdcbed98e4d59809dbe4b1d7bf4ad6f003f2e270bd90d6a7d67b1a6067193`.
- [Policy qualification receipt](R8PolicyQA_20261130T1546350220Z.json), local SHA-256 `4125df322f266cc4f79295f05ea9f085b08546294e6f7c4a0d9473e25debc71c`.
- [Custody/effect contract](CUSTODY_AND_EXIT_INTENT_R0.json) distinguishes local source, GitHub review custody, selected tests, missing receiver effects and proof boundaries.

**Versioning note:** the canonical X2 `Start-CoDesktopR5_R8.ps1` file has SHA-256 `ca3d30a28dca14fbc0442d647f6f6e4dd2a6e3065e9ff2a3e8ee2ff97f6d4d3e`. The draft GitHub source was transferred as normalized text, so do not use that original byte hash as a claim about GitHub's line endings. Exact text readback, rather than identical on-disk file bytes, is the publication check.

## Parallelism and effect rails

Four independent read/test lanes were exercised on X2 during the wave: running host/Guardian status, startup collision discovery, native exit-origin instrumentation and negative-control policy tests. **Only source staging and the existing draft PR are mutated.** No second scheduled task, no new live CoBar, no reboot, and no external message.

The proposed larger evolution loop is *many independent readers, proposers, model challengers and testers*, with **one elected effect writer per collision domain** and exact source/receiver readproof. A wide proposal field is not proof of equivalent physical worker capacity.

## Remaining live gates

1. Version-pin a genuine R8 single-owner native promotion and current-R7 rollback. Require a live R8-generated `last_exit.json` with `exit_reason` and real PID identity.
2. Bind the tested policy into a separately qualified Guardian successor. **Do not replace the current working Guardian R3 or reinterpret a legacy R7 exit receipt as R8.**
3. Under a controlled interruption window, verify real explicit user exit, real Windows session-ending callback and one-owner restart behavior.
4. Test an actual Owner logon and eventual reboot only when machine work is safe to interrupt. Until then, `LOGON_TRIGGER_REGISTERED` and `REBOOT_RECOVERY_UNPROVEN` remain the correct states.

**Nonclaims:** `LOCAL_IS_NOT_LANDED`; `VALIDATION_IS_NOT_ACCEPTANCE`; `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF`; `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE`; `HASHING_IS_NOT_SEMANTIC_INGESTION`; `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`; `SOURCE_QUALIFIED_NE_DEPLOYED`; `SYNTHETIC_BOOT_NE_REAL_REBOOT`.
