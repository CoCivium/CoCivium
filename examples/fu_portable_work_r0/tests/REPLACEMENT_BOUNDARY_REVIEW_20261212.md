# FU replacement-review boundary | December 12, 2026

**Evidence class:** bounded, automated, real-browser UI test on X2 using synthetic work only. Public draft review candidate. No change to incumbent FU browser or reader source.

## Source identity

- FU HTML at candidate commit `8a1979c36a2868a9c68863aefc5b2a3cf2823dfe`.
- Exact HTML Git blob: `0d911b97d625d0422f3a7552f4824eab27d79040`.
- Tested HTML SHA-256: `4410151be80427cab2491c3f49a2d5f801cacdf8f274fa95cd82b0a1e2802a1f`.
- Python cold-reader Git blob: `4917be280a2fbff15a7c6058770174d0b0ed4bcd`, SHA-256: `e3b8ae770e9524b96ba1a9ee10437d82c91d82a8225b98cc197e41d08a502c82`.
- Test: [review_boundary_current_r0.cjs](review_boundary_current_r0.cjs).
- X2 execution receipt: [receipt_review_boundary_current_r0.json](receipt_review_boundary_current_r0.json), source SHA-256 `e365ecc0c726a5480a56606713446fe5a54e2f031e3efac6a36cc41b3c42f487`.

## Observed

**20/20 automated assertions passed.** Microsoft Edge headless, single X2 machine, file URL, offline mode, synthetic work records only.

1. Initial fictional import preserved its zero-authority/no-ACK state and original-export affordance.
2. Importing a different valid draft with the **same WorkID** produced an explicit review prompt without changing the current projected record.
3. **Keep** dismissed the prompt and preserved current work unchanged.
4. **Escape** behaved as a reversible Keep action.
5. Re-importing required fresh review; only clicking **Replace** changed the projected record.
6. After Replace, authority remained `NONE`, receiver ACK remained false, execution remained `NOT_EXECUTED`.
7. A forged ACK was rejected without clobbering the current work; clearing the local view removed its in-page projection.
8. The separate Python reader accepted the two valid fictional records and rejected the forged ACK. No application-page outbound HTTP(S) requests were observed.

## Reproduction

Requires existing Node.js, Puppeteer, Edge, and Python 3 installations. The script expects the two exact pinned upstream sources at `source/index.html` and `source/cold_reader.py` under the same directory as the harness. For repository use, stage those two exact files there or adjust their locations *without changing their bytes*; the script checks Git blob identities and fails closed if they differ.

PowerShell example, from the test directory:

    $env:FU_PUPPETEER_MODULE_PATH = 'C:\path\to\node_modules\puppeteer'
    $env:FU_EDGE_EXECUTABLE = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
    node review_boundary_current_r0.cjs

The script creates an exclusive receipt at `90_REPLACEMENT_BOUNDARY_QA.json` in its own directory. Use a clean working directory to avoid overwrite. It creates no host scheduler, recipient message, model execution, or production deployment.

## Claims held

- The 20 assertions are **not** a human accessibility/first-use, keyboard-only, multi-platform, or independent-machine test.
- This does not clear the older intermittent startup or Python reader's historical `BROWSER_BLOB` issue. The test explicitly binds source bytes independently of that reader constant.
- Same-WorkID conflict handling and reversible review were checked on two fabricated records only. They do not establish safe merging of arbitrary real documents or authenticated consent.
- No owner ACK, production runtime, receiver pickup on another physical failure domain, CoEx, canon or public product release is inferred.

**Next:** FU owner reviews current UX behavior and source-lineage contract. Then run independent-machine and human usability tests without weakening the keep/replace gate.
