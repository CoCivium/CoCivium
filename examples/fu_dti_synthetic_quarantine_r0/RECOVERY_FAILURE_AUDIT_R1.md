# FU × DTI R1: Interrupted output and orphan-receipt recovery audit

2026-12-15 | Draft PR #571, synthetic data only.

## CoHereNow

The original R0 command creates two files, a packet (or restored bytes) followed by an execution receipt, using exclusive file creation. Those two output writes are **NOT atomic together**. A crash, permission failure or interrupted disk operation between them can leave **an orphan packet or restored file** even when no successful receipt exists.

An R0 packet alone proves neither receipt acceptance nor independent integration. It must be reported as HOLD, preserved as evidence and not silently counted as a completed transfer. Do not delete it or forge a matching receipt to make a green status.

## Executed tests and repair boundary

- A deliberately injected failure during R0's second output write left the first synthetic packet on disk and no receipt, as expected. This is a fail-closed reconciliation concern, not a live-credential exploit or evidence of data transmission.
- A new **read-only** reconciler, reconcile_pair_r1.py, checks both exact objects, pinned DTI source bytes, no-authority packet fields, all typed receipt fields, packet/receipt hashes, and, for restores, byte identity with restored source.
- Complete synthetic pairs yield PASS_PAIRED_BYTES_VERIFIED_LOCAL_NO_AUTHORITY. Missing packet/receipt/restored bytes, forged authority, extra fields, wrong hashes, corrupted payloads or changed source pins yield HOLD. No repair, overwrite, publication, deletion, network call or FU work conversion is performed.
- **23/23 R1 tests PASS**, including injected receipt-write failure and missing object classifications. The first R1 checker run held 2 valid cases because its author compared lower-case CLI mode with upper-case receipt modes. This was corrected without mutating the original R0 code or historical receipts. A subsequent test packaging attempt lacked fixture copies; that was also corrected. Neither was represented as a product failure.
- Two separate R1 cold replays on the same X2 host, one from local pinned source and one with explicit public pinned schema fetch, completed **72/72 test cases** (original R0 49 + R1 23) plus **2 exact-object pair checks**. Source checkout remained unchanged in the disposable test copies.
- Public bounded evidence: 91_RECOVERY_COLD_REPLAY_R1.json (sanitized online-mode receipt). Raw temporary paths, private error logs and original R0 packet outputs are not needed to reproduce these cases.

## Reproduce from public checkout

Python 3 standard library only, with no real user data. Run from examples/fu_dti_synthetic_quarantine_r0:

    python -B verify_recovery_coldstart_r1.py --source . --online --receipt NEW_PRIVATE_OUTPUT.json

Online mode retrieves only the exact pinned public DTI schema. Offline alternative:

    python -B verify_recovery_coldstart_r1.py --source . --local-schema LOCAL_PINNED_DTI_SCHEMA_FILE --receipt NEW_PRIVATE_OUTPUT.json

Inputs are staged in a temporary directory. The 49 original and 23 recovery tests execute there. Output is exclusive and historical repository receipts are not overwritten. No GitHub Actions, scheduler or persistent service was installed.

Use the read-only verifier on previously produced synthetic-only test data by providing the immutable schema, packet, matching receipt, declared mode and, for restore mode, the exact restored bytes. A PASS is local proof of consistent bytes, not an authenticated issuer, verified person, completed import, separate receiver ACK or crash atomicity.

## Remaining limits

- The R0 two-output write remains non-atomic. R1 identifies incomplete output but does not remove, repair, roll back or transactionally commit files.
- This is NOT an independent physical-host test. All runs came from X2. Real conversations remain forbidden to this harness.
- Neither file hashes nor self-authored receipts prove legal priority, factual truth, consent or identity.
- Provider migration, signed proofs, real-data privacy, work election, FU integration, receiver pickup, CoEx, canon, runtime and public release remain HELD.

## Next elected action

A separate authorized machine runs the public cold-replay command and supplies its own exact-object receipt. FU's owner can assess whether an eventual real-data importer needs journaling, crash-safe commits, consent gates and a privacy-safe withdrawal/deletion plan.

LOCAL_IS_NOT_LANDED | VALIDATION_IS_NOT_ACCEPTANCE | NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF | NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE | HASHING_IS_NOT_SEMANTIC_INGESTION | DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY
