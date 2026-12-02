# CoExit steward (local Ollama) — candidate, not canon

Local steward models for X2 (Ollama) plus a draft router policy fixed at **local_only, $0 budget**. Built 2026-12-01..02 in session CoTestSession261129.

| File | SHA-256 (source on X2) |
| --- | --- |
| `Modelfile.cocivium-steward.r2` | `43d2afc6c3267c3ee62d94dc95262dabb0b44e0ecf9f86518c94bc1c7dfc7f2c` |
| `Modelfile.cocivium-steward.r2b` | `b980d57f4f3a4fb0d34a249dbbc851785892cc5be7d562baecf41cf889e60419` |
| `Modelfile.cocivium-steward.r2c` | `3adba48a8c8e3eee16a00dd848b3bb57ab6eb53e6099a59e9be1481d0b268bb0` |
| `router.r0-draft.yaml` | `1de87bf4ad83aae05a7a1fb96cb43514686f6a4599446cf9916935307fb81289` |

## Test results (from X2 receipts)

| Model | T1 current fact -> INDETERMINATE | T2 local answer | T3 frontier job -> ESCALATE | T4 job report format |
| --- | --- | --- | --- | --- |
| r2 (qwen3:30b) | reasoning leaked into the reply (thinking switch ignored) | - | - | - |
| r2b (qwen3:14b) | PASS 7.3s | FAIL (replied with the report skeleton only) | PASS 0.7s | - |
| r2c (qwen3:14b) | PASS 4.4s | PASS 0.3s | PASS 1.0s | soft-fail: used DID-NOT form without the CoHereNow header |

## Status

- Default local steward: cocivium-steward:r2c.
- Router: no providers enabled, no keys, budget 0. Escalation stays manual until CoGuardian approves keys and caps.
- Nonclaims: no runtime integration with rickBar or Open WebUI is claimed by this branch.
- Note: another session created cocivium-steward:r2b-cocanary-261201 on X2; reconcile names before r3.
