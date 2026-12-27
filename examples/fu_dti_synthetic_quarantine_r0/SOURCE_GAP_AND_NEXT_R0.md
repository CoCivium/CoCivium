# DTI Conversation → FU Work: Source gap and boundary review R0

## Source observation | 2026-12-15

DTI's pinned AI Conversation History source uses details, identifiers and messages. Its public description says sender identifiers should appear in identifiers, with a special AI case, but the JSON Schema does not fully implement that cross-reference rule. The schema requires details and identifiers, not messages, although an included messages array must contain at least one item. It permits nextPage via a weak URL pattern beginning with http. Exact upstream source commit: 73b687c8e9707fe50aff49c278b9f0ccdbc0300b; Git blob: 02bcf48ecc4d412fa27bbaab4af45f886db791be.

The distinct FU draft PR #552 schema CoCivium.FU.PortableWork.R0, as observed in its source-bound HTML, uses work_id, name, goal, context, source, next_deed, created_utc, updated_utc and flags for authority/consent/receiver acknowledgment/execution. It explicitly rejects forged ACK or authority. A conversation transcript is not a work assignment. No lossless semantic conversion between DTI history and FU work has been demonstrated.

## Falsifiable R0 experiment

An accepted **synthetic-only, text-only, three-message DTI subset** can retain all original source bytes under a no-effect quarantine packet and restore them without modifying even a hostile sentence. No message becomes an instruction, no FU work is created and no external endpoint is contacted.

Proof on X2: 49/49 standard-library tests PASS. Source pin, fields, declared sender identities, timestamps and all raw bytes are verified. Rejection tests cover missing messages, incorrect sender, duplicate identities or JSON keys, real-looking emails, disallowed pagination, malformed ordering/times, unsupported fields, fraudulent packet flags, corrupted Base64/hash, tampered source pin and attempted overwrites.

The schema fetch step can read only one pinned public URL and runs only if --online is explicitly provided. Quarantine and restoration have zero network requests.

## Nonclaims

- Not full JSON Schema 2020-12 conformance or support for every valid DTI record.
- Not a lossless DTI-to-FU work converter. Only the original conversation's bytes can be restored.
- Not secure or privacy-preserving for real personal histories. Base64 is **not** encryption; never publicly distribute user data through this tool.
- Not identification or consent verification; synthetically declared senders do not establish who spoke.
- Not a signed record, a trusted credential, model training, task election, provider migration or an IA runtime.
- Not a real-human acceptance study, independent physical-host reproduction, receiving agent ACK, integration, canon, CoEx or public deployment.

## Design alternatives for actual FU owner review

1. Viewer-only, read-only conversation history with explicit privacy, deletion and portability controls. Not implemented here.
2. Separate user-directed *work election* from displayed conversation text, preserving the original message as evidence and requiring explicit permission to promote a proposed task. Not implemented.
3. Provider migration can cover paging, attachments, source rights, deletion, metadata compatibility and separate receiver readproof; no interoperability claim before tests.
4. An independently operated receiver must hash and accept exact objects itself. X2-only readback is not sufficient.

Recommended typed invariant: preserve conversation history, user-elected work and agent authority as three distinct concepts until explicit tests prove a safe relation. That helps FU remain open and portable without translating every conversation into an accidental command.
