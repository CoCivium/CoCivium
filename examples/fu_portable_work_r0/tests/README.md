# FU portable-work R0: offline two-browser acceptance

**Status:** Executed automated source-bound browser test; publicly inspectable candidate, not a product release, human first-use study, cross-machine receiver acceptance, or an independent party's replication. 2026-12-10.

This test extends the existing [FU / Ficus Unbound public candidate](../README.md) without altering the prototype HTML or authority model.

## Exact source and evidence

- Product source: examples/fu_portable_work_r0/index.html, Git blob 43509b80c4bad08814352ba30b20b4c99dcbb07c, originally from commit f84586aad8b92e3688bf96ec3a316b58cac029a0.
- Exact HTML source SHA-256 observed on X2: c7ef28b5019dd8f571b4db7d4adb51c929b68651fd3b3feeaefe6082c8ae8aae.
- Test: [firstuse_two_edge_contexts_r0.cjs](firstuse_two_edge_contexts_r0.cjs).
- Execution receipt: [receipt_two_edge_contexts_r0.json](receipt_two_edge_contexts_r0.json), source X2 SHA-256 d2aaa041391d2b76539d043dd7f0d49cac79dcc68082016dc740585189638bfb.

**Observed bounded result:** 31/31 automated checks PASS, including 10/10 deliberately invalid imports. Two distinct Edge 157.0.4341.60 headless processes, isolated browser profiles, offline mode, no observed application-page HTTP(S) requests. A 390 CSS-pixel viewport had no horizontal overflow.

Browser A prepared a fictional authority-free work draft, downloaded JSON, cleared the local view, and browser B imported that JSON. WorkID, user-authored fields, zero execution authority and false ACK survived. Browser B exported and browser A re-imported. Invalid imports were rejected without overwriting the valid work. Reload erased in-page state; downloaded JSON remained separate from local clearing.

## Reproduce

Requirements: Node.js, an already-installed Puppeteer module, and a compatible Chromium/Edge binary. No account, API key, remote model or test service. Installing those prerequisites, if needed, is outside the offline-execution claim.

Windows PowerShell example, from repository root:

    $env:FU_PUPPETEER_MODULE_PATH = 'C:\path\to\node_modules\puppeteer'
    $env:FU_EDGE_EXECUTABLE = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
    node examples/fu_portable_work_r0/tests/firstuse_two_edge_contexts_r0.cjs examples/fu_portable_work_r0/index.html fu_firstuse_receipt.json

The script refuses a changed source blob, records success or failure in a new receipt using exclusive creation, and uses separate disposable browser profiles. Temporary test data is cleaned only after PASS; on failure it remains locally available for debugging.

Browser automation is not a human-accessibility study. Other browsers, operating systems, security settings and download APIs may differ. The Edge executable can be overridden; existing installation paths are not part of FU's portable schema.

## Remaining gates

1. Truly independent reviewer execution with exact source and output hashes.
2. Cross-machine failure-domain recovery and receiver-origin exact-object proof, including authorization and revocation.
3. Real user first-use, screen-reader and keyboard testing, and human-attention comparison against plain notes or an ordinary assistant.
4. Actual consent, conflict, model/provider replacement and resource/funding viability.

**Nonclaims:** No trained IA, federation, remote erasure, authenticated ACK, production runtime, human acceptance, merge, canon or CoEx. Public GitHub review source is not a deployed product.

This branch is submitted for review by the incumbent FU owner, not designated a competing FU product head.
