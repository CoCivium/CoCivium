# CoPingPong X2 automatic local receiver pickup, 30 November 2026

**Proven:** one bounded, no-human-relay Qwen-to-Gemma work-object exchange **between two separate OS processes on X2**, where the prestarted receiving worker automatically detects an incoming file, validates its source/identity/content hashes, obtains a second local model response, writes an exact-object receiver ACK, and the sender independently reads that ACK. A third process independently verified the result.

**Not proven:** an always-on service, a self-starting worker after reboot, a hosted cross-vendor conversation, independent failure domains, actual CoBar foreground integration, useful user-facing answer quality, public release, or CoEx/canon.

## Existing lineage reused, not displaced

- The [preceding X2 evidence CoOrb R1](README.md) rendered historic CoPingPong/CoTidal proofs without claiming autonomous pickup.
- The preceding `CoPingPong_NoTouch_20261129_R0` already showed a one-shot Qwen/Gemma exchange and a separate-process ACK, and the `R2_ShadowGate_20261129` candidate had passed **31/31 admission-preflight checks but lacked authenticated live admission**. Those sources were inspected; neither was overwritten or promoted.
- Existing `CoPing_CopyBlock_InboxProcessor_1min_V05` and `CoTidalSessionSupervisor10Min` scheduled tasks were not changed. The isolated test does **not** write into the legacy live CoPing text inbox.

## Exactly what the new run did

At `2026-11-30T12:16:26Z` X2 ran [`local_auto_pickup_r0.py`](local_auto_pickup_r0.py) once against an isolated, newly created CoFarm run root:

1. The parent creates a fresh run folder and launches a waiting **CoPong receiving process**, then a **CoPing sending process**. Parent does not relay message content.
2. CoPing asks locally installed `qwen3:4b` one synthetic question and atomically publishes a source-hash-pinned message into its dedicated inbox.
3. CoPong notices the file, independently validates WorkID, receiver, source, declared authority, payload hash, and Qwen text hash. It calls `gemma3:12b` on that synthetic content and writes a pinned answer followed by its own receipt.
4. CoPing independently validates the receiver ACK, the input/answer hashes and distinct process identity. A **third Python process** rechecks the chain.
5. A fourth process reruns the receiving logic against the same WorkID and proves **duplicate suppression with zero additional model calls**. The verifier rejects deliberate tampering and a wrong receiver identity.
6. A static, offline HTML proof view is generated for CoOrb-oriented inspection. Independent QA renders desktop and narrow browser views without taking over the foreground desktop.

| Observation | Exact result |
|---|---|
| Complete one-shot execution | **8.29 s** |
| Transport and negative checks | **13/13 PASS** |
| Sender process | X2 PID 34792 |
| Receiver process | X2 PID 13252 |
| Independent verifier | X2 PID 33596 |
| Replay process | X2 PID 48524 |
| New scheduled jobs | **0** |
| External sends or hosted-provider sessions | **0** |
| Actual CoBar foreground acceptance | **NOT TESTED** |
| Persistently autonomous wake/restart | **NOT TESTED** |

### Quality and UI are separate gates

The first Qwen response reached its `95`-token cap and stopped mid-sentence. This is a **content-quality HOLD**, even though the receiver transport, Gemma critique, identity/hash checks, and automatic ACK succeeded. Generated text is not automatically accepted evidence of usefulness.

Independent QA: `independent_qa_receipt_R1.json`, SHA-256 `9324fd0fcd21a61bb8d29b799c8d81834a93f1857c48f38065dc836bfe364244`.

The proof view rendered on X2 in desktop 1360×900 and a narrow 500×960 browser window, with no visible clipping in inspection. Those checks do not prove a real 390-CSS-pixel device, accessibility certification, user comprehension, or live CoBar pickup. The original R0 browser probe mislabeled a 1560-pixel screenshot as `narrow_css390`; [the successor QA R1](local_auto_pickup_qa_r1.py) uses a grounded 500-pixel viewport. The old receipt remains preserved as predecessor evidence, not silently rewritten.

## Reproduction and safety

The script is pinned to a specific **synthetic, already-hashed X2 CoFarm source**, works only with locally installed `qwen3:4b` and `gemma3:12b`, and creates exclusively named files under its own new `runs` directory. It does not overwrite source artifacts or need provider credentials. Running again creates another **one-shot** run, not a scheduled service. A nested worker checks that its run directory remains under the dedicated root.

```powershell
python -B D:\CoCivium\CoFarm\CoPingPong_AutoPickup_20261130_R0\autopickup.py
python -B D:\CoCivium\CoFarm\CoPingPong_AutoPickup_20261130_R0\qa_render_r1.py
```

Do not casually run simultaneous duplicate copies, enable legacy disabled UI tasks, or route real user data into this synthetic test. The current harness does not implement a host-wide elected lease, crash-safe side-effect journal, persistent scheduler, independent trust root, or kill/restart fault injection. Exactly-once *local receipt creation* is much narrower than exactly-once consequential external effects.

## Machine-readable evidence

The complete public-safe summary, source hashes, local evidence paths, held relations, and explicit nonclaims are in [`proof_20261130_local_autopickup.json`](proof_20261130_local_autopickup.json). X2's local run folder is `D:\CoCivium\CoFarm\CoPingPong_AutoPickup_20261130_R0\runs\20261130T121626374442Z`.

**Trust boundary:** One X2 + one Ollama server + distinct subprocesses. The verifier is independent at the process level only. The static HTML is not a foreground native product effect. GitHub review branch is source custody, not a native CoFarm integration or public launch.

## Highest-value next step

Qualify one existing authorized local wake event, not another rival scheduler; let it start or recover a **dedicated lease-controlled receiver** and resume outstanding WorkIDs after process termination. Demonstrate content-quality rejection and correction, idempotent recovery after abrupt restart, and source-to-live-CoOrb readback before experimenting with actual vendor-hosted endpoints. Public/account/privacy effects remain separately authorized.

`RECEIVER_ACK_NE_PUBLIC_RELEASE` · `ONE_SHOT_NE_PERSISTENT_WAKE` · `LOCAL_IS_NOT_LANDED` · `VALIDATION_IS_NOT_ACCEPTANCE` · `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF` · `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE` · `HASHING_IS_NOT_SEMANTIC_INGESTION` · `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`.
