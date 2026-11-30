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

## Why R9 lease is still HOLD

All five live transition conditions remain unproven or unsatisfied:

1. A **Guardian R9 version lease issued and received** under the same elected task/owner authority, with no parallel watchdog.
2. **Transactional rollback actually rehearsed** against an authorized disposable task, not merely an XML parse.
3. Two source-bound **desktop-idle/closed Morning Brief checks**, sampled at the true effect time.
4. **Explicit authorization for an interruption of the user's actual desktop**, separate from standing support for source work.
5. A real, typed **Windows session-ending** event and receiver readproof if claiming post-boot recovery.

The existing task's time/logon triggers and current R7 action remain intact. A no-effect preflight cannot quietly substitute for a versioned Guardian R9 wrapper that knows how to elect exactly one native host and avoid restoring R7 over an active R9 election.

## Next safe effect boundary

**NextSafeAction:** qualify a **disposable Task Scheduler rollback rehearsal**, isolated from the live Guardian name, action, triggers and process. Only if that is independently proven should an elected versioned Guardian R9 lease be considered under a real interrupted-desktop authorization.

The new chat/session recovery rail is the existing [CoSessionContinuity bootcard](../session_continuity_r0/README.md), which requires fresh `HEAD.json` and owner readback. A frozen chat UI or stale historical head must not be used as actual task currentness.

**Evidence status:** `VERIFIED_LOCAL` for selected hashes and source, `PICKED_UP_SAME_X2_READER` for exact local verification, `DRAFT_REVIEW_SOURCE` for this PR. **Not:** R9 live, Guardian redirected, rollback executed, real reboot proven, CoTime ACK, CoEx, canon, off-host failover or public release.

`LOCAL_IS_NOT_LANDED` · `VALIDATION_IS_NOT_ACCEPTANCE` · `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF` · `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE` · `HASHING_IS_NOT_SEMANTIC_INGESTION` · `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`.
