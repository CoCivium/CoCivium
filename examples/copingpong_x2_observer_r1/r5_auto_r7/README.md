# CoBar R7 | Existing native timer → automatic historical CoObserve pickup

**Observed:** X2, 30 November 2026, 13:38–13:44 UTC.  
**Highest proven state:** `PICKED_UP_BY_LIVE_NATIVE_R7_PROCESS` for a **pinned historical R6 work object**, with subsequent 15-second timer readbacks and one controlled clean restart.  
**Not proven:** autonomous hosted-vendor sessions, background recovery when the R7 process is gone, Windows reboot recovery, independent failure domain, human acceptance, CoEx/canon, or public product release.

## The effect, rather than the aspiration

The preceding [R5→R6 native uptake](../r5_r6_live/README.md) needed an external UI Automation click on `observe` before it could generate an R5-authored receiver ACK.

R7 changes that dependency:

1. A newly elected native CoBar owner loads the existing qualified WorkPad and an additive [CoAutoObserveR7.ps1](CoAutoObserveR7.ps1).
2. **Its pre-existing 15-second WPF DispatcherTimer** invokes the exact R6 source adapter during the ordinary `Update-View` refresh. On first startup the immediate `Update-View` also qualifies the source.
3. The native R7 process autonomously checks the four pinned R6 evidence objects, calls the previously source-bound `Write-CoR6NativeReadproof` function, and writes **one** no-clobber ACK named for its own PID. Subsequent timer ticks validate and reuse that exact ACK without creating a new one.
4. The running `renderer_status.json` now shows separate fields for `coobserve_r6_state`, `coobserve_r6_check_utc`, `coobserve_r6_ack_sha256`, and source age. It **does not** promote the separate `receiver_ack` field for CoTime; that remains `NOT_ESTABLISHED`.
5. The existing bar presents a concise historical-R6 pickup note while keeping the current CoTime measurements and their independent freshness calculation.

**This is a non-human-triggered local event-to-receiver proof while the native host is running.** It is not a new general-purpose inbox, queue, hosted model relay, self-healing daemon, or browser automation system.

## Measured X2 proof

| Check | Observed result |
|---|---|
| Isolated synthetic/negative R7 checks | **10/10 PASS**, including missing/tampered source rejection |
| Native WorkPad synthetic tests | **15/15 PASS**, no R7 ACK emitted during tests |
| Exact source pins, elected predecessor and dry-run | PASS before any live action |
| One-owner native cutover | Previous PID **54816** stopped cleanly; new PID **19004** elected |
| Native UI Automation after automatic pickup | **13/13 PASS** |
| First receiver ACK | Exact work ID and upstream R6 SHA; created by PID 19004 **before UIA clicked** |
| First post-cutover independent X2 observation | 14.99-second refresh, unchanged ACK |
| Bounded clean stop/restart | PID **19004 → 60000**, previous owner exit verified |
| Automatic pickup in replacement PID | New exact receiver ACK generated without UI click or user relay |
| Independent post-restart X2 observation | 15.03-second refresh, unchanged new ACK |
| New scheduled tasks or external sends | **0** |

Source: [Start-CoDesktopR5_R7.ps1](Start-CoDesktopR5_R7.ps1), [CoAutoObserveR7.ps1](CoAutoObserveR7.ps1). The WorkPad R7 module is **byte-identical** to the previously committed [CoBarWorkPadR6.ps1](../r5_r6_live/CoBarWorkPadR6.ps1), SHA-256 `4ce25aa75c9a34fe4c209625d7504e329f809bc23c1b04c0d1345b9d36a16bf5`. `CoBarStatusModel.ps1` and `CoDockNative.cs` were also hash-pinned from that same predecessor directory, not independently reimplemented.

Readback:
- [Original bounded cutover](r7_cutover_receipt_20261130T134045897Z.json)
- [Native UI Automation](live_r5_r7_uia_receipt_r1.json)
- [Original live R7 receiver ACK](r5_r6_receiver_ack_19004.json)
- [Independent post-cutover readback](IndependentR7_20261130T134128093890Z.json), original local SHA-256 `06f82e7f963d49763f5ca112fa130398aa37f932d270275e6e8e1a8af135cdde`
- [Clean restart receipt](r7_clean_restart_20261130T134339559Z.json)
- [New live R7 receiver ACK](r5_r6_receiver_ack_60000.json)
- [Independent post-restart readback](IndependentRestartQA_20261130T134409516147Z.json), original local SHA-256 `4e863d8c956a503603d18ae8b22e2ce26b028acc51970cb00547d36700f48d32`.

The independent QA processes were **separate Python processes on the same X2 host**, not remote custodians. Source hashes prove byte integrity of the observed local files, not truth, usefulness, independent failure tolerance, or all of CoFarm's history.

### One known defect, not silently amended

The executed `r7_cutover_receipt_20261130T134045897Z.json` labels two clock fields `first_auto_check_utc` and `second_auto_check_utc` although PowerShell serialized them as Toronto-locale strings without offsets. They therefore **must not be parsed as UTC literals**. The independent follow-up readback properly normalizes actual source timestamps to ISO UTC. The executed R0 receipt is retained unmodified for forensic continuity. The clean-restart receipt used normalized ISO strings correctly.

## Wake election: why this receiver?

See [WAKE_SELECTION_R0.json](WAKE_SELECTION_R0.json).

- **Elected:** existing CoBar native 15-second refresh. It already owns the UI; the R6 source check is narrow, recoverable, no added scheduler and only historical evidence.
- **Not elected:** CoTidal's ten-minute scheduled task. Its current action launches **v0.5**, while the v0.5 semantic-drain state still reports a September 15 run and the nested v0.4 collection reports a November 30 run. Task exit 0 cannot certify every v0.5 lane's progress. Do not overwrite an active collector to attach unrelated work.
- **Not elected:** the one-minute CoPing CopyBlock inbox processor. Its source is a file-fetch/staging bridge with packet-specified fetch and target behavior, not an authority-bounded general WorkID inbox. Do not submit new WorkIDs to it without separate validation, containment and effect scoping.

## Reproducibility and recovery

This R7 source is specific to X2's current paths, source pins and Windows desktop. It does not independently install on other hosts. Preserve exact predecessors and source hashes, including the [prior R5→R6 version](../r5_r6_live/README.md).

[Cutover-R5AutoR7_R0.ps1](Cutover-R5AutoR7_R0.ps1) is the **already-executed version-pinned cutover**, not a reusable deployment command. Its source-PID assumptions no longer match the live process and should fail closed. Do not re-run it.

[Restart-R7-Canary-R0.ps1](Restart-R7-Canary-R0.ps1) similarly targets PID 19004, now retired, and must not be re-run without a separately inspected, generated successor.

The *tested* bounded restart shows that after a controlled stop and new election the new R7 process autonomously re-reads the same R6 work identity and emits a new PID-scoped receipt, while preserving the old receipt. There is no demonstrated OS startup task, watchdog restart after unexpected termination, independent backup or cold restore. Those are future gates, not features to infer from success here.

## Forward evolution

Retain a typed WorkID/evidence graph, including source, receiver, timestamp, age, scope, content quality, collision domain, authorization, predecessor and rollback. Trigger new proposals only on meaningful source deltas. Cheap source checks can use the native refresh loop, whereas expensive, independent discovery can fan out to bounded workers. One elected writer per shared effect.

The next high-value experiment is **unattended recovery of the elected CoBar after an unexpected process stop or reboot**, using an existing authorized system wake, plus explicit no-duplicate-owner proof, human-visible recovery and off-host source restoration. None was switched on in this wave.

**UX:** machine UIA passed, but genuine human comprehension/acceptance remains `UX_ACCEPTANCE_UNPROVEN`.  
**Nonclaims:** `LOCAL_IS_NOT_LANDED`, `VALIDATION_IS_NOT_ACCEPTANCE`, `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF`, `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE`, `HASHING_IS_NOT_SEMANTIC_INGESTION`, `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`.
