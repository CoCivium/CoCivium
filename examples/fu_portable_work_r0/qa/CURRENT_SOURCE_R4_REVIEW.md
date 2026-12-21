# FU portable-work R4 browser QA | source-pinned review

**Date:** 2026-12-10 (UTC)  
**State:** PUBLIC_REVIEW_CANDIDATE__SCOPED_BROWSER_PASS__NO_HUMAN_UX_ACCEPTANCE

## Source and bounded environment

- App: [`../index.html`](../index.html), Git blob **`0a7cb689b1382307608b54680a1b5f2ddbac85af`** on the FU candidate branch at this verification.
- Test source: [FU-BrowserCanaryR4.cjs](FU-BrowserCanaryR4.cjs), Git blob **`40583472c90dafac5cebcd22a56c2d13aed3fdb3`**.
- Test receipt: [FU_BROWSER_CANARY_R4.json](FU_BROWSER_CANARY_R4.json), Git blob **`082172d87fb108ebccfb8b6e3559206d67d4478a`**.
- Node.js on X2, two temporary, separate headless Microsoft Edge browser profiles. Existing user Edge profiles were not used. No model inference, network fetch, external sends, installed workers, live CoBar edits or new schedulers. Remote resource entries and `fetch` invocation were checked for each profile; this does not prove zero packets at OS level.
- The tested app content was freshly fetched from this GitHub review branch into a dedicated append-only X2 QA directory and compared with the connector-fetched source (normalized UTF-8 text); it is not the older R3-tested app blob.

## Observed result: 27/27 PASS

Profile **A**: 9 checks including example work, no ACK, export format, attribution, exact Unicode/space/newline preservation in goal, multi-line source, constraints with leading/trailing spaces, local clear, and no observed remote requests.

Profile **B**: 18 checks including import preserving WorkID and goal, multi-line source, exact re-export of all five user-authored fields, refusal of forged ACK, consent and execution flags, malformed JSON, extra/proto-like fields, oversized values and 16 KB limit, preserving the working draft after a rejected import, inert rendering of literal hostile markup (no image element), and no observed remote requests.

**Earlier result:** R3's 14/14 on the prior source blob `43509b80c4bad08814352ba30b20b4c99dcbb07c` remains historically valid for that older source. R3 was independently replayed on the current `0a7...` source and also returned 14/14, but R4 adds text fidelity and negative cases. Do not add R3 and R4 as though they were independent product releases.

## Limits and next deed

- Both profiles shared **one physical X2 host and one failure domain**. Not independent-device or provider-loss proof.
- Headless QA is **not** human first-use, screen-reader, keyboard-accessibility, security penetration, privacy audit, automated work execution, or model quality proof.
- The user-provided data was synthetic. A portable WorkID is not a cryptographic identity or authority token.
- Tests exercise export/import and in-page clearing; not download-success attestation on other browsers, remote deletion, or erasure from system caches.
- The separate Linux execution environment available in the session had Chromium but could not retrieve the exact current public GitHub source due to network/DNS restrictions. No Linux browser PASS is claimed.

**Elected next deed:** Obtain a *receiver-origin exact-source readproof* and run the same export/import/hostile-data sequence on an independently operated physical machine. Independently test keyboard/screen reader and explain actual storage/erase limits to a person. No new runtime, recipient or agency authority is granted by this QA.

**Rail:** `SOURCE_PIN_NE_HUMAN_UX_ACCEPTANCE` | `TWO_PROFILES_SAME_MACHINE_NE_FAILURE_DOMAIN_DIVERSITY` | `PUBLIC_PR_NE_RELEASE` | `READABLE_EXPORT_NE_REMOTE_ERASURE`.
