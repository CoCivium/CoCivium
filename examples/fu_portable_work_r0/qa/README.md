# FU Portable Work R0 | Offline Browser Evidence

**Candidate review artifact.** This folder contains a repeatable Windows Edge headless QA harness and its original output. It does not grant installation or model execution authority.

## Observed result

- 2026-12-10, X2 Node v24.14.1 and a locally installed Microsoft Edge, with **two independent temporary headless browser profiles on the same host**.
- [FU-BrowserCanaryR3.cjs](FU-BrowserCanaryR3.cjs) opens a local copy of `../index.html` in two separate contexts, invokes existing page controls, and writes [FU_BROWSER_CANARY_R3.json](FU_BROWSER_CANARY_R3.json).
- **14/14 checks passed:** source-only example and draft projection; explicit no-ACK; JSON Blob export; authored work name; clearing fields; no external resource requests observed; importing into second profile; preserving work ID/goal; rejecting forged ACK, extra field, oversized value; not clobbering the existing draft after a forged import.
- **Failed predecessors preserved locally:** initial harness was not invoked (`PENDING`), then R1 passed 13/14 and R2 14/15 because an asynchronous import completed after the harness read stale status text. R3 waits for each import response to settle. Those earlier attempts do not justify counting extra successes.
- The receipt is based on two independent profile processes **on the same X2 host**. It is not a test against different physical machines, human screen-reader adoption, a network failure, hostile browser extensions, or a deployed IA.

## Reproduce locally

1. Have Node 24+ and Microsoft Edge on Windows. Save this repository's FU `index.html` and QA script in their relative locations.
2. From this folder run `node FU-BrowserCanaryR3.cjs`. The script uses the installed Windows Edge path and temporary private browser profiles.
3. Check the printed checks and JSON receipt. The harness creates only temporary local files and a QA receipt in the demo's containing directory. It should not touch the user's normal browser profile or accounts.
4. Do not auto-merge this source or claim federation without a second failure domain, independent receiver-origin readproof, and human-facing usability/accessibility testing.

## Safety boundaries

The application itself is **zero-network browser code** with only explicit, human-initiated export/import/clear. The test harness launches a local browser and checks observed resource entries and requests; it is not a guarantee against all possible network effects. Future revisions should incorporate external network instrumentation, screen-reader testing, robust third-party controls and independent privacy/security review.

**State:** PUBLIC_REVIEW_TESTED_ON_ONE_HOST. **Not:** product release, trained IA, CoEx, independent recipient adoption, global erasure, runtime federation, or cryptographic signed work.
