#!/usr/bin/env python3
"""W10 J10: replay-safe union of W10 fan-in ledgers (stdlib only).

Several readers (or several runs of one reader) may each produce a fan-in
ledger. This combines them into ONE ledger without trusting their decisions:

* each input ledger's ledger_sha256 is recomputed; a tampered or unknown-schema
  ledger is rejected whole (its receipts are not used)
* receipts are rebuilt from the entries and re-merged from scratch, so every
  output is re-verified by THIS reader and every disposition is recomputed
* union is commutative, associative and idempotent on decisions:
  merge(A,B) == merge(B,A); merge(merge(A,B),C) == merge(A,merge(B,C));
  merge(A,A) == merge(A)  (receipt ids, dispositions, gates, validations)
* occurrences, contract_gaps and extra_fields are set-unioned, never dropped

Usage:
  python3 ledger_merge.py LEDGER.json [LEDGER.json ...] [resolver options] [--out FILE]
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fanin  # noqa: E402


def ledger_integrity(ledger):
    """Return None if the ledger is intact, else a rejection reason."""
    if not isinstance(ledger, dict):
        return "NOT_AN_OBJECT"
    if ledger.get("schema") != fanin.SCHEMA:
        return "SCHEMA_MISMATCH"
    declared = ledger.get("ledger_sha256")
    body = {k: v for k, v in ledger.items() if k != "ledger_sha256"}
    if declared != fanin.sha256_hex(fanin.canon(body)):
        return "LEDGER_SHA256_MISMATCH"
    if not isinstance(ledger.get("entries"), list):
        return "NO_ENTRIES"
    return None


def receipts_from(ledger):
    """Rebuild (label, receipt, meta) items from an intact ledger."""
    items = []
    for e in ledger["entries"]:
        for r in e.get("receipts", []):
            rec = r.get("receipt")
            if not isinstance(rec, dict):
                continue
            meta = {"contract_gaps": r.get("contract_gaps", []),
                    "extra_fields": r.get("extra_fields", [])}
            for label in r.get("occurrences") or ["ledger:" + str(r.get("receipt_id"))]:
                items.append((label, rec, meta))
    return items


def merge_ledgers(named_ledgers, resolver, min_independent=fanin.DEFAULT_MIN_INDEPENDENT):
    """named_ledgers: list of (name, ledger_dict). Returns the combined ledger."""
    accepted, rejected, items = [], [], []
    for name, L in sorted(named_ledgers, key=lambda nl: str(nl[0])):
        reason = ledger_integrity(L)
        if reason:
            rejected.append({"input": name, "reason": reason})
            continue
        accepted.append({"input": name, "ledger_sha256": L["ledger_sha256"],
                         "unique_receipts": L.get("unique_receipts")})
        items += receipts_from(L)
    combined = fanin.merge(items, resolver, min_independent)
    combined.pop("ledger_sha256")
    # provenance of the union is recorded by content (sha), not by file name,
    # so the same ledgers under other names give the same decisions
    combined["merged_from"] = sorted({a["ledger_sha256"] for a in accepted})
    combined["rejected_ledgers"] = sorted(r["reason"] for r in rejected)
    combined["ledger_sha256"] = fanin.sha256_hex(fanin.canon(combined))
    report = {"accepted": accepted, "rejected": rejected}
    return combined, report


def decisions(ledger):
    """The replay-relevant core of a ledger (for idempotency checks)."""
    return [(e["entry_id"], e["disposition"], e["gate"], e["independent_validations"],
             e["validation_groups"], e["flags"], [r["receipt_id"] for r in e["receipts"]])
            for e in ledger["entries"]]


def main(argv=None):
    ap = argparse.ArgumentParser(description="replay-safe union of W10 fan-in ledgers")
    ap.add_argument("ledgers", nargs="+")
    ap.add_argument("--repo-map", action="append", default=[])
    ap.add_argument("--cache-dir", default=None)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--allow-local-paths", action="store_true")
    ap.add_argument("--min-independent", type=int, default=fanin.DEFAULT_MIN_INDEPENDENT)
    ap.add_argument("--out", default="-")
    ap.add_argument("--report", default=None, help="write accept/reject report here")
    a = ap.parse_args(argv)
    res = fanin.Resolver(dict(m.partition("=")[::2] for m in a.repo_map), a.cache_dir,
                         a.offline, allow_local_paths=a.allow_local_paths)
    named = []
    for p in a.ledgers:
        try:
            with open(p, encoding="utf-8") as fh:
                named.append((os.path.basename(p), json.load(fh)))
        except (OSError, ValueError):
            named.append((os.path.basename(p), None))
    combined, report = merge_ledgers(named, res, a.min_independent)
    text = json.dumps(combined, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    if a.out == "-":
        sys.stdout.write(text)
    else:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)
    if a.report:
        with open(a.report, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(report, sort_keys=True, indent=2) + "\n")
    return 1 if report["rejected"] else 0


if __name__ == "__main__":
    sys.exit(main())
