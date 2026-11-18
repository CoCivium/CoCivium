# W10 FANIN R0: deterministic receipt fan-in

Status: CANDIDATE TOOL. NOT AUTHORITY. NO MASTER OR LEDGER MUTATION.
Base: `CoCivium/CoCivium@a07f1544f83ccf13fad224328558fe77a176223b`
Contract source: `docs/CoOps/COCLAUDE_TEN_CONTEXT_DISPATCH_R0.md` (per-worker receipt contract).
Code: `tools/w10_fanin/fanin.py` (Python 3 stdlib only, plus the `git` binary).

## What it does
It reads receipt JSON files (a single object, a list, or `{"receipts": [...]}`) and writes **one** merged ledger JSON (`schema: cocivium.w10.fanin.ledger/R0`).

```
python3 tools/w10_fanin/fanin.py RECEIPTS_DIR_OR_FILES... \
    [--repo-map URI=LOCAL_CLONE] [--offline] [--min-independent 3] [--out ledger.json]
python3 -m unittest -v tools/w10_fanin/test_fanin.py
```

## Rules
1. **Normalize.** All 13 contract fields are kept. A missing field becomes `unknown` and is listed in `contract_gaps`. Hashes are lowercased and stripped of `sha256:` prefixes. Unknown extra fields are noted, not used.
2. **Exact duplicates collapse.** `receipt_id = sha256(canonical JSON of normalized receipt)`. Repeats are kept as `occurrences`; flag `DUPLICATE_RECEIPT_COLLAPSED`.
3. **Dedup key** = `(scope, source_hash_or_unknown, output_sha256)`. Distinct receipts under one key form one entry; flag `DUPLICATE_KEY`.
4. **Verification (read-only).** `output_uri` must be pinned: `REPO@<hex sha>:PATH` or `https://github.com/O/R/blob/<sha>/PATH`.
   - Local or `--repo-map` repos use `git rev-parse` / `git cat-file`.
   - Remote repos use `git ls-remote`, then `git fetch --depth=50 <url> <sha>` into a scratch bare cache (never into any working repo), then `git cat-file blob`.
   - `FALSE_RECEIPT` reasons: `URI_NOT_PINNED_OR_MALFORMED`, `OUTPUT_URI_MISSING`, `OUTPUT_SHA256_MISSING_OR_MALFORMED`, `COMMIT_NOT_FOUND`, `PATH_NOT_FOUND_AT_COMMIT`, `HASH_MISMATCH` (sha256 of blob bytes ≠ `output_sha256`).
   - If the remote can't be reached (or `--offline` is set), the result is `UNVERIFIED`, **not** FALSE. Transport failure is not proof of falsity.
5. **Conflicts are never resolved by majority.** Every disposition under a key is listed in `positions`, with its receipts, workers and reviewers. If FALSE_RECEIPTs are excluded and more than one disposition remains, the entry becomes `CONFLICT_HELD` (gate `HOLD_HUMAN_OR_ELECTED_ARBITER`). Non-validating positions also get `MINORITY_OBJECTION_RETAINED`. The objecting receipt is kept whole.
6. **Independence.** Count only verified receipts with a validating disposition (`ACCEPT`, `PASS`, `VALIDATED`, `APPROVE`, `CONFIRM`, ...). Receipts that share a `reviewer_identity` **or** a `source_uri` are linked. The number of linked groups is `independent_validations`. Receipts with an `unknown` reviewer count as 0. A validating entry needs `>= 3` (`--min-independent`); otherwise it is `HOLD_INSUFFICIENT_VALIDATION`.
7. **Stale writes.** Within a scope, compare the verified receipts' source commits (taken from a pinned `source_uri`) by git ancestry. A source commit that is an ancestor of another is `STALE`. Two incomparable heads give `SOURCE_FORK`. Receipt `utc` is used only as a fallback, labelled `receipt_utc_weak`. It is a weak signal because a stale write can arrive *after* the fresh one, which is exactly what the fixture tests.
8. **Disposition precedence:** FALSE_RECEIPT (no live receipts) → HOLD_UNVERIFIED → STALE → CONFLICT_HELD → HOLD_SOURCE_FORK → validated (`MET_3_INDEPENDENT`) or HOLD_INSUFFICIENT_VALIDATION → otherwise the reported disposition `AS_REPORTED`.
9. **Determinism.** Inputs are sorted by receipt_id. JSON is canonical (`sort_keys`). There is no wall-clock field and no local paths are written. `ledger_sha256` covers everything else in the ledger. The fixture repo uses fixed identities and dates, so its commit SHAs are stable (`44fc442c...`, `fcc43057...`).

## Fixtures → expected dispositions (all pass)
| Fixture | Expected |
|---|---|
| duplicate_job | 3 inputs → 2 unique receipts → 1 entry; `DUPLICATE_RECEIPT_COLLAPSED`, `DUPLICATE_KEY`; 1 validation → `HOLD_INSUFFICIENT_VALIDATION` |
| stale_write | the older source commit (written later in utc) → `STALE` by git ancestry; the newer one → `HOLD_INSUFFICIENT_VALIDATION` |
| false_receipt | missing path, hash mismatch, nonexistent commit, unpinned `@main` → four `FALSE_RECEIPT` with distinct reasons |
| same_reviewer | 3× same reviewer → 1; 3 reviewers × same source_uri → 1; control with 3 distinct reviewers and distinct sources → `ACCEPT` (`MET_3_INDEPENDENT`) |
| minority_objection | 3 independent ACCEPT + 1 OBJECT → `CONFLICT_HELD`; the OBJECT receipt and its text are kept intact |

Extra tests: the output is byte-identical when inputs are shuffled; an offline remote gives `UNVERIFIED`, not FALSE; unknown reviewers count as 0; the CLI emits one ledger. Live check against GitHub (2026-11-18): the dispatch doc at a07f154 verified, a wrong hash gave `HASH_MISMATCH`, and a fabricated commit gave `COMMIT_NOT_FOUND`.

Example output: `docs/CoOps/w10/W10_FIXTURE_LEDGER_R0.json`.

## Interpretations needing a gate decision (open, not settled here)
- **"Shares one source" vs the dedup key.** Every receipt under one key has the same `source_hash`, so independence by source is judged on `source_uri` (independent retrievals of the same content). If the owner means source *hash*, then no single key can ever reach 3. Validations would instead need to be counted across keys per `(scope, output_sha256)`, and that conflicts with the stale rule. Owner decision required.
- The set of validating dispositions is a guess at vocabulary. The contract does not enumerate dispositions.
- `source_hash_or_unknown` is not checked against source content. Staleness needs a pinned `source_uri` for ancestry.

## Later jobs
- J2 hardening: `--`-guarded git calls, https-only remotes, local paths opt-in, lineage fields. See commit message for provenance.
- J3 envelope validator: `W10_ENVELOPE_R0.md`. Restart: `W10_RESTART_MANIFEST_R0.json`.

## Nonclaims
No other worker's receipts were read or judged. Nothing was merged, deployed or pushed to any existing branch or ledger. Nothing was learned about DNS, Pages, credentials or payments.
