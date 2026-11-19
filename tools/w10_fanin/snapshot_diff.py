#!/usr/bin/env python3
"""W10 J11: diff two CoSessionDirectory snapshots into replay-safe events.

Event > blind timer: a scheduler (not provided here) can run directory.py, then
this diff, and act only on events. Each event has an event_id = sha256 of its
canonical content, so a consumer that has already applied an event can drop
a replay of it.

* both snapshots' index_sha256 are recomputed; a tampered snapshot is refused
* branches: APPEARED / DISAPPEARED (history kept, never erased) / MOVED with
  fast_forward true|false|unknown (optional git ancestry check; a non-fast-
  forward move is flagged FORCE_MOVE)
* envelopes: ADDED / REMOVED / CHANGED (same path, different blob sha256)
* workers: STATE_CHANGED, IDENTITY_ADDED / IDENTITY_REMOVED
* ledger: DISPOSITION_CHANGED per entry_id, ENTRY_ADDED / ENTRY_REMOVED
* scan clock going backwards -> CLOCK_REGRESSION (order not trusted)

Usage:
  python3 snapshot_diff.py OLD.json NEW.json [--check-ancestry] [resolver opts] [--out FILE]
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fanin  # noqa: E402

SNAPSHOT_SCHEMA = "cocivium.w10.session_directory/R0"
SCHEMA = "cocivium.w10.snapshot_diff/R0"
INFORMATIONAL = {"HEADS_TOTAL_CHANGED"}


def snapshot_integrity(s):
    if not isinstance(s, dict) or s.get("schema") != SNAPSHOT_SCHEMA:
        return "SCHEMA_MISMATCH"
    body = {k: v for k, v in s.items() if k != "index_sha256"}
    if s.get("index_sha256") != fanin.sha256_hex(fanin.canon(body)):
        return "INDEX_SHA256_MISMATCH"
    return None


def _event(kind, **fields):
    ev = dict(fields, kind=kind)
    ev["event_id"] = fanin.sha256_hex(fanin.canon(ev))
    return ev


def _branches(snap):
    out = {}
    for r in snap.get("repos", []):
        for b in r.get("branches", []):
            out[(r["repo"], b["branch"])] = b
    return out


def _envelopes(b):
    return {e["path"]: e.get("blob_sha256") for e in b.get("envelopes", []) if "path" in e}


def diff(old, new, resolver=None):
    for name, s in (("old", old), ("new", new)):
        reason = snapshot_integrity(s)
        if reason:
            raise ValueError("%s snapshot rejected: %s" % (name, reason))
    events = []
    t_old, t_new = fanin.parse_utc(old.get("scan_utc")), fanin.parse_utc(new.get("scan_utc"))
    if t_old and t_new and t_new < t_old:
        events.append(_event("CLOCK_REGRESSION", old_scan=old["scan_utc"],
                             new_scan=new["scan_utc"]))

    repos_old = {r["repo"]: r for r in old.get("repos", [])}
    repos_new = {r["repo"]: r for r in new.get("repos", [])}
    for repo in sorted(set(repos_old) | set(repos_new)):
        ro, rn = repos_old.get(repo), repos_new.get(repo)
        if ro is None or rn is None:
            events.append(_event("REPO_ADDED" if ro is None else "REPO_REMOVED", repo=repo))
            continue
        if ro.get("error") != rn.get("error"):
            events.append(_event("REPO_ERROR_CHANGED", repo=repo, old=ro.get("error"),
                                 new=rn.get("error")))
        if ro.get("heads_total") != rn.get("heads_total"):
            events.append(_event("HEADS_TOTAL_CHANGED", repo=repo, old=ro.get("heads_total"),
                                 new=rn.get("heads_total")))

    bo, bn = _branches(old), _branches(new)
    for key in sorted(set(bo) | set(bn)):
        repo, branch = key
        o, n = bo.get(key), bn.get(key)
        if o is None:
            events.append(_event("BRANCH_APPEARED", repo=repo, branch=branch, tip=n["tip"]))
        elif n is None:
            events.append(_event("BRANCH_DISAPPEARED", repo=repo, branch=branch,
                                 last_tip=o["tip"]))
        elif o["tip"] != n["tip"]:
            ff = None
            if resolver is not None:
                ff = resolver.is_ancestor(repo, o["tip"], n["tip"])
            kind = "BRANCH_FORCE_MOVED" if ff is False else "BRANCH_MOVED"
            events.append(_event(kind, repo=repo, branch=branch, old_tip=o["tip"],
                                 new_tip=n["tip"],
                                 fast_forward={True: "true", False: "false"}.get(ff, "unknown")))
        eo = _envelopes(o) if o else {}
        en = _envelopes(n) if n else {}
        for path in sorted(set(eo) | set(en)):
            if path not in eo:
                events.append(_event("ENVELOPE_ADDED", repo=repo, branch=branch, path=path,
                                     blob_sha256=en[path]))
            elif path not in en:
                events.append(_event("ENVELOPE_REMOVED", repo=repo, branch=branch, path=path,
                                     last_blob_sha256=eo[path]))
            elif eo[path] != en[path]:
                events.append(_event("ENVELOPE_CHANGED", repo=repo, branch=branch, path=path,
                                     old=eo[path], new=en[path]))

    wo, wn = old.get("workers", {}), new.get("workers", {})
    for wid in sorted(set(wo) | set(wn)):
        so = (wo.get(wid) or {}).get("state", "UNKNOWN_UNOBSERVED")
        sn = (wn.get(wid) or {}).get("state", "UNKNOWN_UNOBSERVED")
        if so != sn:
            events.append(_event("WORKER_STATE_CHANGED", worker_id=wid, old=so, new=sn))
        io = {fanin.canon(i) for i in (wo.get(wid) or {}).get("identities", [])}
        inn = {fanin.canon(i) for i in (wn.get(wid) or {}).get("identities", [])}
        for i in sorted(inn - io):
            events.append(_event("WORKER_IDENTITY_ADDED", worker_id=wid, identity=json.loads(i)))
        for i in sorted(io - inn):
            events.append(_event("WORKER_IDENTITY_REMOVED", worker_id=wid,
                                 identity=json.loads(i)))

    lo = {e["entry_id"]: e for e in old.get("fanin", {}).get("ledger", {}).get("entries", [])}
    ln = {e["entry_id"]: e for e in new.get("fanin", {}).get("ledger", {}).get("entries", [])}
    for eid in sorted(set(lo) | set(ln)):
        o, n = lo.get(eid), ln.get(eid)
        if o is None:
            events.append(_event("LEDGER_ENTRY_ADDED", entry_id=eid, key=n["key"],
                                 disposition=n["disposition"]))
        elif n is None:
            events.append(_event("LEDGER_ENTRY_REMOVED", entry_id=eid, key=o["key"],
                                 last_disposition=o["disposition"]))
        elif (o["disposition"], o["gate"]) != (n["disposition"], n["gate"]):
            events.append(_event("LEDGER_DISPOSITION_CHANGED", entry_id=eid, key=n["key"],
                                 old=[o["disposition"], o["gate"]],
                                 new=[n["disposition"], n["gate"]]))

    events.sort(key=lambda e: (e["kind"], e["event_id"]))
    out = {
        "schema": SCHEMA,
        "old_index_sha256": old["index_sha256"], "new_index_sha256": new["index_sha256"],
        "old_scan_utc": old.get("scan_utc"), "new_scan_utc": new.get("scan_utc"),
        "ancestry_checked": resolver is not None,
        "event_count": len(events),
        "actionable": any(e["kind"] not in INFORMATIONAL for e in events),
        "events": events,
    }
    out["diff_sha256"] = fanin.sha256_hex(fanin.canon(out))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="diff two CoSessionDirectory snapshots")
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("--check-ancestry", action="store_true",
                    help="classify moved branches as fast-forward or force-moved (fetches)")
    ap.add_argument("--repo-map", action="append", default=[])
    ap.add_argument("--cache-dir", default=None)
    ap.add_argument("--out", default="-")
    a = ap.parse_args(argv)
    with open(a.old, encoding="utf-8") as fh:
        old = json.load(fh)
    with open(a.new, encoding="utf-8") as fh:
        new = json.load(fh)
    res = None
    if a.check_ancestry:
        res = fanin.Resolver(dict(m.partition("=")[::2] for m in a.repo_map), a.cache_dir)
    try:
        out = diff(old, new, res)
    except ValueError as exc:
        sys.stderr.write(str(exc) + "\n")
        return 2
    text = json.dumps(out, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    if a.out == "-":
        sys.stdout.write(text)
    else:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)
    return 0 if not out["actionable"] else 10


if __name__ == "__main__":
    sys.exit(main())
