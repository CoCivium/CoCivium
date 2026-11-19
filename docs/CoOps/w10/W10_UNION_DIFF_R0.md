# W10 J10–J12: ledger union, snapshot diff, conformance

Status: CANDIDATE TOOLS, read-only. LOCAL_ONLY (no authenticated GitHub write).

## J10 `tools/w10_fanin/ledger_merge.py`: one ledger from many readers
```
python3 tools/w10_fanin/ledger_merge.py A.json B.json ... [--offline] [--repo-map URI=PATH] --out U.json [--report R.json]
```
- Each input's `ledger_sha256` is recomputed. A tampered or unknown-schema ledger is rejected **whole**.
- Receipts are rebuilt from the entries and re-merged. Every output is re-verified by the combining reader, so a rehashed ledger that claims a false receipt is VERIFIED still yields FALSE_RECEIPT. A hash proves content, not trust.
- The union is commutative and independent of file names, associative on decisions, and idempotent: replaying a ledger changes no decision.
- A minority objection held by one reader survives the union, giving CONFLICT_HELD.
- `occurrences`, `contract_gaps` and `extra_fields` are set-unioned and never dropped.

## J11 `tools/w10_fanin/snapshot_diff.py`: events, not blind timers
```
python3 tools/w10_fanin/snapshot_diff.py OLD.json NEW.json [--check-ancestry] --out D.json   # exit 0 quiet, 10 actionable, 2 refused
```
Both snapshots are integrity-checked. Events:
- BRANCH_APPEARED, BRANCH_DISAPPEARED (the last tip is kept), BRANCH_MOVED and BRANCH_FORCE_MOVED (git ancestry; `unknown` when unchecked);
- ENVELOPE_ADDED, ENVELOPE_REMOVED, ENVELOPE_CHANGED;
- WORKER_STATE_CHANGED, IDENTITY_ADDED, IDENTITY_REMOVED;
- ledger entry and disposition changes;
- CLOCK_REGRESSION.

Each event has a content-derived `event_id`, so a consumer can drop replays.

Live evidence: `W10_DIRECTORY_DIFF_20261118_20261119.json` (2026-11-18T20:15:16Z → 2026-11-19T21:38:08Z) contains one informational event, InSeed going from 6 to 7 branches. No worker landed. `W10_DIRECTORY_SNAPSHOT_20261119.json` reports `global_completeness: UNKNOWN`.

## J12 `tools/w10_fanin/test_conformance.py`
The invariants come from reading the parallel candidate `CoCivium/CoCivium@2dab4f44` (`candidate/coall-session-fanin-negative-r0-20261109`, `ai/coordination/coall-fanout-r0b/test_session_fanin_r0.py`). No code was copied.
- No input mutation in any W10 merge, validation or diff.
- Rejected secrets and PII are never echoed; findings give the location and class only.
- Coverage is never global.

That candidate fans in session-source records for #317, with a different schema and different paths. There is no collision. Reconciling the two is a backlog item for its owner (W10-J13).

## Limits
There is no scheduler (W07's domain). The tools are ready for one; nothing runs unattended.
