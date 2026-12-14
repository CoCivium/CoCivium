# FU / Ficus Unbound: portable-work first-use R0

**Public research prototype. Browser-only, static, no IA/model execution.**

Open [index.html](index.html) in a modern desktop/mobile browser after saving it, ideally with network disabled. No installation, server, account or login is required. A reviewer should test this from a downloaded local copy, not assume a GitHub source view executes HTML.

## What to try
1. Click **Try an example**, then **Prepare portable work**. Observe a draft with **authority NONE**, **consent FALSE**, **ACK FALSE** and **NOT EXECUTED**.
2. Click **Export readable JSON**. The page requests a local download named \`fu-portable-work-r0.json\`. It does not claim that downloads succeed without checking the browser.
3. Click **Clear this local view**. The work fields and projection clear. This is not a remote deletion.
4. Import the JSON in the same or a second offline browser. Verify authored fields, work ID and timestamps survive. Verify that no execution state or receiver ACK appears.
5. Adversarial test: modify the JSON to add \`"receiver_ack":true\` or \`"authority":"EXECUTE"\`, change schema, add an unknown property, remove a required property, or make a field exceed its limit. **Every altered record must be rejected** without replacing the existing local draft.
6. Test keyboard navigation, narrow viewport, no script network activity, closing/reopening without local persistence, and reduced-motion settings.

## Claims and boundaries

- All data exists only in page memory until the reviewer deliberately exports. No localStorage, service worker, cookies, analytics, iframe, external font, remote model, network fetch or external JavaScript.
- Importing untrusted data does **not** grant authority or run instructions. User text is rendered only via \`textContent\`.
- The exported JSON is readable and versioned. It is **not signed or cryptographically attested**; its locally generated WorkID is not a security credential. No source or receiver identity is implied by its existence.
- Clear erases current *in-page* memory and fields, but cannot attest to browser caches, operating-system copies, downloads, remote servers, or another user's device.
- The exact static hosting derivative has been qualified in X2 and an independent Linux CI host (see current review delta below). Separate-site live operation and independent human acceptance remain unproven. It is **not CoFU runtime**, CoBar admission, autonomous evolution, a global federation, or an invitation to share confidential information.
- “Free to start” is a design target. No unlimited hosting/compute/energy commitment or special legal/publication rights are implied. Check the repository's governing license rather than assuming license terms from this page.

## Future acceptance work
- Verify export/import against the [public handoff schema](../../ai/handoffs/fu-ficus-unbound-r0.json) and the [product acceptance gates](../../docs/Product/FU_FICUS_UNBOUND_R0_20261210.md) in **two independent offline browser contexts**.
- Add versioned schema and property-based negative cases; preserve error samples and browser-version receipts. Test keyboard/screen-reader first use and track actual human time/attention.
- Only after independent source and receiver-origin proof should the existing owner consider integrating optional local/open model routing, CoGuardian consent, checkpoints, work election, cross-device federation, or full CoUX.
- Never silently auto-upgrade the envelope to an executor. Amend via a new version and explicit owner review.

**A successor session or AI:** Read the exact public branch source and compare source blob/commit IDs before commenting. If you cannot load a browser, report \`UX_TEST_NOT_RUN\`. A GitHub file being present is not proof of a worker's ACK.

**Nonclaims:** \`SINGLE_PROVIDER_GITHUB_NE_FEDERATION\` | \`LOCAL_CLEAR_NE_GLOBAL_ERASURE\` | \`BROWSER_ONLY_NE_AGENTIC_IA\` | \`PUBLIC_CANDIDATE_NE_PRODUCT_RELEASE\`.

## Current review delta: exact exit and import ordering

The [exit-closure composition](qa/EXIT_CLOSURE_R0.md) adds exact unchanged-import export, an explicit original-import copy, strict shared reader validation and late-import fencing. Recorded 36/36 synthetic browser/cold-reader checks. This extends the existing field-fidelity repair. Prior R3/R4 receipts remain historical. Historical scope of this earlier receipt: draft review only. Subsequent independent-host qualification is recorded below; human acceptance remains open.

## Public-source integration review map (2026-12-12)

The static first-use page above is still a browser-only prototype. This draft now also contains executable research adapters and qualification harnesses for the existing local-first FU kernel. These are separate proof scopes, not a second resident service or an implemented combined runtime. See [public-first policy #566](https://github.com/CoCivium/CoCivium/pull/566), the [incumbent kernel](../../fu/README.md), and [integration owner #541](https://github.com/CoCivium/CoCivium/issues/541).

| Review surface | Recorded result and scope |
| --- | --- |
| [Public work view](work_view.py), [front door](work_frontdoor.py), [bootstrap](public_work_bootstrap.py) | 17/17 isolated HTTP checks; public-only projection, no inherited authority. |
| [Exact public fixture](work.json), [cold reader](cold_reader.py) | Fixture source restored to the public draft; exact identities and public-only reproduction recorded in [#544](https://github.com/CoCivium/CoCivium/pull/544#issuecomment-7656841196). |
| [Selective import](selective_import.py) | 28/28 synthetic/public-source preview checks; caller-supplied consent and identity are not authentication, storage, sharing or revocation. |
| [Startup transition harness](qa/public_startup_transition_r0.py) and [receipt](qa/public-startup-transition-8efb9694bbf216c4.json) | 46/46 recorded predicates; four disposable loopback child processes, exact predecessor rollback; explicit startup hook, not production main or heartbeat. |
| [Lifecycle gate reference](lifecycle_gate_r0.py) and [receipt](qa/drain-reference-a69ad8baf26a0440.json) | 26/26 recorded predicates; demonstrates loss of unfinished fictional daemon work and cooperative drain behavior. Quiescence is not durable checkpoint or successor authority. |

### Reproduce without touching an incumbent service

Use a disposable checkout of this draft and an isolated Python environment with the kernel's documented dependencies (Python 3.12, fastapi, uvicorn, httpx, numpy). Review code before execution. The following two reference harnesses retrieve exact public commit-pinned inputs over HTTPS; do not run the production kernel main, heartbeat, personal-memory import or start a second resident service.

```sh
python -I -B examples/fu_portable_work_r0/qa/public_startup_transition_r0.py
python -I -B examples/fu_portable_work_r0/lifecycle_gate_r0.py
```

These commands are intended for a checkout root with network access to public GitHub raw files. They use temporary test inputs; their historical receipts are from the same Windows host, not independently verified failure domains. Preserve fresh output, source pins, environment and errors. Do not treat the counts as additive unique product requirements. For the 17/28-check pair, follow the pinned flattened-directory instructions in [the public reproduction receipt](https://github.com/CoCivium/CoCivium/pull/544#issuecomment-7656841196).

### Next acceptance boundary

Review convergence of the adapters with the incumbent, durable job-level checkpoint/failure propagation, admission closure, controlled launch/stop ownership, independently verified recovery, and a useful first task with a consenting human. Keep the existing exit/correction and personal-state privacy gates. The public draft, source tests, and recorded receipts do not establish live deployment, merge, canon, independent host acceptance, or subjective aliveness. No live integration is authorized by this README.

## Latest review delta: independent host, portable work continuation, release review

- [Static guest hosting candidate](https://github.com/CoCivium/CoAcademy/pull/18), exact page revision 09ec8e1e6061b4e3d36bca56dba90fd8740d1bcb, is ready for review (not merged or deployed). Existing site files unchanged; three additive files under docs/fu.
- [Independent browser receipt](qa/static-guest-linux-49027464051.json): 19/19 actual Chromium checks on Linux, exact public X2-origin work bytes retained across two cold contexts; no authority, ACK, model execution or page-data upload. The test covered a temporary loopback page, not served HTTPS or human acceptance.
- [Same CI run](https://github.com/CoCivium/CoCivium/actions/runs/49027464051): 37/37 dynamic guest HTTP checks and 16/16 scoped public CoMystery source-review checks also matched. Counts overlap other historical receipts; do not sum as distinct product capabilities.
- [Scoped checkpoint reference](checkpoint_reference_r0.py), [provider recovery reference](qa/provider_recovery_reference_r0.py): isolated reference tests, not incumbent lifecycle or durable writer-lease integration.
- [Portable work result](qa/comystery-source-review-linux-49019910569.json) and [subsequent CoTermForge continuation](qa/comystery-continuation-cotermforge-r0.json): source-review progress is retained separately from the unchanged original work envelope. The latter record contains connector-derived source review and a prepared next instruction, not independently executed semantic adjudication or CoLex acceptance.
- [Guest service](guest_service_r0.py): public-only read-only profile, separate from the incumbent private FU. Capability declaration is not federation or model access.

The immediate release gate for the static guest remains the hosting owner's scoped decision, followed by actual HTTPS/served-byte/interaction readback and rollback qualification. Do not make that bounded release contingent on unrelated private kernel repairs or foundational research. General autonomous work admission, durable checkpointing, live multi-provider operation and independent human experience remain separate open gates.
