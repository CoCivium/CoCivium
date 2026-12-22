# CoBar R5 receives historical CoObserve R6 on X2 | 2026-11-30

**State:** `PICKED_UP_BY_LIVE_R5_WORKPAD_WITH_EXACT_RECEIVER_READPROOF` in one bounded, local native R5 work interaction.

**Not demonstrated:** provider-to-provider autonomous session exchange, human acceptance, off-host restore, robust unattended restart, CoEx/canon, or ongoing autonomous self-evolution.

## What changed

A versioned, isolated CoBar R5 successor was installed on X2 after checking the current elected owner, exact sources and the existing single-owner mutex and rollback path. The pre-existing live native R5 WorkPad R2 host (PID `54336`) stopped cleanly. A new live native R5 host (PID `54816`) started using [`Start-CoDesktopR5_R6.ps1`](Start-CoDesktopR5_R6.ps1) and [`CoBarWorkPadR6.ps1`](CoBarWorkPadR6.ps1) in an independent candidate directory.

The user-facing WorkPad retains `status`, `work`, `proof`, `help` and `Stop this input`. It adds `observe`, a **read-only historical source request** that checks four independently pinned R6 evidence files. On the actual native R5 process, the WorkPad created the scoped [R5 receiver ACK](r5_r6_receiver_ack_54816.json), binding the exact R6 source, WorkID, current process identity and historical-only status. A second OS process verified this receipt and the live UIA result.

This is a meaningful transition from an **isolated source qualification** to **live R5 native source pickup**. It does not change `renderer_status.json.receiver_ack`, which remains `NOT_ESTABLISHED` for the legacy CoTime/currentness receiver relation. Those are different objects and different ACKs.

## Observed evidence

| Proof | Result |
|---|---|
| Preflight of 7 exact source pins and elected incumbent | PASS, no effect |
| R5 old owner PID `54336` | STOPPED, local exit receipt |
| New native R5 owner PID `54816` | LIVE at post-cutover independent readback |
| Native R5 UI Automation | **13/13 checks passed**, including WorkPad `observe` click |
| R5-authored scoped R6 receiver receipt | **PASS exact WorkID + SHA-256 + PID** |
| Independent post-cutover process | `PASS_INDEPENDENT_LIVE_R5_SOURCE_READPROOF` |
| Rollback | NOT_NEEDED |
| Source or CoTime override | NONE |
| New schedulers / external sends / autostart change | 0 / 0 / false |

Execution receipt: [`cutover_receipt_20261130T133101862Z.json`](cutover_receipt_20261130T133101862Z.json). Independent X2 readback: [`PostCutoverIndependent_20261130T133137740482Z.json`](PostCutoverIndependent_20261130T133137740482Z.json), SHA-256 on X2 `9c3bfd4043e73e1f551691d55d1ab14eb8fe76c3a3c0055059015f295b953c17`. Live UI: [`live_r5_r6_uia_receipt_r1.json`](live_r5_r6_uia_receipt_r1.json). Receiver ACK: [`r5_r6_receiver_ack_54816.json`](r5_r6_receiver_ack_54816.json).

The prior R5 WorkPad R2 and stop/start scripts were **not overwritten**. All X2 candidate source files and diagnostics are retained at `D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_ObserveR6_R4`. Public GitHub contents are source custody, not evidence of installation on other machines.

## Fail-closed issues caught before cutover

- The original R5→R6 shadow adapter displayed a Toronto-offset timestamp under an `_utc` property. R1 corrected it.
- A staged PowerShell WorkPad `observe` branch initially had a parser error. The later, isolated R4 module corrected it; live R6 successor sources were separately tested.
- A new receiver-origin ACK module initially hit the same PowerShell line-continuation parsing issue. Source was revised and synthetic WorkPad tests passed **15/15**.
- The first cutover dry run failed on a **manually copied 59-character hash pin**, not changed incumbent bytes. A dedicated seven-source pin audit proved the mismatch and generated a corrected successor.
- The corrected cutover preflight then passed before the first stop/start effect. None of the above failures mutated the running R5 instance.

Fail-close tests and failed predecessors are retained on X2; do not erase them to manufacture a smooth history.

## One elected owner and recovery

The current host retains the existing named mutex `Local\CoCivium.CoDesktop.R5.OneProjectionHost`. Its bar, orb, CoTime observation and PowerToys integration remain in the same native R5 program. The successor has a standalone renderer status and dedicated exit/ACK receipts.

[`Cutover-R5R6-R1.ps1`](Cutover-R5R6-R1.ps1) is **for this exact already-completed one-owner cutover**; its source pins and incumbent expectations are now historical. Do **not** re-run it blindly. It requires review and an updated preflight for any future elected effect.

The owner-bound [`Stop-CoDesktopR5_R6.ps1`](Stop-CoDesktopR5_R6.ps1) checks the exact R6 process identity. To return to earlier R2, a qualified operator/worker must first recheck the active R6 PID, source hashes, known Start/Stop scripts and user-facing impact; stop only that elected instance; independently verify its exit and released appbar space; launch the preserved R2 owner; then verify exact native PID/UI behavior and the restored work area. No unattended rollback or reboot recovery is claimed.

The receiver receipt is produced by the live WPF WorkPad process during an actual UI Automation `observe` action. The **WorkPad is not a persistent agent bus** and does not send to hosted AI vendors.

## Future CoEvoAll loop

[EVOLUTION_CONTRACT_R0.json](EVOLUTION_CONTRACT_R0.json) records the **candidate** generative feedback loop for CoObjects, relations, tests, context, source provenance, adapters and UX projections. Every revision should preserve predecessors, evaluate alternatives and negative controls, use bounded parallel proposals, elect one writer, preflight a reversible effect, verify receiver-authored readproof, learn from error and stop/hibernate when no marginal value remains.

The contract does not install a scheduler or grant automatic publication, privacy, financial, credential or governance authority. Its next eligible experiment is to qualify an *existing* approved X2 machine wake for read-only receipt currentness and recovery without starting a competing CoBar host.

## Verification/evidence boundaries

- This is one completed local test on one X2 machine.
- UIA `13/13` is a machine accessibility-control test, **not user comprehension or satisfaction proof**.
- R6 is a **historical** receipt. A correct receiver ACK does not imply the old source is now fresh.
- It is now appropriate to say `PICKED_UP_BY_LIVE_R5_NATIVE_WORKPAD` for the exact R6 object. It is **not** appropriate to infer full cross-vendor integration or a working independent CoCivium ecosystem.

`LOCAL_IS_NOT_LANDED` · `VALIDATION_IS_NOT_ACCEPTANCE` · `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF` · `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE` · `HASHING_IS_NOT_SEMANTIC_INGESTION` · `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`.
