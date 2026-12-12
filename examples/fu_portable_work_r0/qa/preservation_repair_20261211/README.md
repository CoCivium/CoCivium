# FU first-use preservation repair | public review evidence

**Date:** December 11, 2026. **State:** candidate branch changed, not merged, deployed, adopted or certified.

## Why this repair exists

[PR #544's actual browser challenge](https://github.com/CoCivium/CoCivium/pull/544#issuecomment-7627756554) showed that using **Try an example** or importing an older same-WorkID file could discard an unsaved correction without a review choice. A synthetic millisecond clock transition also rejected fresh first-use creation. These are bounded observed product risks, not claims of exploitation or typical-user prevalence.

The exact [tested patch](repair.patch) was reconstructed and independently re-applied to Git blob `fda2fdf4fed5d9773d3bb8b23f0d80ee85c38dc4`. The resulting [FU source](../../index.html) matches Git blob **`b7c41c132db55f2d045a63286fd6633ea13c2cbd`**, SHA-256 **`ae43be4280f5417450289c73f5fef69e7102c79cafdde20faf8d6e6833780c3a`**. The corresponding source change is in the same **unmerged** review PR.

## What changed

- Replacing populated work now presents **Keep current work** (keyboard focus default) or an explicit **Replace work** choice.
- Revisions with the same WorkID but earlier/conflicting timestamps need deliberate review. Timestamps are not treated as proof of truth.
- A different edit or an explicit Clear cancels a pending replacement. Existing original-byte export survives a Keep choice.
- An example load deliberately chosen by the user resets the stale summary; an edited draft is visibly distinguished from the prior prepared projection.
- Fresh first creation samples the clock once, avoiding the two-clock millisecond-boundary refusal.
- Nothing adds network storage, a login, real-world execution authority, a model call, an additional receiver or a new scheduler.

## Tests

- **30/30 preservation and revision checks** passed in headless Linux Chromium 144.0.7559.96 using synthetic import/download, keyboard Keep, injected delayed read and clock transition. Independent re-execution used a locally reconstructed harness; [`qa.py`](qa.py) is a reproducible in-repository adaptation of the existing PR reviewer harness and is **not asserted byte-identical** to that local test script.
- **55/55 portability and hostile-import regression checks** passed against the new source, including Unicode, exact imported bytes, forged authority/ACK, malformed input, inert markup and edited re-export. [`qa_legacy_regression.py`](qa_legacy_regression.py) is **byte-identical to the separately executed relative-path-adjusted script**.
- Combined **85/85** is a sum of two overlapping automated test families, **not** 85 independent users, trials, machines or model evaluations.
- [Public structured receipt](FU_REPAIR_BROWSER_RECEIPT_R1.json) names exact source/patch hashes, execution boundaries, tested script hashes, and blocked acceptance transitions.
- Earlier 55/55 on the pre-repair `fda2...` source remains historical. Do not cite it alone as acceptance for `b7c4...`.

To rerun from a checkout, use Python 3 with installed Playwright and Chromium; run `python examples/fu_portable_work_r0/qa/preservation_repair_20261211/qa.py` and `python examples/fu_portable_work_r0/qa/preservation_repair_20261211/qa_legacy_regression.py`. The scripts resolve `../../index.html` from this directory, and the 30-check script pins the repaired source's SHA-256. A fresh headless result remains a test receipt, not a human acceptance.


### Independent operating-system smoke

On an authorized user-controlled Windows X2 device, the exact B7C4 HTML was source-pinned and a temporary Microsoft Edge headless **file:// QA fixture** ran **20/20** checks. It covered the same Keep/Replace/no-ACK behavior, conflicting imports and local clearing in a different browser/OS from the cloud Linux tests. See [source](X2_WindowsEdge_FileOriginR0.cjs) and [receiver-produced local test receipt](X2_WINDOWS_EDGE_RECEIPT_R0.json). This is a tester-origin QA file, **not** a WorkID receiver ACK. The fixture adds test code to the HTML and runs in a disposable profile; it does not prove unmodified `index.html` navigation, two user-controlled physical hosts, human accessibility or live product adoption. Do not treat the 30+55+20 overlapping checks as independent users or certification.

## Honest limitations and next election

These are **same-cloud-environment** browser tests using `page.set_content` after file-URL restrictions in that sandbox. They do not prove first-use quality for a human, screen-reader navigation, an authorized second physical host, independent receiver ACK, deletion from exported/remote copies, security against all hostile clients, CoEx, canon or a product release.

**Next elected proof:** Test keyboard/screen-reader first use and export/reimport on an independently controlled physical device. Keep no-receiver-authority default. A future automatic work executor still requires an elected existing receiver, actual consent, Stop/revoke, and receiver-origin exact-object readproof.

**Rail:** `REVIEW_BRANCH_NE_RELEASE` | `USER_EDIT_PRESERVATION_NE_REMOTE_BACKUP` | `AUTOMATED_TEST_NE_HUMAN_UX_ACCEPTANCE` | `NO_COEX_OR_RUNTIME_INFERENCE`.
