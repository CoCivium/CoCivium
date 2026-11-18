# W10 J3: CoLanding R0 envelope validator + envelope fan-in

Status: CANDIDATE TOOL. NOT AUTHORITY. LOCAL_ONLY (no authenticated GitHub write).
Contract: `docs/CoOps/COSESSIONMESH_COLANDING_CONTRACT_R0.md` on `candidate/copre-cof2b-release-rail-20261118` @ `2f8b5d2c` (sha256 `9a52bfc2…325a`).
Queue: `docs/CoOps/COCLAUDE_WORK_QUEUE_R0.json` same commit (sha256 `a92ec949…a2d`); W10 outcome: "CoFanIn worker envelope validator, dedup and minority objections".
Code: `tools/w10_fanin/envelope.py` (stdlib only; reuses `fanin.py`'s hardened read-only resolver).

```
python3 tools/w10_fanin/envelope.py validate ENVELOPES... [--reader ID] [--offline] [--repo-map URI=PATH]
python3 tools/w10_fanin/envelope.py fanin    ENVELOPES... [--out ledger.json]
python3 tools/w10_fanin/envelope.py seal     ENVELOPE.json
python3 -m unittest tools/w10_fanin/test_envelope.py tools/w10_fanin/test_fanin.py tools/w10_fanin/test_adversarial.py
```

## Checks
| Contract line | Implementation |
|---|---|
| Envelope fields | All 22 are required. `worker_id` must be W01–W10. Lists, nullables, `produced_utc` and `privacy_class` ∈ {public, internal, private} are type-checked. |
| CoSHAT | `envelope_sha256` = sha256(canonical JSON without `envelope_sha256` and `signature`). Mismatch → invalid. Missing → `UNSEALED`. |
| Worker assertion is PREPARED at most | `supported_state` comes only from **this reader's own** git readback of `output_refs`: a sha256 match gives HASH_VERIFIED; an existing commit-only ref gives SOURCE_VISIBLE. RECEIVER_READBACK and INTEGRATED are never granted from envelope text. A reader that is also the producer gets PREPARED. Any claim stronger than the supported state → `OVERCLAIM:<claim>><supported>`. |
| No secrets / personal identifiers | GitHub, Anthropic, OpenAI and AWS keys, private keys, bearer tokens, `password=` and `user:pass@` URLs → `PRIVACY_REJECT` in any class. Emails, `+`-prefixed phone numbers and home-directory paths → reject only when `public`. |
| Signed but unauthorized → HOLD | A `signature` gives `SIGNATURE_UNVERIFIED_NO_KEY_REGISTRY`. Gated kinds (merge, publish, deploy, dns, credential, payment, authority_change, destructive, release) without `authority_ref` → HOLD, signed or not. In fan-in their disposition becomes `HOLD`. |
| Three reviews from one lineage ≠ three | `reviewer_ids` in a work envelope are claims only and give 0 validations. Validations come from separate `kind=review` envelopes. Reviews are linked (counted once) by shared reviewer, shared evidence object, shared `session_instance_id` or shared `reviewer_lineage`. A review by the output's producer, or one whose `claimed_actor` ≠ `worker_id`, is not counted. |
| Same worker, different session | Never merged. Each is flagged `PARALLEL_SESSIONS_SAME_JOB` and kept. |
| Stale receipt after supersession | An earlier `attempt_id` in the same (worker, session, cycle, job) → `OBSOLETE_SUPERSEDED_ATTEMPT`. It stays in the reports but is excluded from the ledger. |
| Same bytes, different actors | Deduped by content key only inside one collision scope. Authorship is kept per receipt. |

Fan-in output: `{envelope_reports, rejected_envelopes, independence_basis, ledger, output_sha256}`. The ledger is `fanin.py`'s, so it keeps conflicts side by side, retains minority objections, and handles FALSE_RECEIPT and stale writes.

## Known limits (falsification notes)
- **Identities are self-declared.** One session could fabricate review envelopes under other worker IDs, using distinct sessions and evidence URIs. The ledger says so (`independence_basis: UNAUTHENTICATED`). Real independence needs a verified key registry, which belongs to the W09/CoGuardian gate, not W10.
- Review evidence URIs are recorded but not resolved.
- Secret detection is pattern-based. It is a backstop, not a guarantee.
- The "shared source" rule is applied to the review's evidence object (see W10_FANIN_R0.md, open question).

## Self-envelopes (dogfood)
`docs/CoOps/w10/envelopes/*.envelope.json` are produced by `tools/w10_fanin/self_envelopes.py`, one per W10 job (J1–J3). Each pins its outputs to the commit that introduced them.
- Validator as producer: valid, PREPARED.
- Readback against GitHub: `COMMIT_NOT_FOUND`, because nothing is pushed.
- Local readback by a different reader: HASH_VERIFIED. That proves the envelope is internally correct, not that it landed.
