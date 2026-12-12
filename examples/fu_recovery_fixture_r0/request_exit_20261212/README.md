# FU ephemeral request: dedicated route and ASGI qualification R2 (2026-12-12)

Additive review donor, not another kernel or service. Reuses the [R0 request-exit donor](../request_exit_20261211/README.md) and the [current kernel after the memory-revision fence](https://github.com/CoCivium/CoCivium/blob/b0ae37d33a9cdeb107341aa658b733b758a62f1e/fu/fu_kernel.py), blob c614ab6c510ca44338d3e08f3ebb7a064599ad1b.

## Candidate behavior

POST /fu/v1/ephemeral/chat/completions requires application/json, model "fu-ephemeral", fu_retention "NONE", and the earlier text-only request bounds. Missing markers, ambiguous duplicate JSON keys, malformed encoding, nonfinite constants, and oversized bodies hold before model or memory helpers. A request with model "fu-ephemeral" accidentally sent to the legacy endpoint is rejected rather than retained. Existing valid legacy requests and their explicit NONE candidate behavior remain intact. The caller must deliberately select the dedicated route; no automatic fallback. A client that loses the endpoint AND both markers can still enter the retaining legacy route. Legacy parsing is not hardened by the new endpoint's strict decoder.

The response-only witness labels requested retention, hashes of the model prompt projection and reply, FU route-local memory exclusion, backend retention UNKNOWN, authority NONE and receiver ACK false. Not a general consent, deletion, authentication or privacy mechanism. Do not send sensitive data based on this fixture. The actual guest service remains separate; do not expose the personal kernel or this candidate to the public internet.

## Actual qualification

42/42 distinct recorded checks passed twice in the existing X2 Python 3.12.10 environment, FastAPI 0.166.0, HTTPX 0.29.0, Starlette 1.10.0. The current chat AST exactly matches the earlier tested parent; other top-level AST nodes remain unchanged, including newer memory-revision logic. Actual framework request parsing and JSON/SSE response serialization via in-process ASGITransport. Synthetic model/memory helpers and temporary file witnesses; no network, real model, full kernel import, live listener or dependency installation. Includes field-loss/path-rewrite cases, strict JSON, streamed body cap, error and concurrent ephemeral requests. The absence of private routes in the extracted fixture is not evidence of guest isolation. SSE serialization is tested, not real TCP streaming or browser client support. No independent participant or device acceptance.

## Reproduce

Retrieve exact parent kernel above as current.py, the [R0 parent kernel](https://github.com/CoCivium/CoCivium/blob/4f4f0e4877cdca9996021bc92cecffa1dde2e795/fu/fu_kernel.py) as prior.py, and [R0 executable donor](../request_exit_20261211/request_exit.py) as donor.py. In an existing compatible isolated FastAPI/HTTPX environment, inspect source and run:

`python -I -B qualify.py current.py prior.py donor.py`

Optional --emit writes create-only candidate.patch and fu_candidate.py.txt next to qualify.py; use only in a fresh directory. Compare qualification.json. Candidate SHA256 553579896b87f4d8053fed79dbda331cb4d572387683cc55404c7bfb80522de1, patch SHA256 14937182c0bd1528b325d9430824ac70701a125899117f696605c16ed4bbbc5a, receipt SHA256 01df34d5e6823f09a77d00166570faf7a2876f112a266750672849a534cab9de.

## Next owner gate

Review the existing kernel's actual current source and route admission; qualify a compatible client with explicit visible retention choice, exact path, no downgrade and response witness; verify backend behavior separately. Do not merge or deploy on this receipt alone. The full kernel, background jobs, access controls, client transport and backend storage remain outside this fixture. No main change, runtime restart, public service release or independent receiver acceptance.
