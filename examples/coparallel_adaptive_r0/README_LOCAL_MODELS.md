# Local inference scaling on X2 (30 November 2026)

**State:** Measured, same-host source-bound proof. Public-safe draft; not deployed runtime, cross-provider continuity, or human UX acceptance.

## Question

Do independently useful local AI inferences get faster when two different model families are called at once, after separating cold-start overhead from execution?

## Reuse and setup

X2 already had an active CoTidal supervisor and installed `qwen3:4b` and `gemma3:12b` in Ollama. No additional model download, UI capture, scheduler modification or external send was authorized or performed.

The existing proof-wave from [CoParallel Adaptive R0](README.md) showed **118.77 ms serial vs 119.17 ms four-way parallel** for cheap read-only checks. Two independent inference tasks were then run against `127.0.0.1:11434` with `think:false`, fixed prompts, temperature 0, `num_ctx=1536`, and separate bounded requests. Trials were counterbalanced (serial → parallel, then parallel → serial), and model output hashes, token counts, load durations and request timing were retained privately with immutable receipts.

## Results

| Test | Qwen warm-up | Gemma warm-up | Average serial | Average parallel | Outcome |
|---|---:|---:|---:|---:|---|
| 115-token cap | 59.14 s | 2.72 s | 1.746 s | 1.713 s | Parallel about 1.9% faster |
| 320-token cap | 0.287 s | 0.082 s | 4.642 s | 4.792 s | Parallel about 3.1% slower |

Both workloads completed two matched trials, each of which produced both local-model responses under both execution modes. `8/8` calls per workload passed the local completion check. At 320 tokens, every long-output result reached the cap.

**Interpretation:** No reliable speedup established at a two-model width for these workloads. Initial Qwen loading dominated the short-run user experience, whereas warm paired inference completed in seconds. Concurrent use may compete for X2 GPU/CPU/memory resources. That contention is a hypothesis, not a measured causal diagnosis. Two trials per workload cannot support statistical generalization or vendor-wide claims.

## Evidence and proof boundary

- Short benchmark JSON SHA-256: `b11a6c865f83ded99d08045fa9e5d4d79150665474a4d6d52f7b60f5ede1026d`
- Long benchmark JSON SHA-256: `fba61cf5b9643ec88f0dc570c8efb38342c33661adf37a068246213554bb6cf7`
- Same-host independent readback receipt SHA-256: `1f09be3822fe252dc4ec98201af665c8908277cb897b05b0697d2436bab5c3a3`
- Source scripts: [bounded inference R0](local_model_benchmark.py), [long-output R1](local_model_benchmark_heavy.py), and [independent hash/negative-control check](verify_local_model_readback.py).
- Machine-readable public-safe summary: [results_20261130_local_models.json](results_20261130_local_models.json).
- Local proof roots: `D:\CoCivium\CoFarm\CoParallelModelBench_20261130_R0\runs\` and `D:\CoCivium\CoFarm\CoParallelModelBench_20261130_R1\runs\`.

The independent verifier was a **separate Python process on the same X2**, not an off-host receiver, and it checked both model-benchmark JSON files against their recorded SHA-256, script sources, counts, safety nonclaims and simulated tamper cases. No CoEx/canon promotion or downstream uptake is implied.

## Governing CoParallel decision

1. Reuse already-warm local workers where latency matters. Do not keep large models indefinitely loaded solely to earn an attractive benchmark number.
2. Parallelize independent research across distinct resources and failure domains when the predicted useful work exceeds concurrency, coordination, memory, and trust costs.
3. Deduplicate proposals and elect one writer per shared effect. Multiple observers and challenger models may operate concurrently; their outputs must not silently become authority.
4. For X2's present two-model single-host pair, retain current scheduler width until a measured improvement is shown on larger meaningful workloads, preferably across separate hosts.
5. The next higher-value proof is **one idempotent, consented, machine-owned CoPing → CoPong handoff between independently addressable endpoints with exact receiver acknowledgment and visible CoOrb status**, then unattended restart and cold recovery. Further local speed trials alone will not remove the user's manual session relay.

`TASK_EXIT_ZERO_NE_USER_VALUE` · `SOURCE_HASH_NE_RECEIVER_ACK` · `TWO_MODEL_FAMILIES_NE_TWO_VENDOR_SESSIONS` · `NARROW_BENCH_NE_GENERAL_SPEEDUP` · `PROPOSAL_NE_AUTONOMOUS_ACTUATION` · `NO_NEW_SCHEDULER`.
