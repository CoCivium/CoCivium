# CoOrbWare+ / CoStretch+ / CoTurtle+ Renewable Horizon R1

**2026-10-23 | Public-safe FOSS research candidate | LOCAL/POSIX evidence only**

## CoHereNow

Reducing an active resource does **not** make reduction permanent. Distinguish:

- **LOSSLESS REDUCTION:** preserve a trusted exact-object digest, source namespace, recoverable checkpoint, privacy and current authority envelope. Rehydrate on an authorized future wake and compare exact bytes/result to the frozen baseline.
- **DORMANCY:** work can remain addressable with zero live workers. Reactivation requires current resources, authority, time, and receiver scope, not just a historical instruction.
- **LOSSY OR NONRECONSTRUCTIBLE REDUCTION:** if original source/provenance/model/environment or needed transformations were discarded, exact restoration is unproven or impossible. Reuse/approximation must be marked as such, not falsely called bit-for-bit recovery.
- **EXPIRING AUTHORITY:** restoring data never restores an expired/revoked capability by itself.
- **IRREVERSIBLE EFFECTS:** external sends, side effects, hardware changes, account deletions and lost receiver state are not undone by copying a local checkpoint.

`PERSISTING_OPTIONALITY != PERMANENT_EXECUTION`

## R1 result (bounded)

The test performed **27/27 PASS** checks in each of two independent reruns after the final trust-digest repair. It uses standard Python on a POSIX container and **two separately launched, deliberately killed OS child processes**:

1. **Killed before commit:** an explicitly owned child signals `PREPARED`, is killed by its own parent using `Popen.kill()` (observed exit code `-9` on Linux), then a fresh child computes and commits **one exact result**.
2. **Killed after durable commit but before ACK:** the owned child fsyncs and hard-link publishes an immutable local JSON object, signals `COMMITTED_UNACKED`, is killed, and a replacement child **reuses exactly the existing result**. The result file's hash and modification time remain unchanged, with no extra result file.

These are **local idempotency tests for one deterministic file**, NOT exactly-once global execution, process-kill recovery on Windows, crash-during-write, power-off durability, distributed consensus, third-party effect idempotency or an independently acknowledged receiver.

Also tested: 787-byte synthetic snapshot became 324-byte gzip without changing its exact recovered SHA-256; checkpoint+four further events matched an eight-event fresh baseline; missing trusted digest, altered but well-formed snapshot, changed source namespace, expired authority and corrupt gzip were all rejected. Four JSON projection types (`HEADLESS`, `COMAP`, `COORB`, `AMBIENT`) shared source identity while ambient suppressed detail. They are **not live CoOrbWare visual or physical device projections**.

## Run without accounts/network

Requires Python 3.10 or newer on a POSIX system that supports local hard links and child `SIGKILL`.

```sh
python3 rehydrate_r1.py --run /tmp/coorbware-r1-FRESH-UNIQUE-RUN
python3 verify_package.py .
```

The requested output directory must be absent; no existing result directory is overwritten. The script creates one child at a time, all inside the specified local test workspace. No third-party packages, provider calls, network, model, microphone, mouse remap, scheduler, email, CoVIA, .nodes/.sites, device pairing or external effects.

## CoStretch BenchmarkEvo

`benchmark_evo.jsonl` contains 7 evidence events under the existing `CoStretch.BenchmarkEvo.R0` *structural contract*: **3 PASS, 1 intentionally preserved FAIL, 3 HOLD**.

- PASS: compressed restart, physical child kill before commit, physical child kill after commit before ACK.
- FAIL: the generalization that lossy reduction must always be exactly reversible.
- HOLD: independent device/receiver, literal endless compute, user-requested external media/website/Gmail/model operational thresholds.

These tests neither validate the scientific outcome of any LLM research nor certify throughput, energy savings, privacy for real human data, site reliability, receiver acceptance, FOSS licence compatibility of third-party models, or production readiness.

## CoOrbWare+ extension, not a new truth store

A later CoMap/CoOrb/CoBar/RickBar, wallpaper, screensaver, or XR adapter should read the same versioned, provenance-bound work identity and show `CURRENT`, `DORMANT`, `STALE`, `HOLD`, `REHYDRATED`, `REVOKED` and `UNKNOWN` distinctly. Evidence/source time, receiver readproof, effect gate, unknown relations, stop predicates and privacy redaction must follow the work into every view.

An open-ended ordinal or recursively generatable set of hypotheses can produce **trillions of candidate descriptions**, but only a small bounded frontier runs. The worker lifecycle is finite:

`COLD -> QUALIFY -> WAKE -> FINITE_EPOCH -> CHECKPOINT -> COMPRESS -> DORMANT -> REVALIDATE -> NEXT_FINITE_EPOCH`

Use future authorized schedules or subscriptions for recurrence, not a self-spawning immortality loop. Negative controls must remain retrievable. Do not confuse stale `READY` UI, physical CPU time, inference token count, answer quality, durable ACK, or user experience.

## Additional experiment directions

- Real kill **during** durable write, interrupted storage write, disk-full, inode permission change, disk crash or partial fsync.
- Cross-device readproof on X2 and an independent receiver; substitute storage failure domains, not just separate process PIDs.
- Headless vs real visual CoOrbWare observer with the **same exact source hash**, stale and privacy controls, accessible keyboard and human comprehension benchmark.
- Adaptive work queues (serial/process/thread/model), workload mix, p50/p95/p99, CPU/RAM/energy/joules per *verified useful* result, cancellation and resource-pressure contraction.
- History/old-model replays bound to exact model, code, tool versions and private-data permissions; candidate Claude/Pi/Ollama branches remain separate.
- Open-ended mathematical hypothesis/experiment generators with falsifiers, diversity, dedupe, information gain, challenge and STOP thresholds; no million fake sessions or rate-limit evasion.

## Physical and external acceptance thresholds still HELD

User-proposed gates remain **NOT_RUN** here: video size >300 KB with thumbnail verified; ffprobe and blackdetect=0; GitHub public HTTP 200 in <2s; Gmail Primary latest <60s; identity log verified; Pi compatibility <2s; Claude credential presence <1s; local Ollama/Llama packet parse <3s. These are independent tasks, not collateral proof from a local crash test. Do not expose or scan credentials for speed tests.

## Source/custody boundaries

- `rehydrate_r1.py`: runnable standalone canary.
- `report.json`: selected run's checks, local child PIDs and exact result hashes.
- `snapshot.json.gz`: synthetic compressed snapshot only.
- `views.json`: synthetic read-only projections.
- `benchmark_evo.jsonl`: PASS/FAIL/HOLD with explicit nonclaims.
- `verify_package.py`: local manifest check, schema and receipt sanity; no external issuer verification.
- `manifest.json`: SHA-256 file hashes and versioned provenance.

`LOCAL_IS_NOT_LANDED | VALIDATION_IS_NOT_ACCEPTANCE | NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF | NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE | HASHING_IS_NOT_SEMANTIC_INGESTION | DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`

**CoGoAll | FOSS Forever | Working Together Respectfully | privacy-by-design | LoLs | pay forwards + sideways | display required, wear optional.**
