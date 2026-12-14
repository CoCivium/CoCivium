# FU offline browser/Python parser parity | R0 | December 11, 2026

**Evidence class:** one-source-pinned, deterministic synthetic differential test executed on X2. **Public draft review only.** This is not proof of security, adoption, independent receiver pickup, stable first-use, accessibility, self-evolving IA or CoEx.

## Scope and exact source identity

- Browser source: `examples/fu_portable_work_r0/index.html`, Git blob `fda2fdf4fed5d9773d3bb8b23f0d80ee85c38dc4`, SHA-256 of tested bytes `035a92d0d9142ebc6cb14d27a6b8d1e2b7f3c579a20dc7ee16ecae8f46479ff3`.
- Python reader: `examples/fu_portable_work_r0/cold_reader.py`, Git blob `4917be280a2fbff15a7c6058770174d0b0ed4bcd`, tested SHA-256 `e3b8ae770e9524b96ba1a9ee10437d82c91d82a8225b98cc197e41d08a502c82`.
- Runnable harness: [parser_parity_62cases_r0.cjs](parser_parity_62cases_r0.cjs). Exact runtime output: [receipt_parser_parity_62cases_r0.json](receipt_parser_parity_62cases_r0.json), SHA-256 `f362941112e134121db07963dad5b0d1adc7c3c614def3a977b888773c2a5ddb` on X2.
- Candidate Git branch moved while other work proceeded, but at publication the browser and reader **blobs** remained these exact ones. A moving branch ref is not the proof identity.

## Measured result

| Measure | Result |
| --- | ---: |
| Source-pinned synthetic inputs | 62 |
| Inputs expected valid | 24 |
| Inputs expected invalid | 38 |
| JS/Python acceptance disagreements | 0 |
| Mismatches against expected acceptance | 0 |
| Rejected inputs that changed prior projected work | 0 |
| Observed outbound HTTP(S) application-page requests | 0 |

Both parsers agreed on a bounded selection of: valid JSON and whitespace, escaped key names and Unicode, supplementary-plane characters and UTF-16 field-length boundaries, timestamps at calendar boundaries, missing/unknown/duplicated fields, authorization/ACK/execution forgeries, invalid scalar encodings, oversize inputs and invalid JSON. The browser's UI importer was exercised via a real file input under an offline existing Microsoft Edge process; the reader was invoked as an independent Python process **on the same X2 machine**. Every input was synthetic and had an exact SHA-256 in the receipt.

## Reproduction

Prerequisites: Node, existing Puppeteer installation, Edge/Chromium, Python 3 and the pinned HTML+reader. No new model, API, cloud service, or participant data.

On Windows PowerShell from the repository root:

    $env:FU_PUPPETEER_MODULE_PATH = 'C:\path\to\node_modules\puppeteer'
    $env:FU_EDGE_EXECUTABLE = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
    node examples/fu_portable_work_r0/tests/parser_parity_62cases_r0.cjs examples/fu_portable_work_r0/index.html examples/fu_portable_work_r0/cold_reader.py fu_parity_receipt.json

The harness refuses to run if the source bytes no longer match the pinned SHA-256/Git blob, creates an output receipt exclusively, uses a disposable browser profile and explicit offline mode, and preserves the synthetic temporary inputs on HOLD for diagnosis. This script uses Windows `py -3 -B`; it is not a cross-platform execution claim.

## Required limits and unresolved gates

- **Finite-case parity, not equivalence:** these 62 synthetic cases do not prove all possible JSON inputs, file encodings, platforms or adversarial behavior. The browser and Python validators may still diverge outside this corpus.
- **Reader source reference stale:** the Python source's `BROWSER_BLOB` field still references historical blob `43509b80c4bad08814352ba30b20b4c99dcbb07c`, not current `fda2fdf4fed5d9773d3bb8b23f0d80ee85c38dc4`. Its reference remains **not a current-version attestation**, even though this test explicitly pins both actual sources.
- **Startup intermittency unresolved:** see [BROWSER_PYTHON_REVIEW_20261211.md](BROWSER_PYTHON_REVIEW_20261211.md) for two held first-use attempts, one successful full 40/40 browser→Python work round-trip and a 3/3 isolated diagnostic. The new importer parity tests do not clear the startup-stability gate.
- **Same-host proof only:** there was no independent physical receiver, authenticated identity, permission grant, third-party replication, real-human acceptance or adoption. Application-page network observation is not a comprehensive network-exfiltration guarantee.
- **No authority:** the UI's `DRAFT`, `NONE`, `consent:false`, `receiver_ack:false`, `NOT_EXECUTED` controls remain necessary. The JSON itself grants no right to execute a task.

## Owner decision

The incumbent FU owner should decide whether to make a supported-browser-blob compatibility map, replace the reader's single historical constant with verified provenance, or document the old constant as purely historical. Then qualify the UX intermittency and repeat the test on a different trusted host or browser family. Keep this candidate additive; do not overwrite FU implementation or install a duplicate scheduler.

**Lifecycle:** `PUBLIC_DRAFT_SOURCE_WITH_TEST_RECEIPT`; *not* `INTEGRATED`, `PICKED_UP` by off-host receiver, CoEx, canon, runtime or public product release.
