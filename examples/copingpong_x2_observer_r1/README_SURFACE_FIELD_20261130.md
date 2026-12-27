# CoSurfaceField R0 | One screenshot, multiple truths, one useful next action

**Status:** generalized, public-safe CoOrb/CoFleet design delta; private screenshot evidence remains in the user's conversation and a **private X2 metadata pointer only**. This document is not a production feed, a public screenshot, a global session census, an acknowledgment of provider-to-provider transport, or a command to modify the user's active UI.

## Source observation: 30 November 2026

One user-supplied X2 multi-window screenshot shows a locally served rickBar, a separate CoAll / Here bottom bar, ChatGPT, Claude, WhatsApp/Meta AI, and a PowerShell diagnostic. The screenshot is a **composite moment**, not evidence that those tools exchange durable objects or share permissions. Do not copy WhatsApp contacts, messages, private browser tabs, or underlying screenshot bytes into public source.

A separately authorized, read-only X2 inspection established these **specific** boundaries:

| Observed boundary | Evidence-specific outcome |
|---|---|
| Local rickBar | `HTTP 200`, title `rickBar`, loopback port **8767**, serviced by `rickbar_local_web_r2.py` |
| Older local RickBar | Separate process `rickbar_local_web_r1.py` listens on **8766**. Different ports are not a port collision; whether one UX should retire is a separate election |
| CoObserve R6 | `FINAL_READBACK_R6.json`: **17** exact objects/upstream receipts checked; isolated X2 receiver pickup true; live CoBar R5 pickup false; human acceptance false |
| CoBarCurrentnessProjection2Min | Task **Disabled**. That does not prove all versions of a CoBar/CoOrb/RickBar interface are absent |
| CoPing copyblock inbox processor | Windows task **Ready**, last result 0; packet processing cannot certify cross-provider delivery |
| Provider sessions visible in screenshot | Neither the presence of ChatGPT/Claude/Meta tabs nor an AI's self-described tools proves an authorized machine-to-machine WorkID bridge |

The screenshots show a local model declining a straightforward clock request and presenting dated knowledge in a current-affairs request. This suggests a **source-of-time** and **current-world-facts** capability gap, not evidence that the model or host lacks a clock. A safe adapter would source the host time with timestamp, timezone, observer and staleness limits, and separately retrieve/verify any current external facts. Do not silently treat the model's training-date narrative as present knowledge.

One Claude panel reports missing mounted folders/connected GitHub, and a usage limit. This is **session-specific self-report and UI evidence**, not a company-wide outage. Another panel shows Meta AI discussing session continuity and staged rules; nothing visible proves Meta's WhatsApp chat is an authorized API receiver or that planned milestones were executed. Visible reminder UI is not a completed automation receipt.

## Reusable relation operators

**(1) Observed surface != current receiver.** Distinguish SCREEN_VISIBLE, OS_PROCESS_OBSERVED, HTTP_ENDPOINT_READBACK, SOURCE_HASHED, RECEIVER_AUTHORED_EXACT_READPROOF, INTEGRATION_ACCEPTED, HUMAN_USE_ACCEPTED.

**(2) Same WorkID != shared session privileges.** Store one portable, consent-scoped WorkID and only pass approved task objects through independently authorized adapters. Do not scrape chats or ask the user to ferry raw context.

**(3) Capability is per session and per moment.** Bind connectivity, permissions, model/provider quotas and input/output limits to a dated capability record. A missing GitHub connector for one worker does not imply other workers lack it.

**(4) UI should communicate boundaries, not enthusiasm.** The footer may show source age; "Ready" needs a declared target: process ready, task ready, receiver ready, current content ready and effective useful output are different. Model truncation is a content-quality hold even if delivery succeeds.

**(5) Multiplicity may be productive.** The screenshot shows many open contexts. Preserve R1/R2 predecessor variants and multiple provider front ends; elect one *primary user front* and one writer per effect, but never infer that every other context must be killed or merged.

**(6) Reversible challenge and null operators.** For each claim, ask: What direct counterevidence would downgrade it? What if no single integrated bar is needed? What minimal shared contract transfers useful work without sharing entire chat histories? What if an idle session is intentionally asleep, not broken?

**(7) Attention must decline as usefulness rises.** Measure user relays per accepted effect, false-positive alerting, interruption count, time to one recoverable outcome, comprehension after interruption, and user-controlled stop/exit. Model token volume and visible window count do not qualify as progress.

## Candidate data contract

See [`co_surface_relation_boundary_r0.json`](co_surface_relation_boundary_r0.json). This is an additive, non-governing lens over the pre-existing [CoFleetProjection R4 contract](../../docs/UX/COFLEET_RICKBAR_R4.md) and [CoOrb Local UX R0](../../docs/Architecture/COORB_LOCAL_UX_REGENERATIVE_R0_20261026.md). It does **not** create a new canonical memory database, independently scheduled observer, runtime permission, or mandatory UX surface.

Per relation: `WorkID / source / screen-observed-at / independent-receiver-observed-at / observer / scope / privacy / authority / connection type / exact source hash / receiver ACK / output quality / presentation version / lifecycle / explicit unknowns / predecessor / reversible next deed`.

### Six falsifiable next probes

1. When a current UI is visible but its receiver has not ACKed, show **VISIBLE_ONLY** rather than **INTEGRATED**.
2. When two localhost processes use different ports, show **TWO_VARIANTS**, not a false port conflict or two independent provider realms.
3. When source age exceeds the elected TTL, show **STALE** even if the server still responds HTTP 200.
4. When one provider session lacks a connector or hits its quota, route an approved WorkID only to a qualified alternate; do not infer the user's approval of a new account or a private-context export.
5. When the local model cannot answer host time, check a host-clock adapter with timezone/source/age; do not make up an internet or current-government answer.
6. When an isolated R6 adapter ACKs but live R5 has not read it, preserve two separate fields: `isolated_pickup=PASS`, `live_cobar_pickup=HOLD`. Require actual live R5 readproof, user-visible pickup and rollback before acceptance.

A seventh quality gate remains separate: a text response that hits its token cap and terminates abruptly is **not** upgraded to a useful answer simply because transport succeeded. In the predecessor [CoPingPong auto-pickup proof](README_AUTO_PICKUP_20261130.md), transport passed and the Qwen content-quality gate held.

## Durable private context vs reusable public pattern

Private X2 pointer: `D:\CoCivium\CoFarm\CoSurfaceField_ScreenshotRelations_20261130_R0\CoSurfaceField_PrivateObservation_R0.json`. It records a hash of the user-supplied image and scoped, sanitized panel descriptions. **The original image bytes were not copied to X2**, so this pointer is not an independently restorable screenshot backup. The public repository receives only generalized findings, no screenshot and no WhatsApp or other private chat contents.

Bounded evidence ≠ complete machine history. Source hash ≠ semantic validation. Screenshot ≠ receiver acknowledgment. The user's continued manual chat input is still a real unsolved product debt.

## Elected next transition

**Do not build another bar.** One existing, authorized CoBar R5 owner should evaluate a *read-only status adapter* that accepts the exact R6 or CoPingPong receipt and shows WorkID/currentness/receiver/output quality in the presently visible front. Preserve R1/R2 predecessors, original CoTime feed, all current task settings and rollback route. Test cold restart, source aging, attention cost and exact live receiver ACK before integrating any new source.

**Nonclaims:** `LOCAL_IS_NOT_LANDED`, `VALIDATION_IS_NOT_ACCEPTANCE`, `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF`, `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE`, `HASHING_IS_NOT_SEMANTIC_INGESTION`, `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`, `SCREENSHOT_NE_RUNTIME`, `PROVIDER_UI_NE_API_ACCESS`, `TWO_MODEL_FAMILIES_NE_CROSS_PROVIDER_AUTONOMY`.
