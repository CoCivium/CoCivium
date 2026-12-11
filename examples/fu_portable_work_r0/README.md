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
- The prototype has not been demonstrated through a separate independently verified failure domain. It is **not CoFU runtime**, CoBar admission, autonomous evolution, a global federation, or an invitation to share confidential information.
- “Free to start” is a design target. No unlimited hosting/compute/energy commitment or special legal/publication rights are implied. Check the repository's governing license rather than assuming license terms from this page.

## Future acceptance work
- Verify export/import against the [public handoff schema](../../ai/handoffs/fu-ficus-unbound-r0.json) and the [product acceptance gates](../../docs/Product/FU_FICUS_UNBOUND_R0_20261210.md) in **two independent offline browser contexts**.
- Add versioned schema and property-based negative cases; preserve error samples and browser-version receipts. Test keyboard/screen-reader first use and track actual human time/attention.
- Only after independent source and receiver-origin proof should the existing owner consider integrating optional local/open model routing, CoGuardian consent, checkpoints, work election, cross-device federation, or full CoUX.
- Never silently auto-upgrade the envelope to an executor. Amend via a new version and explicit owner review.

**A successor session or AI:** Read the exact public branch source and compare source blob/commit IDs before commenting. If you cannot load a browser, report \`UX_TEST_NOT_RUN\`. A GitHub file being present is not proof of a worker's ACK.

**Nonclaims:** \`SINGLE_PROVIDER_GITHUB_NE_FEDERATION\` | \`LOCAL_CLEAR_NE_GLOBAL_ERASURE\` | \`BROWSER_ONLY_NE_AGENTIC_IA\` | \`PUBLIC_CANDIDATE_NE_PRODUCT_RELEASE\`.

## Current review delta: exact exit and import ordering

The [exit-closure composition](qa/EXIT_CLOSURE_R0.md) adds exact unchanged-import export, an explicit original-import copy, strict shared reader validation and late-import fencing. Recorded 36/36 synthetic browser/cold-reader checks. This extends the existing field-fidelity repair. Prior R3/R4 receipts remain historical. Draft review only; independent host and human acceptance remain open.
