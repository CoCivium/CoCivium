# Guardian R9 lease + rollback qualification | no live cutover

**CoHereNow, 2026-11-30 16:44 UTC:** X2 retains exactly the incumbent **CoBar R7 PID 59440** in its observed native host. Existing **`CoGuardianTrayWatchdogR0`** continues to execute the pinned R7 wrapper successfully. The task still has its original one-minute trigger and the previously added `X2\Owner` logon trigger. **Nothing in this work installed or elected R9.**

This package prepares a much-needed source- and authority-bound path from R7 to the existing [composed R9 + R8 exit intent + CoTray source](../r9_r8_cotray_composition_r0/README.md) while retaining the R7 recovery task. The prior [R9 release fence](../r9_r8_cotray_composition_r0/README.md) was **HOLD 8/12**. This wave does not change the fence's authority or turn user assent into a live desktop interruption.

## Exact observed facts

| Proof | Outcome | Effect boundary |
|---|---|---|
| [`Invoke-GuardianR9LeasePreflight_R0.ps1`](Invoke-GuardianR9LeasePreflight_R0.ps1) | **23/23 PASS** | Task principal/settings, original time trigger, logon trigger, one pinned R7 action, healthy R7 owner, exact R9 source and fresh Guardian status. Writes only private snapshot and receipt. |
| [`CoGuardianR9LeasePolicy_R0.py`](CoGuardianR9LeasePolicy_R0.py) with [synthetic tests](Test-CoGuardianR9LeasePolicy_R0.py) | **38/38 PASS** | Fail-closed lease and rollback rules. Even the fully-qualified counterfactual returns *eligible for a separately authorized actuator only*. |
| Initial private task XML snapshot | **HOLD for raw restore** | Its XML prolog declared UTF-16 although bytes were written UTF-8. Original hash preserved; a strict parser correctly rejected the bytes. |
| [`Normalize-GuardianSnapshotXML_R0.py`](Normalize-GuardianSnapshotXML_R0.py) | **PASS parseability** | Created a separate private UTF-8-declared XML with the same task body. Original snapshot was not overwritten. |
| [`Test-GuardianTaskNativeInMemoryXML_R2.ps1`](Test-GuardianTaskNativeInMemoryXML_R2.ps1) | **13/13 PASS** | Windows Task Scheduler COM `Schedule.Service.NewTask(0)` accepted the XML body *in memory* with exact action, triggers, principal and round-trip sections. **No RegisterTask API was invoked.** |
| [Independent same-X2 readproof](GUARDIAN_R9_INDEPENDENT_R3_20261130T164157645526Z.json) | **PASS** | Separate process checked original and normalized private XML hashes, exact candidate source pins and live R7/Guardian task identity. Not a separate-host receiver. |

The first in-memory COM attempt also revealed a format distinction: `TaskDefinition.XmlText` accepts a Unicode string and rejected a byte-encoding declaration. R2 passes the XML body **without its declaration in memory**, while retaining the corrected UTF-8-declared file on disk. This is not Task Scheduler registration or an executed restore.

## Snapshot custody

**Private X2 custody root:** `D:\CoCivium\CoFarm\CoDesktop\CoGuardianR9LeaseRollback_20261130_R0`.

- Original frozen task XML: `GuardianTaskSnapshot_20261130T1639167633393Z.xml`; SHA-256 `86a20f809b1f3b3f1638283bdf7e2790f19de003b2811fa1f60b113573981a5e`; strict raw parse **HOLD**, preserved unchanged.
- Normalized restore candidate: `GuardianTaskRestoreUtf8_20261130T164102575206Z.xml`; SHA-256 `06cad508f350eb3fba3659d5faecaaf5d7c4e709ab25c38d5a6a7aed3c0d954b`; strict XML **PASS**, native *in-memory* task definition **PASS**, actual task restore **NOT_EXECUTED**.
- [Source task preflight receipt](GUARDIAN_R9_PREFLIGHT_20261130T1639168301074Z.json) and [38-case negative controls](LEASE_ROLLBACK_POLICY_QA_20261130T164003934006Z.json).
- [Encoding correction receipt](NORMALIZED_XML_RECEIPT_20261130T164102575206Z.json) and [native memory-only proof](NATIVE_INMEM_XML_QA_R2_20261130T1644226822845Z.json).
- Current composite R9 source SHA-256 at qualification: `114104fadbc473ba83e6ff0063319a282e0080b66d071bc0b5eb4ee886ee932f`. R9 typed-exit policy SHA-256: `7fdd11ef4babc56bf12e2f4f510e0323457257759e829fd554bc9d2298e03cc3`.

**The private XML files are deliberately not committed to GitHub.** This review branch holds code and source-qualified receipts; it is not an independent CoStead server copy or a deployed baseline. Task XML is recoverable on X2 only while the original path remains accessible.

## Actual isolated Task Scheduler rollback rehearsal | 16:49–16:50 UTC

The next test has now been **executed on X2** using a unique `CoCiviumRollbackSandbox_<uuid>` task, **not** the live Guardian task:

1. [Preflight](disposable_rehearsal_r0/DISPOSABLE_REHEARSAL_20261130T1649524934853Z.json) source-checks the incumbent.
2. [Rehearsal source](disposable_rehearsal_r0/Test-GuardianDisposableRollback_R0.ps1) registers a **disabled task with no triggers** and a harmless `cmd.exe /c exit 0` action. The sandbox was updated from the normalized Guardian XML with `Enabled=false` and a no-op action, then restored to its initial disabled baseline and **deleted**.
3. The [writer receipt](disposable_rehearsal_r0/DISPOSABLE_REHEARSAL_20261130T1649524934853Z.json) reports `PASS_ISOLATED_DISABLED_TASK_UPDATE_ROLLBACK_AND_CLEANUP`; before and after live Guardian exported Task Scheduler XML are byte-identical after UTF-8 encoding, SHA-256 `078e1f29cc950cdc146203b77815071515e846e956f967c09c0f44d8659dff94`.
4. A [separate X2 process](disposable_rehearsal_r0/Verify-GuardianDisposableIndependent_R0.py) verified the exact writer receipt/source, current Task Scheduler task names, no sandbox residue, pinned R7 Guardian action and triggers, Task Scheduler result 0, and R7 native PID 59440. Its [receiver receipt](disposable_rehearsal_r0/DISPOSABLE_INDEPENDENT_20261130T165043738744Z.json) is **`PASS_INDEPENDENT_DISPOSABLE_TASK_TRANSACTION_AND_CLEANUP`**, SHA-256 `d3b2db9ccd56feef72eac57796283ee39632acfaf45d57b3489fcc6eb209f737`.

**Exact qualification:** This establishes one isolated Task Scheduler **create → update → restore → delete** transaction. It does **not** prove that the real R7 Guardian task can be cut over to R9, that an R9 appbar starts and becomes healthy, or that a real power failure can be recovered from. The sandbox action never invoked Guardian or R7; no new scheduler/task was left registered.

The user's **16:46–16:47 UTC screenshots** still show the legacy R7 menu, the ambiguous CoGuardian `TASK_WARNING`, and CoCrystalMorph placeholder items. Those are accurate evidence of the **live** UI remaining unmodified despite source qualification. The R9+CoTray code cannot be treated as visibly deployed.

## No-effect R9 shadow lease and source-age readback | 16:52 UTC

[`Observe-GuardianR9ShadowLease_R0.py`](disposable_rehearsal_r0/Observe-GuardianR9ShadowLease_R0.py) is a **one-shot, read-only** adapter of the pure lease policy to live X2 Task Scheduler/CoBar/Guardian evidence. It is **not scheduled** and has no effectful branch.

The [observed receipt](disposable_rehearsal_r0/SHADOW_R9_LEASE_STATUS_20261130T165240118765Z.json) returned `PASS_SHADOW_STATUS_WITH_R9_RELEASE_HELD` with exact local SHA-256 `832e0771e97147a81aef2a7e0552a71f06ac0acd1b72428bbdfb4a142b4a8efd`. It independently classified the candidate's native release as `HOLD_NO_R9_INTEGRATED_RECEIVER_OR_LIVE_ROLLBACK`.

The incumbent CoBar UI heartbeat was current but its underlying CoTime **sample age was 515 seconds** at the readback. A current UI tick is not proof of a fresh CoTime source or receiver acknowledgment. The old CoGuardian `TASK_WARNING` and CoCrystalMorph placeholder entries remain visible in the user's 16:46–16:47 UTC screenshots. This work does not claim they were replaced or that any CoTray R9 menu was deployed.

**No new scheduler, task, tray icon, or native owner was created by the shadow status.** Its source should be reconciled into the one elected future CoBar/Guardian status surface, not promoted as another separate resident icon.

## R9-aware single-owner successor | source-only, 16:57 UTC

The [versioned one-owner shadow and independent receiver bootcard](versioned_oneowner_shadow_r0/README.md) now provides **54/54 deterministic owner/exit HOLD checks**, **8/8 launcher-census regression checks**, an actual X2 source-pinned R7/Guardian Task Scheduler readback, and a separate same-X2 exact-object receiver receipt. The live result remains `HEALTHY_R7_NOOP_R9_RELEASE_HELD`.

**New live-cutover blocker:** incumbent R7 Guardian's `Get-BarProcesses` regex can miss the composed R9 launcher suffix and miscount observer-command text. Its exact existing source must not be reused as an R9-aware process election without a new `-File` path/owner classifier. This source-only candidate does not run on a schedule or alter an owner, task or icon.

## Native Guardian R9 candidate | 17:20 UTC

The [native PowerShell successor and independent X2 readproof](native_powershell_shadow_r0/README.md) now qualify **25/25** source/one-owner negative controls and a successful live `Inspect` readback. It uses typed R7/R9 launcher classification and treats unknown, multiple, or absent native owners as HOLD. A separate X2 Python process rechecked exact local source, current Task Scheduler action and R7 PID. **No live Guardian lease, scheduled-task replacement, second native bar, stop or start occurred.**

The old Guardian launcher-census defect remains a **live cutover blocker** until the versioned replacement is actually elected and accepted. Keep the source-only candidate separate from runtime.

## Why R9 lease is still HOLD

All five live transition conditions remain unproven or unsatisfied:

1. A **Guardian R9 version lease issued and received** under the same elected task/owner authority, with no parallel watchdog.
2. **Live R7↔R9 transactional rollback remains unproven.** A disabled, isolated Task Scheduler sandbox create/update/restore/delete transaction now passes; this does not establish a real one-owner native handoff.
3. Two source-bound **desktop-idle/closed Morning Brief checks**, sampled at the true effect time.
4. **Explicit authorization for an interruption of the user's actual desktop**, separate from standing support for source work.
5. A real, typed **Windows session-ending** event and receiver readproof if claiming post-boot recovery.

The existing task's time/logon triggers and current R7 action remain intact. A no-effect preflight cannot quietly substitute for a versioned Guardian R9 wrapper that knows how to elect exactly one native host and avoid restoring R7 over an active R9 election.

## Next safe effect boundary

**NextSafeAction:** source-pin a **non-actuating Guardian R9 lease wrapper** against the existing one-minute task and the composed R9 host, with exact rollback pins and explicit one-owner/currentness checks. Keep the live task on R7 until fresh release authority and a real interrupt/rollback window are separately proven.

The new chat/session recovery rail is the existing [CoSessionContinuity bootcard](../session_continuity_r0/README.md), which requires fresh `HEAD.json` and owner readback. A frozen chat UI or stale historical head must not be used as actual task currentness.

**Evidence status:** `VERIFIED_LOCAL` for selected hashes and source, `PICKED_UP_SAME_X2_READER` for exact local verification, `DRAFT_REVIEW_SOURCE` for this PR. **Not:** R9 live, Guardian redirected, rollback executed, real reboot proven, CoTime ACK, CoEx, canon, off-host failover or public release.

`LOCAL_IS_NOT_LANDED` · `VALIDATION_IS_NOT_ACCEPTANCE` · `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF` · `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE` · `HASHING_IS_NOT_SEMANTIC_INGESTION` · `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`.
