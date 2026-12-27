# FU Escape-to-Keep: reversible keyboard review R0

**State:** Public **unmerged** FU PR #544 review candidate, December 11, 2026. No deployment, live agency, model call, new receiver, or human usability acceptance.

## Material correction

The current FU interface warns before a replacement might discard edited work. Before this change, pressing **Escape** while the Keep/Replace decision was open did nothing: the review stayed open and focus remained on Keep. The defect was confirmed with a *real key event* through Edge DevTools against the original unmodified `file://` source.

The two-part correction adds an Escape key listener that invokes the existing, tested **Keep current work** path only while replacement review is pending, and adds a visible hint, *Press Escape to keep your current work.* No new authority or persistence is introduced. Escape outside a pending review leaves the work unchanged.

**Exact source identities:**

- Pre-repair FU source Git blob: `b7c41c132db55f2d045a63286fd6633ea13c2cbd`.
- Tested and committed repaired source Git blob: `0d911b97d625d0422f3a7552f4824eab27d79040`.
- Candidate file SHA-256 (X2 measured): `4410151be80427cab2491c3f49a2d5f801cacdf8f274fa95cd82b0a1e2802a1f`.
- Same [FU prototype](../../index.html), same [public PR #544](https://github.com/CoCivium/CoCivium/pull/544), no competing implementation.

## Actual X2 Windows Edge observations

1. [Baseline receipt](FU_ESCAPE_BASELINE_RECEIPT_R0.json): **27/30, HOLD**. `escape_closes_review`, `escape_restores_initiating_focus`, and `escape_announces_keep` fail. Unsaved work remains physically present, but Escape is not a usable exit from the decision.
2. [Repaired source receipt](FU_ESCAPE_CANDIDATE_RECEIPT_R0.json): **30/30, PASS** against exact candidate source. Real Escape key down/up through external Chrome DevTools Protocol (CDP); confirms review dismissal, original editor text retained, focus restored to the button that initiated review, status announcing Keep, and a second Escape with no pending review leaving data unchanged. The 24 preexisting unmodified file-origin checks also remain passing.
3. [Portability and hostile-import regression](FU_ESCAPE_REGRESSION_R2.json): **27/27, PASS** in two disposable headless Edge profiles on the **same X2 physical host**. Includes authored Unicode/whitespace fidelity, local clear, import/export, forged ACK, consent, execution, extra schema fields, size limits, and hostile markup staying inert. The regression harness explicitly confirms a valid import after the app presents its new Keep/Replace choice. Invalid inputs are still rejected, not deliberately approved.

**Test sources:** [external real-key CDP harness](FU_Escape_ActualKeyboardCDP_R0.cjs) and [two-profile regression harness](FU_Escape_Regression_R2.cjs). These are the exact test sources read back from X2, with GitHub readback evidence. For the CDP harness, set `FU_HTML_PATH` to a local HTML file, `FU_EXPECTED_GIT` to its expected blob hash and `FU_CASE` to a distinct result label before running; its default is the synthetic local baseline staging file. The R2 harness expects the pinned repaired HTML copied alongside it as `index.html`. Both refuse to overwrite previous local receipt paths. Do not run them against active user browser profiles.

**Failure lineage:** An earlier legacy R4 runner held with `PENDING` during a second-profile import because it was written before explicit replacement review. A subsequent adapted runner initially failed a Git-blob preimage construction (`\\0` used instead of a NUL byte); the R2 runner corrected it and passed. Neither failed harness attempt is counted as a product failure or PASS.

## Honest acceptance boundary

- **57 checks** across two *overlapping* automated test families on one physical device, not 57 independent humans.
- A browser reading source and exercising controls does not prove that a person using a screen reader understands the choices, can discover Escape, or can recover after a device/provider loss.
- The app's `file://` proof is on X2 only. No second independently controlled physical device, cross-provider receiver, actual FU worker, live WorkID ACK, remote deletion, CoEx, canon, merge, or product release is established.
- No real user/private content was entered. No external sends or model calls were made.

**Next highest-value proof:** a real user with assistive technology, or a second independently controlled physical device, should challenge *discoverability of Keep, Escape, export and recovery* using synthetic tasks. Record the exact source and first-use outcomes, and preserve negative results.

**Rail:** `ESCAPE_KEEP_LOCAL_NE_UNIVERSAL_KEYBOARD_ACCEPTANCE` | `ONE_HOST_NE_INDEPENDENT_FEDERATION` | `SOURCE_PASS_NE_RECEIVER_PICKUP` | `PUBLIC_REVIEW_NE_RELEASE`.
