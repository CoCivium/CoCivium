# CoPingPong X2 CoMap/CoOrb evidence observer R1

**State:** X2 local one-shot proof, draft source branch, not live CoBar/CoOrb or cross-provider session runtime.

A self-contained, read-only source-to-render observer of *actual* X2 CoFarm receipts. It reuses existing workers and the existing CoTidal and CoPing scheduled tasks. It does not schedule, launch or modify workers, read browser conversations, control input devices, or send to another service.

## What happened on X2 (2026-11-29 UTC)

- Independently inspected the Windows scheduled tasks: CoTidal 10-minute supervisor **Ready** with latest task result 0, CoPing 1-minute copyblock processor **Ready** with result 0. The legacy CoBar 2-minute currentness task was **Disabled**, deliberately left unchanged.
- Read the CoTidal current status and bound its exact most recent `99_RECEIPT.json` by SHA-256; observed bounded width 4, 522 logical items, 6/6 lanes pass, and 6 unbound seed families. These counts do **not** represent 522 live models or cross-vendor sessions.
- Verified a one-shot local Ollama Qwen3:4b → Gemma3:12b exchange from its receipt. Both models share the same X2 local host and failure domain.
- Reverified a ChatGPT remote-observer PONG file and a separate X2 Python receiver ACK for the exact PONG bytes and upstream CoTidal receipt.
- Produced `D:\CoCivium\CoFarm\CoPingPong_CoOrb_Observer_20261129_R1\runs\20261129T210633635238Z\` with immutable `snapshot.json`, self-contained `index.html` and `receipt.json`. The HTML's SHA-256 was `981a16c389f0e9a096165004c33f2dd80530e6f03731e13c4f4352d40e047a85`. Five observed evidence objects and four missing acceptance joins were visible.
- A separate `verify_snapshot.py` asserted source hashes, zero external effects, currentness and nonclaims and created `qa_receipt.json`. Headless Edge renders at 1440×900 and nominal 390×844 yielded PNG files on X2. The initial narrow *pixel* screenshot cropped a desktop-layout viewport. A further `--force-device-scale-factor=2 --window-size=780,1688` probe produced a visibly responsive narrow layout; this is a **visual check**, not fully automated viewport/overflow certification or native human acceptance.

## Run safely on an authorized Windows X2

```powershell
python examples/copingpong_x2_observer_r1/build_snapshot.py
python examples/copingpong_x2_observer_r1/verify_snapshot.py
```

The scripts use the current X2 private CoFarm paths. On other hosts these are intentionally **not** portable claims. Adapt source paths only after requalifying actual receivers, authority and privacy. Snapshots are stamped and created exclusively; a collision cannot overwrite a prior run.

The observer runs **once** when invoked. Nothing is installed or scheduled. Every render is a time-stamped snapshot and should never be represented as a live stream. Run again to produce a distinct new snapshot after a material source delta, if there is an already authorized host scheduler. Do **not** add a rival scheduler or switch on the disabled CoBar task to make the demo look live.

## Safe next proof

Show the snapshot in a current X2 native user-facing CoBar/CoOrb window, preserve its read-only state and visible source age, then acquire actual UI readback and human comprehension evidence. Separately show one idempotent automatic CoPing → CoPong receiver pickup across independently identified vendor endpoints with explicit authority, no manual copy and no duplicate writer. Finally test independent off-host recovery.

**Rails:** `LOCAL_TWO_MODEL_FAMILIES_NE_TWO_PROVIDER_SESSIONS` · `EXACT_HASH_NE_USER_BENEFIT` · `SCHEDULED_TASK_READY_NE_LIVE_UI` · `EVIDENCE_VIEW_NE_EFFECT_AUTHORITY` · `RICK_NOD_NE_SYSTEM_HEARTBEAT` · `GITHUB_BRANCH_NE_COFARM_DEPLOYMENT` · `NO_CANON_OR_COEX_INFERENCE`.

Source relationships: `docs/Architecture/COMAP_COORB_COAHEAD_TEMPORAL_R0A_20261023.md`, `docs/Architecture/RICKBAR_CONTINUITY_R1_20261108.md`, `docs/Evolution/COREGROUP_PEER_EVIDENCE_CONTRACT_R0.md`, `examples/cogbx_ux_exemplar_r0/`, and X2's own verified receipts.
