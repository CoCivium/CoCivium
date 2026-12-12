# X2 CoBar R7: existing Guardian task with Owner logon trigger

**Observed:** 2026-11-30, approximately 14:47–14:53 UTC.  
**State:** `REGISTERED_OWNER_LOGON_TRIGGER + RECURRENT_GUARDIAN_R7_NOOP_VERIFIED`.  
**Not tested:** an actual Windows logon event, orderly shutdown followed by boot, power-loss recovery, off-host failover, cross-vendor hosted session exchange, human UX acceptance, CoEx/canon, or public product release.

## Current working system

X2 already had one interactive-user scheduled task named `CoGuardianTrayWatchdogR0`. The 2026-11-30 14:29 UTC bounded crash canary had **already proven that this one-minute task could restart a forcibly terminated CoBar R7 process** after a failed first helper and a corrected R2 helper. See the [earlier actual crash recovery proof](../README.md). The replacement native CoBar remained PID **59440** at the last observation.

That recovery rule intentionally treated a missing owner whose last receipt was more than 600 seconds old as unsafe. An old status after a Windows reboot cannot be treated like an ordinary recent crash. R3 adds a **distinct post-boot classification** instead of lifting the crash-safety rule.

### Boot-aware R3: bounded identity and intent

[`Invoke-CoBarR7Recovery_R3.ps1`](Invoke-CoBarR7Recovery_R3.ps1) is a new source-pinned successor to R2, not an overwritten file. Its post-boot classification is eligible only when all of these conditions are true:

- No CoBar R5/R7 native owner is running; competing or duplicate owners still HOLD.
- The previous, exact, schema-qualified native R7 status originated **before** the OS's own last boot timestamp.
- Both timestamps lie within bounded windows, and the OS boot time is not from the future.
- The prior local native bar/orb and historical R6 source pickup were explicitly qualified.
- The previous PID-bound R5/R6 receiver ACK exists, exactly matches the status's SHA-256 and upstream WorkID/source proof, and has not been altered.
- **A matching clean/intentional prior exit is absent.** A matching `last_exit.json` stays a HOLD, even after reboot; Windows shutdown and deliberate user stop are not yet distinguishable from that source alone.
- The exact pinned R7 source is available, and an interactive `explorer.exe` session belongs to the elected host identity at the moment of execution.

If these checks pass, the *same existing* R7 start and native receiver readproof path is used. It does not bypass the one-owner mutex or send to external providers.

[`Test-PostBootR3Rules_R0.ps1`](Test-PostBootR3Rules_R0.ps1) executed **19/19 synthetic tests** on X2, including duplicate owner, clean exit, missing or mismatched ACK, schema/time anomalies, ancient/future timestamps, and qualified prior-boot candidate. The exact [shadow QA result](postboot_shadow_qa_20261130T145025539Z.json) explicitly records that neither Windows logon nor reboot occurred.

## One existing scheduled task, two triggers

The action of **existing** `CoGuardianTrayWatchdogR0` was changed to the versioned [`CoGuardianPlusR7_R6.vbs`](CoGuardianPlusR7_R6.vbs), which calls [`Invoke-CoGuardianAndR7_R6.ps1`](Invoke-CoGuardianAndR7_R6.ps1). It first checks the original, unchanged Guardian VBS hash and runs it, then checks and invokes the new R3 recovery policy.

The existing **time trigger** (start boundary `2026-11-14T17:09:00`, interval `PT1M`) remains. One additional **Owner logon trigger** for `X2\Owner` was registered. The task remains `Principal Owner / Interactive / Limited / MultipleInstances IgnoreNew`. No new scheduled task or separately competing watchdog was installed.

[`Bind-GuardianLogonR0.ps1`](Bind-GuardianLogonR0.ps1) performed one source-pinned, preflighted, versioned task-action-and-trigger mutation, with an exact original task XML snapshot saved *privately on X2* before the change.

A fresh scheduled execution after binding passed with status `PASS_COMBINED_EXISTING_GUARDIAN_AND_R7`; the running native R7 remained PID **59440** with exact historical R6 source ACK and a distinct `receiver_ack=NOT_ESTABLISHED` for the old CoTime scope.

The separate [`Verify-GuardianLogonBindingIndependent_R0.ps1`](Verify-GuardianLogonBindingIndependent_R0.ps1) passed **17/17 readbacks**: exact source pins, task/trigger count, original time-trigger XML, unchanged task Principals/Settings XML, current task result, live one-native-owner, and receiver ACK boundary. [Independent result](IndependentLogonBinding_20261130T145324094Z.json), original X2 SHA-256 `0136d2a490a9ce41ca179fd5b076412b2396ff564441b0922d7a981e8cb6cf2e`.

The candidate [`Restore-GuardianLogonBinding_R1.ps1`](Restore-GuardianLogonBinding_R1.ps1) passed its **no-effect** rollback preflight against the exact new task and the private original XML snapshot. R0 of that helper had referred to the nonexistent `Get-ScheduledTaskTrigger` cmdlet and failed before any effect. R1 fixes the helper; the rollback itself has **not** been executed.

## What remains explicitly unknown

- **Real logon trigger:** registration is verified, but no actual Owner sign-out/sign-in was run.
- **Cold reboot:** not performed. The current boot epoch observed was `2026-11-20T20:43:59.5000000Z`. Task Scheduler's restored trigger does not itself prove successful post-reboot UI projection or exact receiver uptake.
- **Intent:** an orderly shutdown may cause the native bar to emit a clean exit. The current protection would HOLD rather than silently reinterpret that receipt as a reboot-eligible restart. A separate, authorized user-stop intent record or equally strong shutdown-vs-stop classifier is required.
- **Battery and session:** the existing scheduled task's `DisallowStartIfOnBatteries` was observed as true; interactive user session is still required. Power-state/startup timing is untested.
- **Other startup contenders:** there is a separately enabled product-shell startup helper, and an older CoBar-related user startup shortcut whose target was not resolved by the first shortcut inspection. Do not infer complete boot collision coverage from the single-owner check during normal runtime.
- **CoTime and provider boundaries:** the current native R7 `coobserve_r6_state` proves uptake only of a historical pinned local R6 object. It does not establish an independent CoTime ACK or hosted-vendor automatic session transport.

## Custody and future evolution

Use [LOGON_RECOVERY_MANIFEST_R0.json](LOGON_RECOVERY_MANIFEST_R0.json) for typed evidence, hashes, lifecycle states, missing relations, effect boundaries, and next proof gates.

This branch contains review source and source-qualified test receipts. The task XML is deliberately **not** copied to GitHub; its original SHA-256 is recorded. Source publication in a draft PR is not installation on another machine, CoEx, runtime federation or canon.

**Next safe evolution deed:** resolve deliberate user stop versus Windows shutdown with an explicit proof-bearing intent marker, then qualify the Owner logon path under an interruption-safe authorized trial. Do not automatically reboot the user's active workstation or assert cross-device recovery.

`LOCAL_IS_NOT_LANDED` · `VALIDATION_IS_NOT_ACCEPTANCE` · `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF` · `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE` · `HASHING_IS_NOT_SEMANTIC_INGESTION` · `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`.
