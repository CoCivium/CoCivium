# X2 CoBar R7 | Unexpected-process recovery via the existing Guardian task

**Observation date:** 30 November 2026.  
**Verified effect:** after a deliberately forced termination of the elected CoBar R7 Windows process, the **already-existing** `CoGuardianTrayWatchdogR0` one-minute task autonomously launched a replacement R7 native host, which emitted its own exact historical-R6 receiver receipt. No new task was registered. The original CoGuardian tray check was preserved.

**Strict status:** `PASS_EXISTING_WINDOWS_TASK_RECOVERED_UNEXPECTED_R7_EXIT_SAME_HOST`. **Not** Windows reboot recovery, independently hosted failover, cross-vendor AI conversation, human UX acceptance, CoEx/canon or public release.

## Why this matters

R7 already performed a 15-second automatic refresh **while its native process was alive**. That cannot restart a process that has died. We elected a different, already-installed wake: the owner-scoped `CoGuardianTrayWatchdogR0` Scheduled Task, which was already running once per minute, with `LogonType=Interactive` and `MultipleInstances=IgnoreNew`.

Rather than add another daemon/task or replace CoGuardian's purpose, we introduced a versioned action wrapper that:
1. Verifies and executes the **exact pinned original Guardian VBS**.
2. Verifies the scoped R7 recovery helper's SHA-256.
3. Examines the R7 owner/process list, source pins, last native-status age, prior exit receipt, and logged-in explorer session.
4. Does nothing when the elected R7 host is healthy; refuses ambiguous or multiple native owners, stale status, source drift, wrong PID, and any **intentional/clean exit for the current PID**.
5. Only after an **unexpected, recent** R7 process disappearance, starts one pinned R7 native host. Its own existing single-host mutex provides a second collision barrier.
6. Requires the new native host to produce a PID-bound exact-R6 ACK and visible bar/orb status; records a scoped recovery event. No remote vendor session, model dispatch or new scheduled task is created.

The wrapper also preserves a private copy of the original Windows Scheduled Task XML. [Restore-GuardianAction_R1.ps1](Restore-GuardianAction_R1.ps1) independently passed a no-effect rollback preflight and can restore the original *Guardian-only* action after exact readback. No native R7 source files were overwritten.

## Failure and recovery chronology

| UTC | Observation | Evidentiary state |
|---|---|---|
| 14:21 | Pure recovery decision tests: 12/12 cases pass | `SOURCE_QUALIFIED`, not an effects test |
| 14:23 | First task-action update: existing Guardian task + R7 R1 | `PASS_EXACT_TASK_ACTION` |
| 14:24 | Existing one-minute task runs original Guardian plus R7 no-op | `PASS_HEALTHY_NOOP` |
| 14:26 | Bounded canary hard-stops R7 PID **60000** | `R7_OWNER_TERMINATED_ONCE` |
| 14:27–14:28 | **First automatic attempt fails** on zero-element process list in R1 helper; attempted fallback fails too | `HOLD_SCHEDULED_AUTO_RECOVERY`, preserved |
| 14:28 | Corrected R2 helper/shadow returns `ELIGIBLE_UNEXPECTED_R7_EXIT`; existing task action rebound to R5 wrapper, retaining same task | `PASS_TASK_ACTION_REBOUND` |
| 14:29 | Scheduled task autonomously runs the corrected helper and restores R7 as **PID 59440** | `PASS_UNEXPECTED_R7_PROCESS_RECOVERED` |
| 14:30 | Independent process verifies exact Windows task, sole native PID 59440, R6 source and new PID-bound ACK, followed by another 15.01-second timer refresh | `PASS_SCHEDULED_GUARDIAN_RECOVERED_CRASHED_R7_WITH_SINGLE_OWNER` |
| 14:32 | Subsequent Guardian invocation still exits 0; exactly one R7 process; original task Triggers/Principals/Settings match the preserved pre-upgrade XML | `PASS_POST_RECOVERY_HEALTHY_NOOP` |

The original failure was **not rewritten or retroactively upgraded**. It is explicitly recorded by [crash_recovery_receipt_20261130T1428428963891Z.json](crash_recovery_receipt_20261130T1428428963891Z.json). That receipt reports the manual fallback was tried and failed. The later 14:29 scheduled-task recovery is **a distinct successful transition**, documented by [recovery_event_20261130T142906Z.json](recovery_event_20261130T142906Z.json). The independently verified result is [IndependentGuardianQA_20261130T143006727402Z.json](IndependentGuardianQA_20261130T143006727402Z.json), with X2 SHA-256 `cd6e79153d1a0b5ea18d0be712c8245909673b9d2c4d454f967f2d48dffac03a`.

## Scope and constraints

- **Existing task:** `CoGuardianTrayWatchdogR0`, no new task or scheduler.
- **Task action now:** `wscript.exe "D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\CoGuardianPlusR7_R5.vbs"`.
- **Exact source R7:** `D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\Start-CoDesktopR5_R7.ps1` and pinned dependencies.
- **Source WorkID:** `CoObserve.IsolatedReceiver.20261130.R6`. Its receiver ACK is explicitly **historical-only**, not a currentness or utility guarantee.
- **What the recovered bar currently says:** `coobserve_r6_state=PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER`, while the distinct `receiver_ack` field for CoTime stays `NOT_ESTABLISHED`.
- **The task is interactive-user scoped.** Recovery when nobody is signed into Windows, process death after an excessively stale checkpoint, cold reboot, user-initiated exit suppression in a real GUI scenario, and off-host failure remain untested.
- **One owner:** the X2 observer saw one `Start-CoDesktopR5_R7.ps1` process under PID 59440, previous PID 60000 absent. Scheduled task exit 0 was *not* used as the sole proof.
- **Privacy:** this path accesses local CoFarm files and Windows task/process state. No chats, provider credentials, private contacts, or external recipients were used in the test.

## Source and durable receipts

The currently elected source is [Invoke-CoBarR7Recovery_R2.ps1](Invoke-CoBarR7Recovery_R2.ps1), triggered via [Invoke-CoGuardianAndR7_R5.ps1](Invoke-CoGuardianAndR7_R5.ps1) and [CoGuardianPlusR7_R5.vbs](CoGuardianPlusR7_R5.vbs). [Test-RecoveryRules_R2.ps1](Test-RecoveryRules_R2.ps1) asserts twelve negative and positive decisions. [VerifyGuardianR7Independent.py](VerifyGuardianR7Independent.py) checks the actual scheduled effect after a forced exit.

[Rebind-GuardianR7_R5.ps1](Rebind-GuardianR7_R5.ps1) is **already-executed task cutover code** and must not be blindly replayed. [CrashCanary-ScheduledR7_R2.ps1](CrashCanary-ScheduledR7_R2.ps1) **forcibly kills a specific historical PID** and must not be re-run; it is retained only to audit the failed attempt and effect scope.

The original task XML files remain **private on X2**, not committed to this draft repository. The public-safe task-envelope comparison is [task_envelope_qa_20261130.json](task_envelope_qa_20261130.json). Exact custody/evidence graph and nonclaims: [CUSTODY_AND_RECOVERY_MANIFEST_R0.json](CUSTODY_AND_RECOVERY_MANIFEST_R0.json).

## Elected next improvement

**Reboot recovery is the next separate gate**, not a retroactive interpretation of process recovery. Qualify a logon-triggered existing wake with current user intent, stop suppression, no duplicate process, source freshness and rollback. Only undertake an actual reboot when the operator's other work is protected and an explicit reboot window is authorized. For X2 process recovery while the user is signed in, the existing Guardian task is now a functioning bounded actuator.

**Boundary:** `LOCAL_IS_NOT_LANDED`; `VALIDATION_IS_NOT_ACCEPTANCE`; `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF`; `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE`; `HASHING_IS_NOT_SEMANTIC_INGESTION`; `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`.
