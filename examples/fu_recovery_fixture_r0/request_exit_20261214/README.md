# FU memory-free client convergence | merged-source rebind (2026-12-14)

Review donor for the existing FU owner, not another service. Preserve [merged PR568](https://github.com/CoCivium/CoCivium/pull/568), [R2 API and CLI](../request_exit_20261212/README.md), and [R3 browser](../request_exit_20261212/browser_client/README.md). Main and running services are not changed by this contribution.

## Exact current-source rebind
Parent main commit 195245a8767d6742664cad2bff95a2f80f612e08, kernel blob 3dfc9197d39f05a1968bc485bb40a6c62f9ea25e, SHA256 4469f293de72cc0a2eb02f7a9a4fa2c33f4a8f5c1e215d85dc2d21dfaf18883f. Reuses the existing R2 composition after verifying the chat AST and prior donor bytes. 45/45 checks: earlier ASGI test suite plus explicit AST preservation of the merged public-work hook, main guard and learning-revision fence. This does not execute the startup hook or qualify whole-app access, backend retention or independent deployment. Candidate SHA256 d5be27c5a36683504bc93fd7c6b05e93a170134b2850e4a5890844129c180141; rebind receipt SHA256 9a00cdc02c04a1d3797eee1eae13761129023437fb575ba9cea2c7a225edc382.

## Browser refinement
Same personal-loopback, explicit per-request selection and dedicated endpoint. The bounded structural JSON parser rejects duplicate decoded keys at all object levels, invalid encodings/BOM, nonfinite parsed numbers and excessive nesting. Strict media type, single completion and nonblank model identity checked. Local wait limit 60 seconds, no automatic retry or downgrade. Cancellation does not prove cancellation of server execution. This narrows the parser difference with the peer CLI; it does not assert identical general-purpose parser behavior or authenticate the server. Receipt digest consistency remains distinct from a unique attempt identity and backend retention.

64/64 checks, 25 actual browser HTTP requests, 21 synthetic model-helper calls, zero legacy requests, zero fixture memory files, zero observed external page requests. Edge and Firefox, same X2 host, disposable profiles, loopback TCP with extracted candidate routes. Real browser timer callback tested by accelerating only its 60-second delay; not a measured full 60-second wait. Exact browser qualification SHA256 650b8a3c1a6871bb9362d5935a25c97e1c37642be80c0573f5e33fcdd9426ff4.

## Reproduce
Retrieve the current kernel at the pinned parent above and the R0 parent kernel at 4f4f0e4877cdca9996021bc92cecffa1dde2e795. Use [R0 donor](../request_exit_20261211/request_exit.py) and [R2 directory](../request_exit_20261212/) with exact qualify.py and qualification.json. In an existing isolated compatible Python/FastAPI/HTTPX environment, run:
```
python -I -B rebind.py CURRENT_KERNEL R0_PARENT R0_DONOR R2_DIR FRESH_REBOUND_OUTPUT_DIR
```
The output contains the composed source, patch, prior test source and receipt. Compare the published exact receipt. To run the browser fixture, copy the three browser source files into a fresh directory (output receipt is create-only). Use existing Uvicorn, Node, Puppeteer, Edge and Firefox; set FU_EDGE_EXE and FU_FIREFOX_EXE, optionally FU_NODE and FU_PUPPETEER, and run:
```
python -I -B qualify_client.py FRESH_REBOUND_OUTPUT_DIR
```
Inspect source before running. Fixture starts/stops its own disposable loopback listener. No real model, private data or personal service.

## Adoption gate
Fresh X2 observation: personal FU health 200, /fu/work and /fu/work/view 404. PR568 merged source is not proof of loaded source or successful transition. Preserve existing owner's maintenance/drain/rollback sequence. Guest release remains separate. No forced restart, main edit, competing scheduler, real inference, production privacy guarantee, independent human acceptance or receiver ACK. Next: existing owner review of exact source donor, authenticated access boundary and one real scoped participant first-use observation. Do not use these fixture receipts alone to claim rollout or allow sensitive material.
