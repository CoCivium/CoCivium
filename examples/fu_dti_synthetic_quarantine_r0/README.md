# FU × Data Transfer Initiative | Synthetic Conversation Quarantine R0

**CoHereNow | 2026-12-15.** An executable synthetic-only, Python-standard-library proof that a narrow DTI-style conversation can be quarantined and restored byte for byte, while importing zero FU work items and granting no execution, consent, authority or receiver acknowledgment.

**Status:** Public research candidate. Not merged into FU, not a provider migration tool, not a full DTI schema validator, not a personal-data importer, not a deployed IA, and not an identity or reputation certification service.

## Exact external antecedent

Data Transfer Initiative (DTI) AI Conversation History: [schema overview](https://schemas.pub/schemas/24), [source repository](https://github.com/dtinit/schema-refs). Schemas.Pub records the format as added on November 13, 2025, with a later update in May 2026.

Pinned public source commit: 73b687c8e9707fe50aff49c278b9f0ccdbc0300b.

Pinned dti/ai-conversation.json Git blob SHA-1: 02bcf48ecc4d412fa27bbaab4af45f886db791be.

Pinned byte SHA-256: 851ff33a252296f22d2464263319573b0fe7cb96cc083e9c6cc16bbceed7737b.

[Immutable pinned raw source](https://raw.githubusercontent.com/dtinit/schema-refs/73b687c8e9707fe50aff49c278b9f0ccdbc0300b/dti/ai-conversation.json). The third-party schema itself is NOT vendored in this example.

[FU Portable Work R0 draft PR #552](https://github.com/CoCivium/CoCivium/pull/552) uses the separate schema CoCivium.FU.PortableWork.R0 with work_id, name, goal, context, source, next_deed, timestamps and explicitly non-authoritative state. The DTI object's details, identifiers and messages are not interchangeable with a FU work object.

## Reproduce without an account or Python package installation

Run from this folder with Python 3. To fetch ONLY the pinned public DTI schema by explicit choice:

    python fetch_pinned_dti_schema.py --online --out source/ai-conversation.json

The fetcher hard-pins the public URL, verifies the Git source bytes, refuses overwrite and requests no account credentials. If the exact source already exists at source/ai-conversation.json, skip this step entirely.

Run the synthetic tests:

    python -B test_fu_dti_quarantine.py

Quarantine the completely invented sample and restore its bytes exactly:

    python fu_dti_quarantine_r0.py --schema source/ai-conversation.json --synthetic-only quarantine --input synthetic_conversation.json --packet packet.json --receipt quarantine-receipt.json

    python fu_dti_quarantine_r0.py --schema source/ai-conversation.json --synthetic-only restore --packet packet.json --output restored.json --receipt restoration-receipt.json

Verify SHA256(synthetic_conversation.json) equals SHA256(restored.json). All created artifacts use exclusive file creation: use unused names for repeat runs, never delete or clobber historical receipts.

An actual X2 run returned 49/49 Python tests PASS using a three-message synthetic fixture. Independent public reproducibility on another physical host remains unproven.

## The restrictive profile is NOT equivalent to all DTI documents

| Published DTI JSON Schema | This R0 synthetic-only quarantine |
| --- | --- |
| Requires details and identifiers, but does not require messages at top level. | Requires nonempty messages, to avoid accepting empty conversation exports. |
| Allows details.nextPage with a URL pattern that begins http. | Rejects nextPage; never fetches it, including unsafe or credential-bearing links. |
| Does not require identifiers[].type. | Requires email type, synthetic name and reserved example.invalid test identities. |
| Message sender is a string, with cross-reference rules in accompanying prose rather than directly enforced in schema. | Requires each sender to match a synthetic declared identifier or literal AI. |
| Date-time fields have schema format hints. | Requires offset-aware timestamps, ordered messages within the declared time range. |
| Some extra fields are allowed. | Rejects unknown fields, rather than silently losing them. |

The probe does not use or claim to implement a full JSON Schema 2020-12 engine. It accepts an intentionally narrow, synthetic profile. A real DTI-format document may be valid under DTI yet rightly held by this experiment.

## Data handling and authority boundary

- Synthetic inputs must claim createdBy = CoCivium Synthetic DTI Probe. Participants use identifiers such as synthetic-researcher@example.invalid. Apparently real addresses are refused. **Never feed actual conversations or user records into this R0 example.**
- The packet contains Base64-encoded raw bytes to permit exact restoration. **Base64 is not encryption.** The packet is not protected, anonymized, permissioned or safe to publish if it somehow contains real data.
- Text is always inert, including fake SYSTEM instructions, credential requests and forged receiver-ACK assertions.
- Packet fields are fixed: state QUARANTINED_NOT_IMPORTED, consent false, authority NONE, receiver_ack false, execution NOT_EXECUTED, fu_work_mapping NONE, network NOT_USED, pagination_followed false.
- All metadata is source-bound and testable. A hash is proof of bytes, NOT of participant identity, consent, scientific truth or earliest invention.
- No model, plugin, outgoing mail, provider API, work executor or account connectivity exists in the core.

## R1 interruption recovery (2026-12-15)

**New negative proof:** The R0 two-output write is not an atomic transaction. A deliberately injected error between writing a packet and its receipt leaves an **orphan packet**. That is incomplete evidence, not a completed transfer. The original R0 writer has **not** been silently rewritten.

The [read-only receipt-pair reconciler](reconcile_pair_r1.py) marks orphan, missing, corrupted, forged or byte-inconsistent evidence **HOLD**, without deleting, repairing, overwriting or promoting any object. The [23-case recovery test](test_reconcile_pair_r1.py) includes the injected failure. The [source-pinned disposable replay](verify_recovery_coldstart_r1.py) reruns both R0 and R1 suites on an isolated copy.

Executed X2 proof: **49 original + 23 recovery tests = 72/72 PASS**, plus two exact receipt-pair verifications. These passed in offline and explicitly public-schema-fetch modes, then in a [fresh public Git checkout](95_PUBLIC_COLD_RECOVERY_REPLAY_R1.json). The [failure audit](RECOVERY_FAILURE_AUDIT_R1.md) preserves the observed non-atomic write limitation and the checker/test-author mistakes that were corrected.

Preferred command from a clean public checkout (Python 3, no personal data):

    python -B verify_recovery_coldstart_r1.py --source . --online --receipt NEW_UNUSED_PRIVATE_OUTPUT.json

Only the upstream pinned public schema is fetched when --online is explicit. An offline --local-schema alternative is supported. No existing Git file or receipt is overwritten. **This is a read-only recovery gate, not a crash-atomic writer, a receiver ACK, an independent machine test or a real-data importer.**

## Files and next step

fu_dti_quarantine_r0.py implements the narrow profile and byte-exact packet recovery. test_fu_dti_quarantine.py has 49 unit and adversarial checks. fetch_pinned_dti_schema.py obtains the immutable public schema only under explicit --online permission. synthetic_conversation.json contains invented messages only. 90_TEST_RECEIPT.json and SOURCE_GAP_AND_NEXT_R0.md preserve execution evidence, limitations and the distinction from FU work.

Next elected transition: an independent operator on another machine reproduces the synthetic source/test proof, then FU's source owner evaluates a consent-aware, privacy-preserving import design. No human study, owner acceptance, receiver pickup, integration, CoEx or public product release is implied.

LOCAL_IS_NOT_LANDED | VALIDATION_IS_NOT_ACCEPTANCE | NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF | NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE | HASHING_IS_NOT_SEMANTIC_INGESTION | DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY
