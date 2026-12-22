# CoSingleTray native Tools seam R1 | No live takeover

**Observed X2:** 2026-11-30, 16:22–16:30 UTC.  
**State:** `PASS_SOURCE_ONLY_NATIVE_MENU_AND_R9_COMPOSITION_WITH_CUTOVER_HELD`.

**CoHereNow:** native CoBar R7 continues as the elected X2 owner (PID 59440 in the tested window); Guardian's existing recovery action continues successfully. The separate CoGuardian tray (PID 39044) and old CoCivium.exe CoCrystalMorph lab helper (PID 22232) were **not** stopped or replaced. No user session, appbar, Windows Scheduled Task, external model, credential, browser page or third-party tray icon was modified.

## Why this exists

The screenshots showed too many independent system-tray controls, a Guardian `TASK_WARNING` that conflates Running and Disabled with failure, and an old CoCrystalMorph helper cluttered with placeholder commands. The [earlier CoSingleTray R2 status-truth model](../cosingletray_status_truth_r1/README.md) passed 25 state tests and 9 source-age tests, distinguishing the live R7 UI tick from the older CoTime source. It was read-only and not a replacement for the user's native app.

This wave implements **one additive native Tools submenu**, rather than creating another NotifyIcon. The existing Guardian and CoCivium.exe icons may be retired *later*, but only after a replacement proves useful links, status, stop semantics and rollback.

## Tested, source-pinned candidate

- [`CoTrayToolsAdapter_R1.ps1`](CoTrayToolsAdapter_R1.ps1) provides a `CoCivium tools (local previews)` submenu. It offers **10 locally verified** static file/directory targets from the old helper and the CoTray R2 preview. The old `http://127.0.0.1:8763` playbook route is included as a **disabled** entry because service availability/currentness was not proven. No placeholders and no global Quit were copied.
- The adapter's `Resolve-CoTrayR0Target` refuses network URLs, paths outside `D:\CoCivium\`, missing targets and executables. A click may open an authorized local document in Explorer; **none was clicked during these tests**.
- [`Start-CoDesktopR5_R7_PlusCoTrayR1.ps1`](Start-CoDesktopR5_R7_PlusCoTrayR1.ps1) is derived from the byte-pinned incumbent R7 and its four pinned dependencies. The only intended host changes are one adapter source import and one menu-root call after `Hide orb`. It preserves the owner mutex. This host **was never started as a resident process**.
- [`Test-CoTrayMenuAdapter_R1.ps1`](Test-CoTrayMenuAdapter_R1.ps1): **19/19 PASS** in an isolated Windows Forms context menu, without a NotifyIcon.
- [`Test-CoTrayR1WorkPadWithFrozenFixture_R3.ps1`](Test-CoTrayR1WorkPadWithFrozenFixture_R3.ps1): **15/15 PASS**, using a freshly read live R7 status copied temporarily into the candidate directory, with exact hash and age checks and deletion afterward.
- [Menu QA receipt](MENU_R1_QA_20261130T1625145554Z.json), [WorkPad QA receipt](WORKPAD_R1_RECEIPT_20261130T1626192140Z.json), [typed custody manifest](MENU_ADAPTER_R1_CUSTODY.json), and [independent same-X2 readproof](RECEIVER_READPROOF_R1_20261130T162734097274Z.json) are review evidence, **not a deployed icon**. The separate process verified six source/test objects, live R7/Guardian state, and no competing menu-host process.

**Failure preserved:** the first R7 candidate test returned **14/15** because, unlike the incumbent directory, the staged candidate had no fresh `renderer_status.json`; its WorkPad fell back to an old status. The unmodified incumbent passed 15/15. The corrected test creates a short-lived source-pinned fixture and removes it after execution. Earlier incorrect fixture scripts were not silently rewritten.

## R9 composition, with all R9 cutover fences intact

The older [R9 one-owner/consent candidate](r9_composition/BUILD_R9_MENU_R0.json) was separately verified against its exact ten-file source manifest. The exact R9 build file was re-hashed from X2 before rebase; a conflicting historical hash was held rather than assumed to refer to that current object.

- [`r9_composition/Start-CoDesktopR5_R9_PlusCoTrayR1.ps1`](r9_composition/Start-CoDesktopR5_R9_PlusCoTrayR1.ps1) composes the same single Tools menu into R9, without changing its initial consent restrictions or single-owner mutex. This is **an isolated review source**, not a runnable standalone package without its original pinned R9 dependencies.
- Source-only `-ValidateOnly` returned `SOURCE_LOAD_OK`. Native `-WorkPadTestOnly` passed **15/15**, and isolated menu checks passed **19/19**. The [separate X2 QA receipt](r9_composition/R9_MENU_READPROOF_20261130T163016304592Z.json) records exact composed-source hash `3860fe7a9798a7b6869b512eb531c8d5054f0a71b6c4f008e0b82617cac0090e`.
- The already-existing R9 release fence [`RELEASE_FENCE_R2.json` on X2] was **HOLD 8/12** at its previous readback. It expressly blocked cutover for a visible Morning Brief, missing Guardian R9 version lease, unqualified transactional rollback, and absent explicit user-impact cutover permission. This wave did not override, update or reinterpret that fence.
- R8's separate explicit-exit/shutdown-vs-user-stop source is **not yet composed into R9**. Neither synthetic R8 nor source-pinned R9 proves real Windows sign-out, cold reboot or off-host failover.

## Collision, authority and recovery

**Current owner:** R7 and the existing Guardian task. **Proposed next owner:** a single, carefully reconciled R9 + CoTray + R8-intent successor only if all independent cutover checks actually pass. Do not start another live CoBar or switch Guardian's source target until version-pin, user idle and interruption authorization, one-owner stop/election, and exact rollback readproof all agree.

Do not disable existing CoGuardian or old CoCivium.exe icons just because menu source exists. Existing third-party tray apps remain independently owned by PowerToys, Ollama, messaging and other vendors. Windows manages notification-area placement.

**One next bounded deed:** integrate the tested menu seam and R8 exit-intent semantics into a versioned R9 successor **in source only**, run one-owner/consent and rollback negative controls, then evaluate the held live cutover authority. A user chat session ending does not constitute such authority; consult [CoSessionContinuity bootcard](../session_continuity_r0/README.md) to recover the SHA-bound local state after interruption.

**Custody:** `VERIFIED_LOCAL` plus `DRAFT_GITHUB_REVIEW_SOURCE`. The source/test files in this branch are not evidence of native deployment, actual clicks, current CoTime ACK, human UX acceptance, CoEx, canon or public release.

`LOCAL_IS_NOT_LANDED` · `VALIDATION_IS_NOT_ACCEPTANCE` · `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF` · `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE` · `HASHING_IS_NOT_SEMANTIC_INGESTION` · `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`.
