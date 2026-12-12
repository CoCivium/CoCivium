# FU exact-source local-file proof | Windows Edge CDP

**State:** PUBLIC DRAFT PR QA, source only. No merge, deployment, trained IA, receiver acceptance, or human accessibility approval.

## What changed in this test

Earlier X2 Windows Edge checks used a temporary HTML *fixture* containing an appended test script. That demonstrated the behavior, but did not prove the unmodified application was opened directly via `file://`.

This newer test launches Microsoft Edge with a temporary isolated profile and navigates to the **actual unchanged `index.html`** on disk. It drives existing buttons and fields through an external Chrome DevTools Protocol (CDP) connection. **No script is inserted into the app source**; browser-side actions are test controls, not human actions.

The original source is pinned to Git blob SHA-1 **`b7c41c132db55f2d045a63286fd6633ea13c2cbd`**. The executed script independently checks the blob before launching Edge, and the browser verifies its actual `file://` location.

## Observed outcome

**24/24 checks PASS**, X2 Windows 11, locally installed Microsoft Edge, temporary browser profile, source bytes unchanged. The following are tested: direct file URL, unmodified inline script count, basic page controls, clean first example, prepare, unsaved correction, Keep default focus, deliberate Replace, stale projection clearing, export with authority NONE and ACK false, one-sample initial timestamp, same-time conflicting import warning, no clobber on rejection, forged authority denial, explicit clear, language and no password field, no observed HTTP requests or script exceptions.

[Reproducible Node source](FU_Unmodified_File_Origin_CDP_R1.cjs) and [read-back original receipt](FU_UNMODIFIED_CDP_RECEIPT_R1.json). The source is a Windows Edge/Node 24+ harness using built-in WebSocket, no Puppeteer installation. It performs a separate browser launch. Set `FU_HTML_PATH` to an exact copy of the pinned `index.html`, or use its default relative path two levels above this QA directory.

To reproduce from the repository on a suitable Windows host, run:

```powershell
node examples/fu_portable_work_r0/qa/unmodified_file_origin_20261211/FU_Unmodified_File_Origin_CDP_R1.cjs
```

Use a disposable machine/browser environment for testing; the harness creates a temporary browser profile and a short-lived localhost CDP debugging port. It then closes the browser and attempts to delete its temporary files. Do not run with sensitive user profiles. Rerunning will refuse to overwrite an existing local receipt by design; archive or use a new test directory for new evidence.

## Historical comparison and boundaries

- The preceding 20/20 [Windows Edge test fixture](../preservation_repair_20261211/X2_WINDOWS_EDGE_RECEIPT_R0.json) remains independently useful but does not prove direct unmodified HTML navigation.
- Linux cloud 30/30 and 55/55 checks remain bounded browser QA; the combined counts are overlapping, **not** independent human assessments.
- This is only **one user-controlled X2 physical machine**. It does not prove a second independently owned physical receiver, cross-device portability after failure, human first-use, screen-reader accessibility, runtime work pickup, consent to external actions, remote deletion, CoEx, canon or release.
- Browser import is file selection by the *tester*. A WorkID and a successful test receipt do not make FU an autonomous worker or create a receiver ACK.
- Monitoring request events is not a full operating-system packet capture.

**Next elected deed:** Independent human keyboard/screen-reader first use, plus source-verified export/import and recovery on a second authorized physical host. Do not merge or launch by inference.

**Rail:** `UNMODIFIED_FILE_URL_PASS_NE_HUMAN_ACCEPTANCE` | `CDP_TEST_NE_WORKER_PICKUP` | `ONE_HOST_NE_SECOND_FAILURE_DOMAIN` | `PUBLIC_PR_NE_RELEASE`.
