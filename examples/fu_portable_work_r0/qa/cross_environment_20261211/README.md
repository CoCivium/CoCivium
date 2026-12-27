# FU / Ficus Unbound | separate-environment Chromium QA (2026-12-11)

**Status:** PUBLIC_REVIEW_CANDIDATE / SCOPED_BROWSER_PASS. This is QA of an offline work-envelope prototype, **not** an independent FU IA, production deployment, autonomous receiver pickup, or human accessibility acceptance.

## Exact source and readproof

- Application: [`../../index.html`](../../index.html), Git blob SHA-1 `fda2fdf4fed5d9773d3bb8b23f0d80ee85c38dc4` (16,219 UTF-8 bytes).
- The source was fetched from the public candidate branch into the authorized X2 evidence area, compressed, transmitted into a **separate cloud Linux container**, decompressed, and independently verified by recalculating Git's `SHA1("blob " + byte_length + NUL + file_bytes)`. **Exact match.**
- Browser: headless Chromium **144.0.7559.96** on Linux, with **two new browser contexts**. Chromium's administrator policy blocked direct `file://` navigation, so the exact verified source was loaded using Playwright `page.set_content()`. This checks the actual HTML/JS and control behavior but is **not** a successful standalone-file navigation test on that machine. No external requests were observed.
- [Reproducible test source](FU_CrossHost_Chromium_QA_R1_20261211.py): Git blob `7888f9aa98f17a04dae5f1d599514650a4c9239c`; SHA-256 `2fef8f9571da63b38cc849d726988da25f40146dee49bda518b1f1884ba96dde`.
- [Passing R1 receipt](FU_CrossHost_Chromium_Receipt_R1_20261211.json): Git blob `1ef71273322ac46dea120026699311fdd0e22ce9`; SHA-256 `f87b0096e4275ded456b9f9daccf4927f4d4a701365d1de3243c82284ab4a622`.
- [Failed R0 receipt](FU_CrossHost_Chromium_Failed_R0_20261211.json): Git blob `f4d97ffc936d14d7d01939d08673d8653e9ded47`; SHA-256 `4d22779d97860a1a0b4410a263cc0e620d39dc000170265781ace9ba6760b6db`.

## Observed acceptance

**R1: 55/55 PASS.** Tests exercised two browser contexts, exact authored work and WorkID export/import, original-import byte preservation, user edit and re-export without identity loss, UTF-8/Unicode and whitespace, local clearing, authority NONE/consent false/ACK false, and fail-closed rejection of altered ACK/consent/authority/execution, extra or prototype-like properties, duplicate JSON property, nested values, wrong schema, malformed JSON, invalid UTF-8, oversized file, invalid timestamp, unqualified WorkID, and blank required field. HTML payloads remained literal text, with no image element introduced.

**R0: 52/55 HOLD**, intentionally preserved. The initial test incorrectly used a literal `\\ud800` escape instead of an actual lone-surrogate test value, and its duplicate-key fixture accidentally reimported valid minified JSON. A third non-clobber check failed because of that falsely admitted fixture. R1 fixes the fixtures; these were harness errors, not independently established product vulnerabilities. R0 also incorrectly labelled its run as `LOCAL_FILE`; both tests used `set_content` after the browser's administrator policy blocked `file://`.

**Additional automated keyboard smoke: 10/10 PASS**, local test receipt and screenshot retained separately: document language, status-announcement semantics, five field labels, named file import, disabled original-import export before admission, keyboard focus order across name/goal/context/source/next/Prepare/Example/Export/Import/Clear/output, narrow 390px viewport without horizontal scrolling. This is **not** screen-reader use by a person.

## Reproduction and limits

Run the R1 Python source with Playwright and Chromium against the **pinned** HTML bytes; the source checks the exact Git blob before interacting. The R1 receipt shows each check and failure list. Do not claim continued validity after a source hash change without rerun.

**Not proven:** two user-controlled physical devices, independent receiver-origin autonomous pickup, network-level packet capture, human usability or screen-reader accessibility, real model/agent action, independent provider replication, rights review, remote copy deletion, CoEx, canon, merge, or public deployment.

**Next elected proof:** user-independent recovery on an authorized *second physical host* with exact readproof and accessibility/first-use critique, followed by controlled receiver-origin WorkID acceptance under the existing CoGuardian/source/consent gate. Do not auto-create a new receiver.

**Rail:** `GITHUB_SOURCE_PIN_NE_RUNTIME` | `LINUX_CONTAINER_NE_VERIFIED_SECOND_PHYSICAL_HOST` | `HEADLESS_55_PASS_NE_HUMAN_UX_PASS` | `READPROOF_NE_PICKUP`.
