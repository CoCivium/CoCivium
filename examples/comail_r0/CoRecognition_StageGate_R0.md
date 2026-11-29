# CoRecognition+ stage-aware editorial gate R0

**State:** source-only, *synthetic metadata*, send-disabled. Companion candidate to existing CoMail/CoLUE staging adapters. It **does not** scan raw email, infer a person's feelings, check a real mailbox, send a message, personalize persuasion, or grant identity/authority.

**Rule:** Recognition can be strongest at introduction, then taper into accurate responsiveness, proper credit and deeds. Praise after introduction is reserved for a new, evidenced contribution or milestone. A recipient preference against praise suppresses praise, not respectful conversation. No requirement to compliment anyone, at any stage. Ordinary appreciation in natural prose should not be classified as exceptional praise.

## Reproduce

```sh
python3 -B -m unittest discover -s tests -p 'test_*.py' -v
```

Input `RecognitionReview` holds exact version hash, evidence of relationship stage, caller-labelled recognition cues, prior claim keys and current editorial review digest. Claims are *source assertions*, not independent verification; the checker cannot detect semantically identical praise if the caller assigns unrelated keys. Candidate approval is **EDITORIAL_CANDIDATE_ONLY**, never email/DM send authority. The existing CoMail stage and identity/thread/consent gates still apply independently, and an authorized sender must recheck the exact provider draft before sending.

## Relation to incumbents

- `CoCivium/CoCivium/examples/comail_r0/outreach_stage_gate_r0.py` (git blob `b33ec2f8608250643d7400d964f62224ff78daa0` observed 2026-11-29): mailbox, sender, thread, consent and exact content gates.
- `CoCivium/CoCivium/examples/comail_r0/colue_stage_r1.py` (git blob `d9a7c89bb70ff039aae7c9f3ebfbd08efa0d758b`): source revision and collision checks, never sends.
- `CoCivium/CoCivium/docs/Architecture/CORELATIONSHIP_BRAID_FABRIC_R0_20261026.md` (git blob `d8efd15076763a19b289d4e0811736d6c4705ca6`): relationship lifetime and event provenance.
- `CoCivium/CoCivium/docs/Architecture/COOUTREACH_IDENTITY_THREAD_BINDING_R0_20261026.md` (git blob `28bfef64f65594e25d0634bf27b4d4e54cba5fd5`): identity/thread authority.
- CoRecognition+ concept recorded in CoCivium issue #225 comment 7262701783.

**Provenance limits:** These references are public-source observations. The companion has no tested adapter to live Gmail, InSeed, AgentMail, WhatsApp, or native CoBar. It is intentionally a pure editorial function. Internal/private relationship histories must stay in protected custody, not this public-safe fixture.

`NO_NEW_REASON -> NO_REPEATED_COMPLIMENT` | `EDITORIAL_PASS_NE_SEND_AUTHORITY` | `SOURCE_ASSERTION_NE_VERIFIED_FACT` | `CHARM_NE_TRUST` | `RELATIONSHIP_NE_OWNERSHIP` | `NO_RICK_RELAY`
