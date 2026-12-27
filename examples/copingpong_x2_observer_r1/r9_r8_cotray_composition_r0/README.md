# CoBar R9 + R8 exit intent + CoTray | One bounded source composition

**Observed X2:** 2026-11-30, approximately 16:31–16:35 UTC.  
**State:** `PASS_LOCAL_SOURCE_AND_INDEPENDENT_RECEIVER_WITH_CUTOVER_HELD`.  
**Live desktop:** R7 remains elected (PID **59440** at last readback), Guardian R7 recovery unchanged, CoCivium legacy tray processes preserved. This branch is a **draft PR**, not a merged product baseline.

## CoHereNow

The source-composition debt between three separate workstreams has been reduced: the R9 consent-aware native WorkPad, the R8 explicit exit-reason handler, and CoTray's native Tools submenu now coexist in **one versioned non-elected source**.

- [`Start-CoDesktopR5_R9_R8_CoTray_R0.ps1`](Start-CoDesktopR5_R9_R8_CoTray_R0.ps1): source derived by checking the exact SHA-256 of the already-qualified R9+CoTray launcher and the R8 exit-source precursor, then applying **seven exact R8 intent-site patches**.
- [`Resolve-CoR9ComposedPostBootDecision_R0.ps1`](Resolve-CoR9ComposedPostBootDecision_R0.ps1): *pure decision code*, derived from R8 policy with a distinct recognized source origin `NATIVE_R9_COMPOSED_EXIT_HANDLER`. **Not connected to the existing Guardian scheduled task**.
- The upstream CoTray Tools adapter is **byte-identical** to the earlier candidate. The composed candidate has the same inherited R9 WPF consent module and one-owner native mutex. A source-retained consent control does **not** prove human consent or an active receiver.
- The original R9 candidate's release WorkID is still **unspent**, and no external provider requests or Windows task changes occurred.

## Test matrix

| Proof | Result | Limit |
|---|---|---|
| [WPF/source/exit/menu checks](SOURCE_COMPOSITION_QA_20261130T1634293879Z.json) | **23/23 PASS** | Source sites, parser, event availability, exact pins; not a real OS session ending |
| [Postboot typed-exit decisions](R9CompositePolicyQA_20261130T1633198497Z.json) | **32/32 PASS** | Synthetic currentness/exit/owner/ACK negative controls; no Guardian integration |
| [Isolated native menu](MENU_R1_QA_20261130T1633571656Z.json) | **19/19 PASS** | No actual Explorer menu click or resident NotifyIcon |
| Native consent-aware WorkPad | **15/15 PASS** | Non-running `-WorkPadTestOnly`; no human identity consent, no new WorkID spent |
| Native `-ValidateOnly` | **SOURCE_LOAD_OK** | Does not start a bar |
| [Separate-process exact-source readproof](INDEPENDENT_COMPOSITION_READPROOF_20261130T163519244022Z.json) | **PASS**, 89 tests represented | Same X2 failure domain, not off-host ACK |
| [Custody and transition contract](CUSTODY_R9R8_COTRAY_R0.json) | Recorded | Lifecycle evidence and missing joins, not source integration into deployed baseline |

An initial source test held 22/23 because the checker expected an extra `)` in the StopRequest site. The corrected **versioned** test passed 23/23 with the host source unchanged. A separate independent reader originally contained an invalid Python `dict.update` expression; R1 corrected that checker before an independent PASS. Hold/failure versions are preserved locally, not re-labelled as passing.

**Exact X2 source hashes at build/readback:**

- Original R9+CoTray starter: `3860fe7a9798a7b6869b512eb531c8d5054f0a71b6c4f008e0b82617cac0090e`.
- Original R8 source: `ca3d30a28dca14fbc0442d647f6f6e4dd2a6e3065e9ff2a3e8ee2ff97f6d4d3e`.
- Composed R9+R8+CoTray starter: `114104fadbc473ba83e6ff0063319a282e0080b66d071bc0b5eb4ee886ee932f`.
- Composed pure recovery policy: `7fdd11ef4babc56bf12e2f4f510e0323457257759e829fd554bc9d2298e03cc3`.
- Independent local receiver receipt: `6dfa2307083cb50e85190945430813ff4bd48f01d2f9122501a7912f2c21c863`.

These hashes are from the original **X2 bytes**, not a claim that GitHub's text canonicalization has byte-identical line endings. The exact review source must be independently read back before any receiver uses it.

## Recovery bootcard for a disappearing chat

**Machine-owned working copy:** `D:\CoCivium\CoFarm\CoDesktop\CoBarR9_R8_CoTray_20261130_R0`.  
**Latest durable local head:** `D:\CoCivium\CoFarm\CoDesktop\CoSessionContinuity_20261130_R0\HEAD.json`; read and verify its current file hash, do not reuse a frozen browser view.  
**Existing review branch:** [draft PR #509](https://github.com/CoCivium/CoCivium/pull/509).

A new authorized session/runner should:

1. Recover `CoSessionContinuity` HEAD, check its exact pinned local checkpoint and *freshly* re-evaluate R7/Guardian process and task state.
2. Recheck current repo head, composed source, independent source readproof, and typed custody's missing joins. Do not treat `PASS` as live host acceptance.
3. Determine Guardian's **R9 successor version lease**, exact retained R7 rollback transaction, and dual-sample user-idle status before any effect. The previously observed R9 final-moment fence was `HOLD 8/12`, including these missing gates and explicit interruption authority.
4. Only with a separately authorized interruption window, elect a single native host, confirm real `last_exit.json` reason/pid/event provenance, and prove same-host and later cold-boot recovery. **Never auto-reboot X2 or spawn a competing bar to test a design.**

## What cannot be inferred

- **Not deployed:** no `Start-CoDesktopR5_R9_R8_CoTray_R0.ps1` resident process was started. Existing task names/owners and the old CoBar R7 remain authoritative.
- **Not a Guardian successor:** Guardian is still bound to a versioned R7 recovery source. No R9 lease or change to its triggers/action has occurred in this wave.
- **Not cold-reboot recovery:** source has a WPF session-ending event handler, but no actual Windows session event, user stop, reboot or power-loss trial was made.
- **Not user acceptance:** synthetic UI tests and source-load tests cannot prove that the actual desktop experience is acceptable or that a real user consented to send work.
- **Not multi-vendor autonomy:** a same-host Python verifier reading local files is not an independent-host/cloud receiver or an automatically relaunched ChatGPT session.
- **Not complete machine custody:** selected source/test files and historical R9 release fence were examined; the complete CoFarm/CoStead history was not re-ingested.

**One next elected deed:** qualification of a **no-effect, source-pinned Guardian R9 lease and transactional R7 rollback preflight**, still preserving the explicit release HOLD.

`LOCAL_IS_NOT_LANDED` · `VALIDATION_IS_NOT_ACCEPTANCE` · `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF` · `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE` · `HASHING_IS_NOT_SEMANTIC_INGESTION` · `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`.
