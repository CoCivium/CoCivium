# FU r1 — request-local memory-free candidate (2026-12-11)

Review donor for the existing FU kernel, not a second server, product or deployment. Parent: [merged FU r1 kernel](https://github.com/CoCivium/CoCivium/blob/4f4f0e4877cdca9996021bc92cecffa1dde2e795/fu/fu_kernel.py), Git blob 155bed53bf3f82bf547bc1a1d58ef55060e6eca4.

## Proposed behavior

An explicitly supplied top-level `"fu_retention": "NONE"` selects one request with no inherited FU memory, conversation log, persistent reply receipt or background learner. This route still sends the supplied text to the configured inference backend, whose retention is **UNKNOWN**. The caller receives a response-only receipt with prompt-projection and response SHA-256 digests, authority NONE and receiver ACK false. Neither the receipt nor the mode is a guarantee of system-wide privacy, authenticated observation or secure deletion. Legacy clients omitting the field retain incumbent behavior, including persistence and learning. Invalid modes return 400 rather than silently falling through. Strictly scoped text-only input: 1–12 user/assistant messages, last message a nonempty user message, 16,000 UTF-8 content bytes maximum. Explicit NONE is an opt-in to this candidate behavior, not a general consent system.

## Actual qualification

30/30 predicates passed on Windows Python 3.14.4 with exact reviewed source, executing the original and patched chat functions in a synthetic request/response harness with stubbed memory and model helpers. Normal and optimized Python report bytes matched. Other top-level AST nodes are unchanged. Both JSON and streaming response paths, error paths, invalid modes and no-memory call boundaries checked. No real inference, live server, network, persistent user memory, independent host or human acceptance. FastAPI/httpx/NumPy were absent from the checked interpreter; no dependencies were installed and no framework-level request test was run.

## Reproduce

Retrieve the exact parent file linked above and save as fu_kernel.py in a disposable directory. Run `python -I -B request_exit.py fu_kernel.py` (or pass its path). Optional `--emit` writes a create-only patch beside the test script; do not use it where the patch already exists. Inspect code first. The harness is not a sandbox for arbitrary Python. Compare [qualification.json](qualification.json). Candidate diff: [request_exit.patch](request_exit.patch). Patch SHA-256 3fec383fa189c4eca3c8e0af4c1ee1f3e677ec44e86b2c491b728a7be8317217; receipt SHA-256 9fb24c7a6f6b712a0c3679fb40a3da972c2055aeb80cb73510a26531b6fc6cfd.

## Owner gate

Review against the incumbent API contract; exercise real FastAPI JSON and SSE handling, client preservation of custom fields, backend routing/retention, and explicit UI selection. Do not infer privacy from a missing FU disk write. Future retention defaults and revocation require explicit owner/participant design review; this candidate does not change existing memory, correct existing stored facts, or solve concurrent writer/receipt-chain issues. Reuse the existing kernel and review donors. No main modification, new task, release, canon or runtime acceptance.
