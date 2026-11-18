# CoVault Readproof Protocol R0 (W08 CUSTODY)
Status: CANDIDATE PROTOCOL. NOT AUTHORITY. NO VAULT LANDING PROVEN.
Date: 2026-11-18. Base: a07f1544f83ccf13fad224328558fe77a176223b.
Implements the dispatch rule "Use Vault KEEP_MASTER only after verified receiver landing and readback. No draining without retention authority."

## 1. Definition: LANDED in CoVault
An object is LANDED in CoVault only when **one** receipt (schema `CoVaultReadproof.R0`) shows all of the following:

| # | Requirement | Field(s) |
|---|---|---|
| L1 | Stable object id, addressed by content | `object.id` = `sha256:<object.sha256>` |
| L2 | Sender hash computed over the exact bytes before sending | `object.sha256` (64 lowercase hex), `object.bytes` |
| L3 | Receiver identity is different from the sender, and the receiver attests the landing itself | `receiver.identity` != `sender.identity`; `receiver.attested_by` == `receiver.identity` |
| L4 | Receiver-side location and stored hash | `receiver.vault`, `receiver.path`, `receiver.landing_ref`, `receiver.stored_sha256` |
| L5 | Readback by a **different session**, not the sending or writing session | `readback.session_id` not in {`sender.session_id`, `receiver.write_session_id`} |
| L6 | Readback hash equals sender hash equals stored hash | `readback.sha256` == `receiver.stored_sha256` == `object.sha256` |
| L7 | Time ordering in UTC: sent <= landed <= read | `sender.sent_utc`, `receiver.landed_utc`, `readback.read_utc` |

LANDED does not mean picked up, integrated, canonical or merged. These nonclaims carry over from `CoGitHubReceiverAdapter.R0`.

## 2. Dispositions
- `KEEP_MASTER`: requires L1–L7. The sender keeps its master copy; the vault holds a verified replica.
- `DRAIN_SOURCE` (delete or retire the sender copy): requires L1–L7 **and** retention authority R1–R3:
  - R1 `retention.authority_id` and `retention.policy` are present and non-empty.
  - R2 `retention.authority_identity` is different from `sender.identity`. A sender cannot authorize its own drain.
  - R3 `retention.granted_utc` <= `drain_utc`, and `retention.expires_utc` (if set) > `drain_utc`.
- `HOLD`: any failure. The validator names every failed rule; the first failure does not hide the others.

## 3. Required rejections (encoded as tests)
| Example | Defect | Rule that fires |
|---|---|---|
| `reject_a_sender_only.json` | receipt is written and attested only by the sender | L3 |
| `reject_b_hash_mismatch.json` | readback hash differs from sender hash | L6 |
| `reject_c_missing_readback.json` | no readback block | L5 |
| `reject_d_drain_no_authority.json` | DRAIN_SOURCE with no retention authority | R1 |
| `accept_keep_master.json` | control case: every rule passes | — |

The accept case is synthetic. Its identities and hashes are illustrative, and it is **not** evidence of a real landing.

## 4. Canary procedure (when a vault is reachable)
1. Sender session S1 writes `canary/w08-<YYYYMMDDTHHMMSSZ>.txt` with harmless text, then records sha256 and byte length.
2. The receiver records `landing_ref` (for git: the commit SHA plus the blob SHA).
3. A separate session S2, with no shared working tree, fetches by `landing_ref` + path, hashes the bytes and records `readback`.
4. Run `python3 -I covault_readproof_validator.py <receipt.json>`. Only exit 0 permits `LANDED`.

## 5. Run on 2026-11-18
- Vault: `git ls-remote https://github.com/CoCivium/CoVault` needs credentials. Requesting session access failed ("link your GitHub account"). **HOLD_NO_RECEIVER**: no canary was written.
- Transport: no authenticated push to CoCivium/CoCivium. **HOLD_NO_WRITE_TRANSPORT**: this branch exists only locally.

## 6. Open gates
- Name the CoVault receiver identity and its attestation key or account (who signs `receiver.attested_by`).
- Name the retention authority holder for `DRAIN_SOURCE`.
- Replace self-reported identities with signatures (e.g. SSH-signed commits or receipt signatures). R0 checks consistency, not cryptographic identity.
