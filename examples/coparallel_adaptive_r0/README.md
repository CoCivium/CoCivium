# CoParallel Adaptive R0 | Workload-aware parallelity on X2

**State:** candidate, local synthetic/source-bound benchmark from 2026-11-29. No new recurring worker, new hosted provider session, CoBar integration, or independent receiver handoff.

## Hypothesis

CoAll should maximize **marginal verified work** by parallelizing independent expensive research, discovery, countermodels, tests, source harvesting, cross-format projection, and recovery checks while serializing writes in shared collision domains.

Do **not** reflexively run everything concurrently. Cheap work may become slower because of worker startup, contention, memory pressure, or coordination.

`MANY_PROPOSERS_ONE_ELECTED_EFFECT_ACTUATOR`.

## Actual X2 experiment

The accompanying `run_parallel.py` read existing CoFarm evidence and executed four independent lanes once sequentially and once using a four-thread pool:

- **CoTidal:** latest scheduled receipt source-bound by SHA-256, state, time and lane metrics.
- **CoPingPong local Qwen/Gemma:** two model-family outputs and SHA-256 checks; test readback only, not a fresh model call.
- **Remote observer + X2 ACK:** exact PONG hash and historical upstream CoTidal receipt.
- **UX regression:** prior CoOrb JSON/headless-render QA and 12 CoRecognition deterministic tests.

All lanes verified source bytes; serial and parallel outputs had matching evidence hashes. Only public-safe results are committed, not local private CoFarm contents.

| Run | Sequential wall ms | Parallel wall ms | Ratio (serial / parallel) | Lane result |
| --- | ---: | ---: | ---: | --- |
| 1 | 116.44 | 119.66 | 0.97 | 4/4 |
| 2 | 122.22 | 117.27 | 1.04 | 4/4 |
| 3 | 120.65 | 120.96 | 1.00 | 4/4 |
| 4 | 115.76 | 118.78 | 0.97 | 4/4 |
| **Mean** | **118.77** | **119.17** | **0.997** | **16/16 checks across four trials** |

**Conclusion:** This tiny workload produced no meaningful concurrency speedup. One four-lane run was about 4% faster, three showed parity or were slightly slower. That does **not** falsify massive parallelity for larger, independent expensive work. It demonstrates why the scheduler should adapt to measured work and cost.

Note: the four trials were launched via X2 read-only commands, with each trial creating a new exclusive output directory. The trials themselves can overlap but the per-trial comparisons were serial-first, parallel-second. This is a scoping experiment, **not** a rigorous benchmark; a proper benchmark randomizes ordering, separates warm-up, measures time distribution and resource pressure, and repeats under controlled host load.

## Output and custody

X2 local root:
`D:\CoCivium\CoFarm\CoParallelProof_20261129_R0\runs\`

Each run has immutable `source_snapshot.json`, static `index.html` front door, and a `receipt.json`. Representative first-run receipt:
- `source_script_sha256`: `8e3c715fcb392f9bdf1506c46a76c8c83679fd670c5b975434f9f7d6ac5f20f0`
- `source_snapshot_sha256`: `373620cec3003442cdf2cb3b469cc291b283ad9dee16fba1df0e8a593f5c9841`
- `html_sha256`: `815ebc6608ea6fab285cbdb7f86030ee2d01095127c00f898f9f8c370154bbe7`
- `reader_ack=false`, `coex=false`.

The source includes X2-specific paths and is only to be run on an authorized matching machine after path qualification. No user mail, model inference, subscriptions, public release, desktop task mutations, session control, or credentials were touched.

## Adaptive scheduling decision model

1. Group work by distinct source, output, side effects, collision domain and authority. Deduplicate identical reads first.
2. Estimate marginal verified benefit and predicted total cost, including token, compute, memory, fan-in, retries, and human attention.
3. If independent/expensive: parallel bounded proposals and tests with cancellation and budgets.
4. If cheap/latency-sensitive: inline or batch without worker fan-out.
5. If state mutation: acquire one elected actuator with idempotence key, read-before-write, effect gate and receiver ACK.
6. Compare predicted throughput to actual receipts. Use a sequential baseline and negative controls.
7. Sleep workers when marginal value drops; wake from real external/event changes rather than repetitive manual chat nods.

**Unproven:** actual cross-provider CoPingPong session exchange, automation of the ChatGPT session UI, live X2 foreground CoBar acceptance, cold restore across independent hosts, 24-hour unattended self-recovery, human benefit.

**Next highest-value test:** a bounded expensive per-lane workload using independent local models with a serial baseline, concurrency budgets, bounded timeouts, and no external sends. Only then consider altering an existing scheduler's elected width.

## Invariants

`PARALLEL_LOGICAL_WORK_NE_MULTIPLE_PROVIDER_SESSIONS` · `FAST_NE_USEFUL` · `LOCAL_HASH_NE_OFF_HOST_LANDING` · `TEST_PASS_NE_RECEIVER_ACCEPTANCE` · `LOCAL_IS_NOT_LANDED` · `VALIDATION_IS_NOT_ACCEPTANCE` · `NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF` · `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE` · `HASHING_IS_NOT_SEMANTIC_INGESTION` · `DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY`.
