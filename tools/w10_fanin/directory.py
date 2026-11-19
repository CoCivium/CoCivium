#!/usr/bin/env python3
"""W10 J5: CoSessionDirectory read-only indexer (stdlib only).

For each repo: `git ls-remote --heads`, keep branches matching --branch-regex,
fetch each matching tip read-only into a scratch cache, collect *.envelope.json
at that exact commit, validate them (envelope.py), and fan them in.

UNKNOWN means unobserved, not inactive. GitHub metadata cannot see work that
was never pushed.

Usage:
  python3 directory.py --repo https://github.com/CoCivium/CoCivium [--repo ...]
         [--branch-regex REGEX] [--scan-utc ISO] [--out index.json]
"""
import argparse
import datetime as _dt
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import envelope as E  # noqa: E402
import fanin  # noqa: E402

DEFAULT_BRANCH_REGEX = r"^(claude/w(0[1-9]|10)\b|.*(^|[-/_])w(0[1-9]|10)([-/_]|$))"
ENVELOPE_SUFFIX = ".envelope.json"
MAX_ENVELOPES_PER_BRANCH = 200
MAX_ENVELOPE_BYTES = 256 * 1024


def _heads(resolver, repo):
    local = resolver._local_dir(repo)
    if local:
        # mapped local clone: read refs directly (file:// transport stays disabled)
        rc, out, _ = resolver._git(["-C", local, "for-each-ref",
                                    "--format=%(objectname)\t%(refname)", "refs/heads"])
    else:
        if not fanin.SAFE_REMOTE.match(repo):
            return None, "REPO_URI_REJECTED"
        if resolver.offline:
            return None, "OFFLINE"
        rc, out, _ = resolver._git(["ls-remote", "--heads", "--", repo])
    if rc != 0:
        return None, "TRANSPORT_UNAVAILABLE"
    heads = []
    for line in out.decode("utf-8", "replace").splitlines():
        sha, _, ref = line.partition("\t")
        if ref.startswith("refs/heads/"):
            heads.append((ref[len("refs/heads/"):], sha))
    return sorted(heads), None


def scan_branch(resolver, repo, branch, tip, reader):
    git_dir, full, status, reason = resolver.handle(repo, tip)
    rec = {"branch": branch, "tip": tip, "status": status, "reason": reason, "envelopes": []}
    if status != "OK":
        return rec, []
    ga = resolver._git_dir_args(git_dir)
    rc, out, _ = resolver._git(ga + ["ls-tree", "-r", "-l", full])
    if rc != 0:
        rec.update(status="UNVERIFIED", reason="LS_TREE_FAILED")
        return rec, []
    items = []
    for line in out.decode("utf-8", "replace").splitlines():
        meta, _, path = line.partition("\t")
        parts = meta.split()
        if len(parts) < 4 or parts[1] != "blob" or not path.endswith(ENVELOPE_SUFFIX):
            continue
        size = int(parts[3]) if parts[3].isdigit() else 0
        if size > MAX_ENVELOPE_BYTES:
            rec["envelopes"].append({"path": path, "skipped": "TOO_LARGE"})
            continue
        if len(items) >= MAX_ENVELOPES_PER_BRANCH:
            rec["truncated"] = True
            break
        rc, blob, _ = resolver._git(ga + ["cat-file", "blob", "%s:%s" % (full, path)])
        entry = {"path": path, "blob_sha256": fanin.sha256_hex(blob) if rc == 0 else None,
                 "pinned_uri": "%s@%s:%s" % (repo, full, path)}
        try:
            env = json.loads(blob.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            entry["parse_error"] = True
            rec["envelopes"].append(entry)
            continue
        rec["envelopes"].append(entry)
        items.append((entry["pinned_uri"], env))
    return rec, items


def index(repos, resolver, branch_regex=DEFAULT_BRANCH_REGEX, reader="W10-directory",
          scan_utc=None):
    rx = re.compile(branch_regex)
    out_repos, all_items = [], []
    for repo in sorted(set(repos)):
        heads, err = _heads(resolver, repo)
        r = {"repo": repo, "error": err, "heads_total": None, "branches": []}
        if heads is not None:
            r["heads_total"] = len(heads)
            for branch, tip in heads:
                if rx.search(branch):
                    rec, items = scan_branch(resolver, repo, branch, tip, reader)
                    r["branches"].append(rec)
                    all_items += items
        out_repos.append(r)
    fan = E.envelope_fanin(sorted(all_items, key=lambda it: it[0]), resolver, reader)
    workers = {"W%02d" % i: {"state": "UNKNOWN_UNOBSERVED", "identities": []}
               for i in range(1, 11)}
    for rep in fan["envelope_reports"]:
        wid = rep["identity"][0]
        if rep["valid"] and wid in workers:
            w = workers[wid]
            w["state"] = "OBSERVED"
            w["identities"].append({"session_instance_id": rep["identity"][1],
                                    "cycle_id": rep["identity"][2], "job_id": rep["identity"][3],
                                    "attempt_id": rep["identity"][4],
                                    "supported_state": rep["supported_state"],
                                    "source": rep["input"]})
    for w in workers.values():
        w["identities"].sort(key=fanin.canon)
    result = {
        "schema": "cocivium.w10.session_directory/R0",
        "scan_utc": scan_utc,
        "branch_regex": branch_regex,
        "reader": reader,
        "note": "UNKNOWN means unobserved, not inactive; unpushed work is invisible here",
        # A bounded scan of named repos/branches can never prove completeness.
        "global_completeness": "UNKNOWN",
        "coverage": {"repos_requested": len(set(repos)),
                     "repos_scanned": sum(1 for r in out_repos if r["error"] is None),
                     "branches_matched": sum(len(r["branches"]) for r in out_repos)},
        "repos": out_repos,
        "workers": workers,
        "fanin": fan,
    }
    result["index_sha256"] = fanin.sha256_hex(fanin.canon(result))
    return result


def main(argv=None):
    ap = argparse.ArgumentParser(description="CoSessionDirectory read-only indexer")
    ap.add_argument("--repo", action="append", required=True)
    ap.add_argument("--branch-regex", default=DEFAULT_BRANCH_REGEX)
    ap.add_argument("--reader", default="W10-directory")
    ap.add_argument("--scan-utc", default=None,
                    help="timestamp to record (default: now); pass one for reproducible output")
    ap.add_argument("--repo-map", action="append", default=[])
    ap.add_argument("--cache-dir", default=None)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--out", default="-")
    a = ap.parse_args(argv)
    res = fanin.Resolver(dict(m.partition("=")[::2] for m in a.repo_map), a.cache_dir,
                         a.offline)
    scan = a.scan_utc or _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    result = index(a.repo, res, a.branch_regex, a.reader, scan)
    text = json.dumps(result, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    if a.out == "-":
        sys.stdout.write(text)
    else:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
