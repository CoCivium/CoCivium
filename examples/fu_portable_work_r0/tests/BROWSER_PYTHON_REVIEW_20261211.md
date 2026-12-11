# FU browser ↔ Python cold-reader differential review | 2026-12-11

**Public, source-bound test evidence; not a runtime, release, endorsement, third-party replication or independent-machine pickup.** This report preserves both passing and failing attempts. Do not aggregate them into an unqualified 'all green'.

## Exact source under test

- FU browser app source: `examples/fu_portable_work_r0/index.html` on candidate commit `3b2288501d98bb5951f738feabbfc347d1a01db3`, Git blob `fda2fdf4fed5d9773d3bb8b23f0d80ee85c38dc4`, actual UTF-8 SHA-256 `035a92d0d9142ebc6cb14d27a6b8d1e2b7f3c579a20dc7ee16ecae8f46479ff3`.
- Python cold-reader source: `examples/fu_portable_work_r0/cold_reader.py`, Git blob `4917be280a2fbff15a7c6058770174d0b0ed4bcd`, SHA-256 `e3b8ae770e9524b96ba1a9ee10437d82c91d82a8225b98cc197e41d08a502c82`.
- Browser/Python executable: [firstuse_browser_python_r0.cjs](firstuse_browser_python_r0.cjs), SHA-256 `cf8b76e96aa98ad7d599cf9f82b370b1843ba7cf43db36ae454980fcbcd07064`.
- Executed positive receipt: [receipt_browser_python_r0.json](receipt_browser_python_r0.json), X2 SHA-256 `c28c30ed8287cf2d9be9b089472faa4309715423b1a4c2a6bd7ba229a49b0dd8`.

## Observations from the same X2 host

| Bounded run | Exact result | Receipt SHA-256 |
|---|---|---|
| Older browser harness rebound to current source | 31/31 PASS, same two Edge processes | `57828c57f6ba924cbc7dc7c66b868bed3e47a0c59da1f9e92b73565d5bd22115` |
| First browser→Python cross-language attempt | HOLD at initial draft projection (7/8 preceding checks passed); cause unknown | `2d0da6b176cf4e7095c1a502b439b6bfebf0c57f91b2b8b28eb06255984f7b46` |
| Clean retry, same cross-language harness | 40/40 PASS with 10 invalid-import cases | `c28c30ed8287cf2d9be9b089472faa4309715423b1a4c2a6bd7ba229a49b0dd8` |
| Instrumented readiness-wait variant | HOLD on five-second projection wait, earlier 7 checks passed | `c0f0ac90ea4964ed8852d70f16c6216f878e63df4334777063cb1138901f229b` |
| Separate minimal first-screen diagnostic | 3/3 first-screen preparations PASS, on new Edge profiles | `f95ef46ce3cd2025b63675a39642b5596857f193c56e9600b0b5e67572351468` |

The failed-run receipts are retained under the X2 bounded proof root and are not made public in raw form because their exception stacks include local filesystem paths. This report preserves their outcome and exact hashes. The inconsistent startup remains **unresolved**: neither the product nor the test harness can be declared at fault solely from these runs. Owner review should reproduce in a clean environment and capture state/console output before retries.

## What passed in the 40-check cross-language execution

- Browser A downloaded fictional work JSON, cleared its local view; a second separately launched offline Edge process imported it. Browser B then exported the same work and A restored it.
- The entire exported byte sequence survived A → B unchanged on the passing run, not merely a selected subset of fields. Two Python interpreter invocations read the exported files and identified an exact semantic replay.
- WorkID, authored content, and no-authority/no-ACK state were preserved across JS and Python parsing.
- Both implementations rejected duplicate JSON properties and forged receiver acknowledgement. Browser also rejected malformed or unknown fields and exceeded size/timestamp limits without replacing the imported work.
- The observed app-page outbound HTTP(S) request count was zero. This is not a complete host-network security proof.
- No participant data, credentials, live provider calls, agent execution, service installation or external sends were involved.

## Critical source-lineage hold

The Python reader's `BROWSER_BLOB` constant remains `43509b80c4bad08814352ba30b20b4c99dcbb07c` (older HTML), while the actual browser source tested on December 11 is `fda2fdf4fed5d9773d3bb8b23f0d80ee85c38dc4`. The reader does not fetch or cryptographically authenticate that browser source; its reported `browser_blob_reference` must be treated as **historical reference, not current version attestation**. Thus the successful behavioral cross-language tests are `PASS_BEHAVIOR__HOLD_READER_SOURCE_REFERENT`.

No source mutation or repinning is proposed here: the incumbent FU product owner should decide whether the Python reader needs a supported-version list, an explicit source hash argument, or a versioned compatibility contract rather than a single stale constant.

## Reproduce, with already installed prerequisites

From the repository root on a Windows host with Node, Puppeteer, Edge and Python 3 already available:

    $env:FU_PUPPETEER_MODULE_PATH = 'C:\path\to\node_modules\puppeteer'
    $env:FU_EDGE_EXECUTABLE = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
    node examples/fu_portable_work_r0/tests/firstuse_browser_python_r0.cjs examples/fu_portable_work_r0/index.html fu_crosslang_receipt.json examples/fu_portable_work_r0/cold_reader.py

The harness **intentionally pins** the exact changed browser Git blob. A later version must be qualified as a new version, not silently accepted. The harness uses `py -3 -B`, which is Windows-specific; this is not a claim of cross-OS execution. Its output receipt is exclusive-create. On failing attempts, temporary synthetic profiles remain for local diagnosis.

## Product impact and next gate

FU can now show an independently coded Python **parser** reading the actual browser-produced envelope on the **same physical X2 host**. This improves the evidence for portable schema interpretation, not independent receiver operation. Stable fresh first-use and reproducibility, source-lineage reconciliation, human accessibility/attention and cross-failure-domain recovery remain held.

Do not infer trained IA, trusted agentic self-evolution, end-user adoption, authenticated ACK, independent third-party acceptance, operational federation, licensing adequacy, canon, CoEx or product release.

**Owner next deed:** review the intermittency and source-reference policy against this exact pin; then elect one reproducible and externally verifiable acceptance test before integration. Reuse this PR, do not start a competing FU product branch.
