# Native PowerShell Guardian R9 successor | Shadow-only, no task mutation

**CoHereNow (X2, 2026-11-30 17:20 UTC):** the incumbent `CoGuardianTrayWatchdogR0` continues its one-minute/logon recovery routine for native **CoBar R7 PID 59440**. R9 is **not** the elected owner. The source now has a native PowerShell version-aware one-owner census which can read and classify the composed R9 starter without mistakenly counting an observer command.

**Status:** `VERIFIED_LOCAL_SOURCE`; `PICKED_UP_SAME_X2` (selected exact-source reader); GitHub `DRAFT_REVIEW_CUSTODY`; `R9_GUARDIAN_LEASE_NOT_ISSUED`; `NATIVE_R9_NOT_ELECTED`.

## Evidence

- [`Invoke-CoGuardianR9NativeShadow_R1.ps1`](Invoke-CoGuardianR9NativeShadow_R1.ps1) implements **only** `-Mode Inspect` (read-only current OS/Task Scheduler inspection, one private receipt) and `-Mode TestOnly` (in-memory synthetic inputs, one private QA receipt). There is no Act mode, task registration or CoBar process start/stop.
- [Native negative-control receipt](GUARDIAN_NATIVE_R9_QA_20261130T1719519125277Z.json): **25/25 PASS**. Cases cover exact R7/R9 launchers, quoted/unknown `-File` invocations, false observer `-Command` mentions, duplicate owners, missing owner, source/trigger/settings drift, R7 PID and heartbeat, failed Guardian, CoTime ACK boundary and held release fence.
- [Live native shadow observation](GUARDIAN_NATIVE_R9_SHADOW_20261130T1719568042252Z.json): **`PASS_R7_NATIVE_OWNER_R9_LEASE_HELD`**, verdict `HEALTHY_R7_NOOP_R9_RELEASE_HELD`, exactly one recognized owner `R7`, PID `59440`. R9 task lease, native process startup and scheduled task mutation all false. At that observation point, the observed CoTime source was about **318 seconds old**, independently of the native UI timer.
- [Independent X2 reader](Verify-CoGuardianR9NativeShadow_R1.py) and [exact-object receipt](NATIVE_R9_READPROOF_R1_20261130T172044858475Z.json): **`PASS_SAME_X2_NATIVE_R9_SHADOW_EXACT_READPROOF`**. Readback verifies the native source hash, negative-control and observation receipts, real Guardian task action/triggers and last result, current R7 process, status currentness and no disposable task residue. **Not an off-host receiver.**
- [Selected custody relation graph](NATIVE_R9_SELECTED_CUSTODY_R0.json) records five selected source/receipt objects, source hashes, zero identical-hash duplicates in this bounded set, lifecycle states and missing relations. No full CoFarm/CoStead scan is claimed.

The first version R0 `Inspect` wrote a successful live receipt but its *reporting line* exited with an error because an optional `error` property was missing under PowerShell StrictMode. The versioned R1 source fixes that field; R1 `TestOnly` and `Inspect` both completed successfully. A first independent reader used an unnecessarily altered hash string; the corrected versioned R1 reader passed using one literal exact R9 source pin. Earlier files/failed checks are preserved in X2 CoFarm and are not retroactively marked successful.

## Critical inherited bug

The old [R7 Guardian recovery source](../versioned_oneowner_shadow_r0/README.md) uses an unqualified regex for `Start-CoDesktopR5_R[0-9]+\.ps1`. This detects the simple R7 filename, **misses the composed R9 `Start-CoDesktopR5_R9_R8_CoTray_R0.ps1`**, and could mistake text in a diagnostic `-Command` as a running native host. Previous [8-case regression proof](../versioned_oneowner_shadow_r0/R9_PROCESS_CENSUS_QA_R1_20261130T165714230595Z.json) established the defect. The new native PowerShell source uses a real `-File` launch argument, separates the two exact paths, and holds unknown or multiple owners.

## Exact effect boundary and next deed

The *live* R7 Guardian task remains pinned to `CoGuardianPlusR7_R6.vbs`. It was neither altered nor redirected. The last on-X2 current check showed Guardian task result **0** and the native R7 bar visible; no R9 process or extra scheduled task was started. Existing CoCrystalMorph placeholders and CoGuardian `TASK_WARNING` remain visible in the old desktop UX. The source-only candidate does not resolve those user-facing defects yet.

The prior [Guardian lease and transactional rollback rail](../README.md) proved that a **disabled disposable Task Scheduler entry** could be created, updated from corrected XML, rolled back and deleted with no residue. This is **not** live R7→R9 cutover rollback, nor a real Windows boot/OS session-ending test.

**NextSafeAction:** Reconcile this corrected native census into **one versioned Guardian R9 lease successor**, maintain the single elected task and R7 owner until a current lease and restore path are proven, then perform an explicitly authorized single-owner cutover with rollback and native UI acceptance. Never infer interruption authority from a chat session ending or from standing permission to do source work.

**Recovery after session interruption:** verify current `D:\CoCivium\CoFarm\CoDesktop\CoSessionContinuity_20261130_R0\HEAD.json`, inspect this source and current X2 Task Scheduler action, rehash selected receipts, then independently qualify the next state. A GitHub draft PR is not `main`, deployed runtime, CoEx, canon or public release.

`LOCAL_IS_NOT_LANDED` · `VALIDATION_IS_NOT_ACCEPTANCE` · `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF` · `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE` · `HASHING_IS_NOT_SEMANTIC_INGESTION` · `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`.
