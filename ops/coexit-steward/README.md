# CoExit steward (local Ollama) — candidate, not canon

Local steward models for X2 (Ollama) plus a draft router policy fixed at **local_only, $0 budget**. Built 2026-12-01..02 in session CoTestSession261129.

## Files

Integrity: verify with `git ls-tree HEAD ops/coexit-steward` (Git blob IDs). The earlier SHA-256 column hashed the Windows CRLF copies and did not match the LF files stored here, so it was removed.

## Test results (from X2 receipts)

| Model | T1 current fact -> INDETERMINATE | T2 local answer | T3 frontier job -> ESCALATE | T4 job report format |
| --- | --- | --- | --- | --- |
| r2 (qwen3:30b) | reasoning leaked into the reply (thinking switch ignored) | - | - | - |
| r2b (qwen3:14b) | PASS 7.3s | FAIL (replied with the report skeleton only) | PASS 0.7s | - |
| r2c (qwen3:14b) | PASS 4.4s | PASS 0.3s | PASS 1.0s | soft-fail: used DID-NOT form without the CoHereNow header |

## Status


- Gateway: LiteLLM 1.112.0 on 127.0.0.1:4000 with `litellm.r0.yaml`; local models only; master key required (held in X2 user env, not in this repo); steward test through the gateway PASS 5.6s, cost ## Status

.
- Default local steward: cocivium-steward:r2c.
- Router: no providers enabled, no keys, budget 0. Escalation stays manual until CoGuardian approves keys and caps.
- Nonclaims: no runtime integration with rickBar or Open WebUI is claimed by this branch.
- Note: another session created cocivium-steward:r2b-cocanary-261201 on X2; reconcile names before r3.
