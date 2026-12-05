# CoGuardian R9 versioned one-owner shadow | Source and exact readproof

**CoHereNow | X2, 2026-11-30 ~16:57 UTC:** The **existing Guardian** continues to protect **CoBar R7 PID 59440**. A separate source-only R9 successor recognizes that R7 is already elected and returns `HEALTHY_R7_NOOP_R9_RELEASE_HELD`. It does **not** reconfigure `CoGuardianTrayWatchdogR0`, create a scheduler, start an R9 bar, or claim any hosted-provider continuity.

## New evidence that matters

- [Pure one-owner policy](CoGuardianR9OneOwnerShadowPolicy_R0.py) and [negative controls](Test-CoGuardianR9OneOwnerShadow_R0.py): [**54/54 PASS**](R9_OWNER_SHADOW_QA_20261130T165554506323Z.json). Typed HOLD decisions include missing source pins, altered task principal/action/triggers, bad/missing clock, duplicate or unknown native bar, unexpected R9 owner, intentional user/OS exit, uncertain postboot origin, and mismatched PID. None can cause a native restart.
- [One-shot native X2 observer](Observe-CoGuardianR9VersionedShadow_R0.py): [**PASS R7 elected; R9 HOLD**](R9_VERSIONED_SHADOW_20261130T165633293045Z.json), SHA-256 `6294bab7cd1a24f834b870b541cd279d7140b1c03de90ca141e87ff4c3af0f74`. It requires actual `-File` launcher command identities and the current Guardian Task Scheduler state, plus exact source and 54-case QA pins.
- **Discovered blocker:** The incumbent R7 Guardian's `Get-BarProcesses` regex searches `Start-CoDesktopR5_R[0-9]+\.ps1`, which matches its original R7 starter but **not** `Start-CoDesktopR5_R9_R8_CoTray_R0.ps1`. It can also count an observer's *command string* as though it were a native bar. [Reproduction suite](Test-R9NativeProcessCensus_R1.py) and [**8/8 PASS regression receipt**](R9_PROCESS_CENSUS_QA_R1_20261130T165714230595Z.json), SHA-256 `058aef13a1ffca7aabae9526eba4456caa62fbfc6e14272d75a364120b9be72b`. **Do not reuse the old R7 census to elect or recover R9.**
- [Independent same-X2 reader](Verify-CoGuardianR9VersionedReader_R0.py) checked exact shadow receipt SHA, QA hashes, actual R7 native process, one R7 Guardian Task Scheduler action, original triggers, and fresh status. [**PASS exact local readproof**](R9_VERSIONED_READPROOF_20261130T165746284040Z.json), SHA-256 `cdf24f59b80528ef44b7757463484f2d1c4e4c8fbfa0e2765dd4aaec857ae6f3`.
- [Typed custody graph](R9_VERSIONED_SHADOW_CUSTODY_R0.json) has **nine selected source/receipt objects**, zero identical-hash duplicate candidates within that limited set, and explicit missing relations for R9 Guardian lease, native owner change, actual Windows session exit, CoTime receiver ACK and off-host continuity. Local graph SHA-256: `7f0b140151e05036c2e0868183ac571deed0f7f4d450ac02efea8988314a549a`.

The original [Guardian R9 lease/rollback bootcard](../README.md) still describes the **separately proven disabled disposable Task Scheduler update/restore/delete rehearsal**, not a live R7→R9 rollback. This shadow successor consumes the proof, but **does not issue or satisfy a live versioned Guardian lease**.

## Control plane and exit safety

**Verified source scope:** the new shadow policy returns a verdict; the observer writes one immutable private receipt when invoked, not on a timer. Its output is neither a permission token nor a running service. Actual owner election must be a distinct authorized actuator with a machine-owned, versioned Guardian task action, independent exact receiver proof, two-sample idle/closed-Brief qualification, and a source-pinned **transactional rollback** of both the task and native host.

A missing R7 process after an intentional `USER_EXIT`, `CONTROLLED_STOP`, `SMOKE_STOP` or `OS_SESSION_ENDING` remains **HOLD**. A no-owner state without trusted event provenance is also **HOLD**. In particular, do not auto-launch R9 after a frozen ChatGPT browser, because browser/session absence does not prove a desktop crash.

**Original X2 live holder at tested readback:** `CoGuardianTrayWatchdogR0` had one R7 wrapper action, one minute + logon triggers, Task Scheduler last result 0, and R7 remained the only observed native bar. The unrelated visible legacy `TASK_WARNING`, CoCrystalMorph placeholder submenu and historical CoTime source age are **not repaired by shadow source**.

## Recovery if this chat ends

- Review the existing **draft** [PR #509](https://github.com/CoCivium/CoCivium/pull/509) and this exact versioned source/checkpoint.
- On X2 read the live `D:\CoCivium\CoFarm\CoDesktop\CoSessionContinuity_20261130_R0\HEAD.json` and re-hash its referenced checkpoint. A saved observation may already be stale.
- Re-read the **actual task action/triggers** and native `-File` CoBar process list, not a substring-based census. If source and OS evidence drift, return HOLD.
- Continue only with **a versioned, non-actuating R9-aware Guardian candidate** and an explicit lease/rollback contract. No new scheduler or second CoBar process is required for that source work.

**Lifecycle:** `VERIFIED_LOCAL` source; `PICKED_UP_BY_SAME_X2_LOCAL_READER` for selected receipts; `DRAFT_REVIEW_CUSTODY` in GitHub; `R9_GUARDIAN_LEASE_NOT_ISSUED`; `NATIVE_R9_NOT_ELECTED`; `CoEx_NOT_PROVEN`; `UX_ACCEPTANCE_UNPROVEN`.

`LOCAL_IS_NOT_LANDED` · `VALIDATION_IS_NOT_ACCEPTANCE` · `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF` · `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE` · `HASHING_IS_NOT_SEMANTIC_INGESTION` · `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`.
