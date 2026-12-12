# CoSingleTray R1→R2 | One CoCivium home, truthful health, no new tray owner

**CoHereNow:** As observed on X2 on 30 November 2026 at approximately 16:13–16:20 UTC, the native CoBar R7 remained alive under PID **59440**, existing Guardian recovery checks were passing, and three separate **CoCivium-owned** resident UI/process sources were identified: R7 CoBar PID **59440**, CoGuardian tray PID **39044**, and the older CoCivium.exe CoCrystalMorph tray helper PID **22232**.

**The user-visible problem:** The separate Guardian tray repeatedly shows `TASK_WARNING`. The original Guardian source effectively counts **every** task state other than `Ready` as a warning, including `Running` and `Disabled`. The latest X2 `CoGuardianStatusR0` snapshot showed **6 Ready, 1 Running, 1 Disabled**. A running one-minute watchdog is not itself a failure. A disabled task is an unresolved **intent/authority** state, not automatic proof of a failed task. No one is authorized to enable it from a tray color.

The original `CoSingleTray_StatusModel_R0.ps1` was recovered from CoFarm and had the same blanket non-Ready assumption. This evolution reuses that design direction rather than creating a third control framework.

## Elected owner and exact effect boundary

**Elected home candidate:** the already-running CoBar R7 front door and its CoOrb, **not another new NotifyIcon**. CoGuardian's watchdog and currentness routines can remain independent workers even when CoGuardian's separate icon is eventually retired. The old CoCivium.exe helper contains useful local navigation links but identifies itself as a **lab-grade visible bloom tray helper**, not a full application runtime; many of its `CoCrystalMorph` entries are placeholders.

The current implementation is an **additive, read-only renderer and status classifier only**:

- [`CoSingleTray_StatusTruth_R2.py`](CoSingleTray_StatusTruth_R2.py) reads the current R7 renderer, existing Guardian recovery receipt, monitored task-state snapshot and existing session checkpoint pointer. The script never starts, stops, disables or enables a task or process.
- It distinguishes `Ready`, `Running`, `Queued`, `Disabled`, unknown states, clock anomalies, missing sources, confirmed check failure, and received versus merely claimed ACK.
- CoBar's **UI heartbeat** (`observed_at`) is kept separate from the **underlying CoTime sample** (`source_observed_at`). The demonstrated R2 preview showed an essentially current UI tick while its CoTime source was **5.4 minutes old**. A model can display source age; it does **not** infer an undocumented source deadline.
- The current `receiver_ack` remains `NOT_ESTABLISHED`. Historical R6 pickup remains explicitly historical.
- Source age and disabled-task intention lead to an explanatory **AMBER** without inventing a verified actionable fault. Full-green would require appropriate independent proof that this source does not provide.

## Verified evidence and retained failures

| Proof | State | Qualification |
|---|---|---|
| [Task-status negative controls](STATUS_MODEL_QA_20261130T161352368143Z.json) | **25/25 PASS** | Synthetic, source-classification only |
| [CoTime source age separation tests](STATUS_R2_AGE_QA_20261130T161941442044Z.json) | **9/9 PASS** | UI tick ≠ source sample freshness |
| X2 exact three-process owner census | **PASS** | Only the three exact scoped Co-owned source PIDs; not full OS icon scan |
| Six immutable source/test hashes + four frozen rolling samples | **PASS** | Separate local X2 verifier with exact-object readproof |
| R2 desktop Edge screenshot | **RENDERED AND VISUALLY INSPECTED** | Local `runs/R2_preview_1440.png`; not human UX acceptance |
| Responsive probe | **STATIC PROBE ONLY** | No real mobile hardware qualification |
| Live CoTray consolidation | **NOT DEPLOYED** | No tray host/process/task changes or extra startup |
| Session-to-session hosted AI relaunch | **NOT PROVEN** | Local CoFarm checkpoint is a recoverable pointer, not a hosted session trigger |

The first independent verifier held because it incorrectly demanded that rolling R7/Guardian status files retain their old SHA-256 indefinitely. This was corrected by [`Freeze-TrayRollingSources_R1.py`](Freeze-TrayRollingSources_R1.py), which copies each selected status's exact bytes into an immutable private candidate snapshot. The [corrected verifier](Verify-CoSingleTray_R4.py) passed **six immutable sources and four frozen rolling objects**, and re-read the live sources for freshness. Earlier failed receipts remain in CoFarm; do not overwrite or mark them retroactively PASS.

Actual local frozen capture: `D:\CoCivium\CoFarm\CoDesktop\CoSingleTray_StatusTruth_R1_20261130\samples\20261130T161700655947Z_286e4e51`. Its exact writer receipt SHA-256 is `d6c239c1bcfe99e46a2d8a815f9105fbbb23f6d8f77edfae6752d308dab5040a`. The corrected independent reader receipt's SHA-256 is `9be0308c6b4b0759583c5c056c177e8c4eb3eec12881712f24a3eb0fd42e2b75`.

The live R7, Guardian tray and legacy CoCivium.exe tray processes were **not replaced or exited**, and the disabled middleware task remains disabled. The preview includes a proposed halo/status mark, but no actual Windows `NotifyIcon` or tray pin was created.

## Consolidation architecture, rather than a fourth tray

1. **One elected CoCivium-owned UI owner:** CoBar / CoOrb, with a single status and control menu, one keyboard/mouse target, and accessible names.
2. **Independent headless services:** Guardian, CoTime, CoTidal and other authorized monitors keep running as workers, not as one resident icon each.
3. **Source-qualified menu migration:** Carry valid CoCivium.exe links into the bar's Tools/Advanced section; remove placeholder menu items from the primary journey. Do not confuse a local wireframe with deployed runtime.
4. **Target-specific effects:** Exit the bar, stop a service, quit a provider application, and toggle PowerToys Awake are different authorities and recovery domains. A unified `Quit all` would be a particularly efficient way to lose work. No such action is provided.
5. **Third-party icons remain their vendors' responsibility:** ChatGPT, Ollama, PowerToys, remote desktop utilities and messaging apps can be linked or observed only with suitable APIs and permission. Windows governs notification-area visibility and pinning.
6. **Fail-closed source age and intent:** Any missing/stale input downgrades, and `Disabled` is annotated `INTENT_UNVERIFIED` until a corresponding authority receipt exists. `Task Scheduler Ready/Running` is not completion or useful output.
7. **Session-loss resilience:** Independent local checkpoint and exact receiver readproof must not be mistaken for the ability to resurrect a ChatGPT or Claude provider thread. The older [session continuity bootcard](../session_continuity_r0/README.md) remains the place to revalidate live host and recovery on the next turn.

## One next reversible deed

Prepare **one source-pinned CoBar menu-adapter canary**, consuming R2 status and the current legacy helper's validated launch targets, while retaining the single elected R7 process and the existing Guardian recovery task. Run native UI tests and rollback before retiring either legacy NotifyIcon. A separate review should determine whether the disabled middleware task is intentionally parked, not automatically restart it.

**Lifecycle:** `R2_SOURCE_VERIFIED_LOCAL`; `TRAY_OWNER_CENSUS_LOCAL_RECEIVER_READPROOF`; `GITHUB_DRAFT_REVIEW_CUSTODY`. **Not** `INTEGRATED`, `CoEx`, canon, human UX accepted, public release or hosted federation.

`LOCAL_IS_NOT_LANDED` · `VALIDATION_IS_NOT_ACCEPTANCE` · `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF` · `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE` · `HASHING_IS_NOT_SEMANTIC_INGESTION` · `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`.
