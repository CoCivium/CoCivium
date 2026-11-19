# CoVault Readproof Protocol (W08 CUSTODY), current revision R2
Status: CANDIDATE PROTOCOL. NOT AUTHORITY. NO REAL VAULT LANDING PROVEN.
File name kept from R0 so links stay stable; R0 text is preserved in commit 034da416.
Base: a07f1544f83ccf13fad224328558fe77a176223b. Shared inputs read at 2f8b5d2cb0d3dccc13651344315de52b0fe7e06c.
Implements: "Use Vault KEEP_MASTER only after verified receiver landing and readback. No draining without retention authority."
Aligned with `COSESSIONMESH_COLANDING_CONTRACT_R0.md` (blob bccd5deb).

## 1. LANDED in CoVault = CoLanding state RECEIVER_READBACK
One receipt (schema `CoVaultReadproof.R2`; R1 still accepted for git-only receipts) must satisfy all **structural rules**:

| # | Rule | Field(s) |
|---|---|---|
| L1 | Object id is its content hash | `object.id` = `sha256:<object.sha256>` |
| L2 | Sender hash over exact bytes (64 lowercase hex), integer byte count; if bytes supplied, sha256 and git blob both recomputed | `object.sha256`, `object.bytes` |
| L3 | Receiver ≠ sender; receiver attests its own landing | `receiver.identity`, `receiver.attested_by` |
| L4 | Receiver location + structured landing ref. `git`: `{repo, commit(40hex), path, blob(40hex)}`, ref path = receiver path. `fs` (R2, LAN/NAS): `{vault_id, pointer: ptr:sha256:<hex>, bytes}`, pointer = receiver path | `receiver.*`, `receiver.landing_ref` |
| P1 | (R2) No raw filesystem path, drive letter, UNC share or file/smb/nfs URL anywhere in object, receiver or readback. Public receipts are pointer-only (MasterPlan: CoVault is referenced by hash/pointer) | all strings |
| L5 | Readback by a session that is neither sender nor writer, with a named reader | `readback.session_id`, `readback.reader_identity` |
| L6 | sender hash = stored hash = readback hash | |
| L7 | UTC order sent ≤ landed ≤ read | |

Plus **identity assurance** (A1), which caps the state rather than failing it:
- `receiver.attestation` = `{method, verifier_identity, evidence_uri, verified: true}` with verifier ≠ sender, and
- `readback.reader_identity` ≠ `sender.identity`.

| Outcome | State |
|---|---|
| any L/R/SCHEMA/DISP failure | `HOLD` |
| structural pass, A1 not met | `HASH_VERIFIED` |
| structural pass, A1 met | `RECEIVER_READBACK` (= LANDED) |

Receipts are parsed with duplicate JSON keys **rejected** (exit 2), because parsers disagree on which duplicate wins.
LANDED ≠ picked up ≠ integrated ≠ main ≠ CoEx.

## 2. Dispositions
- `NONE`: evaluate the state only.
- `KEEP_MASTER`: requires `RECEIVER_READBACK`.
- `DRAIN_SOURCE`: requires `RECEIVER_READBACK` and retention authority. R1: `authority_id`, `policy` and `authority_identity` present. R2: authority ≠ sender. R3: granted ≤ drain < expires.

## 3. Required rejections (packet tests) and examples
| Example | Defect | Rule |
|---|---|---|
| `reject_a_sender_only.json` | sender-only receipt | L3 |
| `reject_b_hash_mismatch.json` | readback hash differs | L6 |
| `reject_c_missing_readback.json` | no readback | L5 |
| `reject_d_drain_no_authority.json` | drain, no retention authority | R1 |
| `hold_self_asserted_keep_master.json` | KEEP_MASTER with self-asserted receiver | A1 (state HASH_VERIFIED) |
| `state_hash_verified_none.json` | NONE evaluation, self-readback | PASS at HASH_VERIFIED |
| `reject_dup_keys.json.txt` | duplicate `sha256` key | input error |
| `accept_keep_master.json` | control | PASS at RECEIVER_READBACK |
All examples are SYNTHETIC (`make_examples.py` regenerates them byte-identically).

## 4. Tools
- `covault_readproof_validator.py`: the rules above (`--object FILE` re-hashes bytes, `--json` for machines).
- `readback_git.py`: independent exact-object readback. Fresh empty repo, fetches exactly one full commit SHA (branch names refused because branches move), recomputes blob sha1 + sha256. Verdicts HASH_VERIFIED / MISMATCH_OR_ABSENT / TRANSPORT_ERROR. From outside, a private repo and an absent repo look the same (TRANSPORT_ERROR).
- `canary_writer.py`: create-only, idempotent writer restricted to `canary/`. Identical bytes give NOOP; different bytes give COLLISION_HOLD and are never overwritten. Hook or permission rejection gives RECEIVER_REJECTED (never retried). A push race is retried with jitter for at most 4 attempts, then PUSH_RACE_HOLD. Success is only `PUSHED_PENDING_READBACK`; the writer never claims LANDED.

## 4a. Receiver topology (C3 correction)
Per MasterPlan MP.CGT.0350, CoVault is a LAN/NAS vault (CoVault/server), not a GitHub repo. See `FINDING_COVAULT_TOPOLOGY_R0.md`. The real canary therefore runs **locally**, with `covault_fs_canary.py` (`write` → separate-session `readback` → `assemble` → validator). The git tools remain the path for candidate-branch landing evidence only.

## 5. Canary procedure (git receiver variant, when one is reachable)
1. S1 (sender): `canary_writer.py --repo <vault> --path canary/w08-<UTC>-<session>.txt --file <bytes>`.
2. S2 (different session and, for A1, a different identity): `readback_git.py --commit <landing commit> --path ... --expect-blob ... --expect-sha256 ...`.
3. The receiver or an independent verifier supplies `receiver.attestation` (signed commit verified against a key registry).
4. Assemble the receipt and run the validator. Only exit 0 with state RECEIVER_READBACK permits KEEP_MASTER.

## 6. Evidence to date (2026-11-18)
- Real CoVault: unreachable (`git ls-remote` needs credentials; session has no linked GitHub account). **HOLD_NO_RECEIVER**: no canary written.
- Simulated vault (local bare repo, `test_canary_sim.py`): end-to-end reaches HASH_VERIFIED and correctly holds KEEP_MASTER on A1. Twice-run is a NOOP. Same-path writers never overwrite, with ≤1 winner. Distinct-path concurrent writers lose nothing (59/60 landed over 10 rounds of 6 after the race fix). Receiver rejection never produces a commit claim. **Simulation is not CoVault evidence.**
- Real readback (`readbacks/`): bootcard claim CoCivium home R1 blob `ce97f53e…` at `946d7667…` verified, plus the 3 shared coordination inputs at `2f8b5d2c…`. Reader `claude-w08`, so SOURCE_VISIBLE + HASH_VERIFIED only.

- C3 simulated NAS (`test_fs_canary.py`, temp dir): atomic create-only via tmp+fsync+link. 8 concurrent processes with different bytes always give exactly 1 winner and 7 COLLISION_HOLD. Same bytes give 1 write and 7 NOOP. Crash leftovers are counted, not deleted. On a filesystem without hard links it falls back to O_EXCL. Traversal is refused and an unmounted root is never created. No absolute path appears in any output. Windows/SMB errno behaviour for the link fallback is **untested**.

## 7. Open gates
- Name the CoVault receiver identity and its attestation method and key registry.
- Name the retention authority holder.
- Link a GitHub account and grant push on CoCivium/CoCivium (candidate branch `claude/w08-custody-20261118` only). Do **not** give a cloud session CoVault/server access. The custody owner elects a local actuator to run the fs canary against `canary/` only.
- Three independent challenges from other provider or session lineages. A second Claude session is one lineage, not independence.
