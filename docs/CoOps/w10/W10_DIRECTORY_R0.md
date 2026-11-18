# W10 J5: CoSessionDirectory read-only indexer

Status: CANDIDATE TOOL, read-only. Code: `tools/w10_fanin/directory.py`; tests: `test_directory.py`.

For each `--repo` it runs `git ls-remote --heads` (or `for-each-ref` for a `--repo-map`'d local clone) and keeps only the branches matching `--branch-regex`. The default is `claude/wNN…` or any `-wNN-` segment. It fetches each matching tip read-only into a scratch cache, collects every `*.envelope.json` at that exact commit (max 200 per branch, 256 KiB each), validates them with `envelope.py` and fans them in. The result is a W01–W10 table:
- `OBSERVED` (with session/cycle/job/attempt and the reader-supported landing state), or
- `UNKNOWN_UNOBSERVED`, which means not seen, **not** inactive. Unpushed work is invisible here.

```
python3 tools/w10_fanin/directory.py --repo https://github.com/CoCivium/CoCivium \
    --repo https://github.com/CoCivium/InSeed --repo https://github.com/CoCivium/CoPolitic-site \
    [--branch-regex REGEX] [--scan-utc ISO] --out index.json
```

## Live snapshot: `W10_DIRECTORY_SNAPSHOT_20261118.json` (scan 2026-11-18T20:15:16Z)
- CoCivium: 549 heads. Only `candidate/copre-cof2b-release-rail-20261118` @ `2f8b5d2c` matched (added explicitly), and it holds 0 envelopes.
- InSeed: 6 heads, CoPolitic-site: 7 heads, no matches.
- W01–W10: all `UNKNOWN_UNOBSERVED`. W10's own work is not visible either, because it is unpushed.

This is a snapshot. Re-run it for current state; `scan_utc` records freshness.
