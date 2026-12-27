# CoBar R5 → CoObserve R6: bounded shadow source admission

**Observed on X2:** 2026-11-30 13:10-13:14 UTC.  
**Status:** `STAGED_NATIVE_SOURCE_READER_PASS__LIVE_R5_RECEIVER_ACK_HELD`.  
**Do not interpret this public GitHub source as deployed code, live R5 uptake, CoEx/canon, third-party UX acceptance, or continuous runtime.**

## Already-existing holders

- **Live user front:** native CoBar R5 WorkPad R2 in X2 process **PID 54336**, invoked through `Start-CoDesktopR5_R2.ps1`. At independent staged readback, the process identity, exact incumbent module/start-script SHA-256 and `renderer_status.json` matched. Live receiver acknowledgment remained `NOT_ESTABLISHED`.
- **Source to recover:** `CoObserve.IsolatedReceiver.20261130.R6`, whose isolated R6 adapter already exact-read the CoObserve R4 WorkID and generated its own ACK/projection. It did **not** deliver an ACK into native R5.
- **Previous live R5 source:** CoTime local producer, preserved with its original renderer, native host and rollback path. The one-owner named mutex remains in force.
- **Other fronts:** RickBar R1/R2 and provider chats are separate; no session transport, chat capture or API capability inferred.

## Evidence-qualified R5 source adapter

The new [`CoR6ShadowAdapterR1.ps1`](CoR6ShadowAdapterR1.ps1) checks four exact pinned local R6 files:

| R6 object | Pinned SHA-256 |
| --- | --- |
| `RECEIVER_ACK_R6.json` | `84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a` |
| `FINAL_READBACK_R6.json` | `c31b1e4f7c9b11df093d134486e492a75edf5e5b6fd39d190400b460ce9592ee` |
| `RECEIPT_R6.json` | `bfc0db4d36ee1b350d5f480a7e12c689ffbb3bbf355b17c5aed4c83e47a2d3f7` |
| `ISOLATED_COBAR_PROJECTION_R6.html` | `e3203db8798e37b9798bf6c150076e60fddfbb27801943bec00e60eeebb116b1` |

It validates schema, WorkID, named **isolated** receiver, the underlying source/receipt graph, readback size, semantic scope, exact projection hash, and explicit negative assertions that live R5 and a human have not ACKed. It is a **pure, fail-closed reader**, not a system heartbeat or receipt-authoring R5 service. It projects a **historical** source observation with its actual age and normalized UTC timestamp.

An R0 candidate incorrectly rendered a timestamp carrying Toronto's `-05:00` offset under an `_utc` field. It was not deployed. R1 corrects this to UTC, keeping the predecessor available locally.

## Native WorkPad R4 staging

An additive [`CoBarWorkPadR4.ps1`](CoBarWorkPadR4.ps1) candidate adds one read-only `observe` command while retaining `status`, `work`, `proof`, `help`, and the existing stop control. Its response is explicitly:

`R6_ISOLATED_SOURCE_ONLY`: verified **historic** R6 isolated receiver readback; **live R5 pickup is NOT established**.

No model or provider is called, and unknown input fails closed. The R3 predecessor had a PowerShell line-continuation parser error. Its local failure was observed and preserved; R4 fixes it. The staged X2 `Start-CoDesktopR5_R4.ps1 -WorkPadTestOnly` (not deployed) achieved **14/14 PASS**, including the actual WPF button-click path for `observe` and local stop, while the running R2 process was left untouched.

### Independent verification

- [`Test-CoR6ShadowAdapterR1.ps1`](Test-CoR6ShadowAdapterR1.ps1): **16/16 PASS**, including correct source reading, live R5 negative ACK, normalized UTC, historical age, missing source, future-dated source and modified-byte rejection, plus checks the four original R6 files remained unchanged. Local receipt `ShadowQA_R1_20261130.json`; X2 exact file SHA-256 `48bc6051fa74380bcfa56e94363a7a20b1c5517a040a2745c80a9834fa4b4524`.
- [`Verify-R5R6NativeStage.py`](Verify-R5R6NativeStage.py): **14/14 PASS** through new WorkPad candidate, and separate readback of exact incumbent R2 source SHA, active PID, R5 status, and unchanged receiver-ACK boundary. Result `StagedNativeReadback_20261130.json`, SHA-256 `c2d9cd15b591fc269eebbc5c262047e5afe33943f3834dc04b25b7fe874cedd1`.

The original source files, complete staged native R4 launcher and test-side fixture copies remain only under X2 CoFarm. Public source files contain code for the bounded read-only experiment and generalized claims, not captured third-party messages.

## Next effect election

**Do not run the existing `Promote-CoBarR5WorkPad_R4.ps1` as-is.** Its preflight targets the former R5 owner, whereas the current elected host is already R2. It would correctly fail closed, and blindly modifying the launcher or stopping the live R5 instance would risk the user's front door.

Before a real cutover:
1. Requalify *current* exact PID/script/status, single-owner mutex, collision domain, private data scope and existing source/rollback pins.
2. Prepare **new versioned**, no-clobber R4 stop, preflight, UIA, receipt and rollback helpers (not replacements of the R2 files). Dry run against the **current R2 owner**, not the long-retired original R5 host.
3. Perform one authorized reversible cutover only when window/focus effects are acceptable. Preserve CoTime and all R2 predecessors. Prove exact real R5 process uptake and `observe` command through genuine live native UI Automation.
4. Do not claim `PICKED_UP_BY_R5` until the *real R5 process* produces its own exact-object receiver readproof (or a separately justified genuine acknowledgment contract). Third-party UIA observation alone does not authenticate a receiver-origin ACK.
5. Test clean restart and recovery and ensure the source does not go falsely green when aged, missing or tampered. Keep user-input relays at zero whenever authority allows.

**Next safe action in this wave:** leave the live R2 owner alone; preserve R4 as a verifiable candidate on the existing draft PR. No new scheduler, external send, foreground takeover, public release or irreversible mutation.

## Nonclaims

`LOCAL_IS_NOT_LANDED`; `VALIDATION_IS_NOT_ACCEPTANCE`; `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF`; `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE`; `HASHING_IS_NOT_SEMANTIC_INGESTION`; `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`; `STAGED_NATIVE_QA_NE_LIVE_R5_ADOPTION`; `SCREEN_VISIBILITY_NE_AUTHORITY`; `HISTORICAL_SAMPLE_NE_CURRENT_HEALTH`.
