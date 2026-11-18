#!/usr/bin/env python3
"""W10 FANIN R0: deterministic receipt fan-in (stdlib only).

Merges CoClaudeTen worker receipts into one ledger JSON.

* dedup key = (scope, source_hash, output_sha256)
* conflicting dispositions under one key are kept side by side, never
  resolved by majority (CONFLICT_HELD)
* FALSE_RECEIPT when output_uri@sha does not resolve or its blob hash
  does not match output_sha256 (git ls-remote / fetch / cat-file)
* independent validations = connected components of validating receipts
  linked by a shared reviewer_identity or a shared source_uri
* stale writes: within a scope, source commits that are git ancestors of
  another receipt's source commit are STALE (receipt utc is a weak fallback)

The merger never writes to any repository. Remote objects are fetched
read-only into a scratch cache directory.

Usage:
  python3 fanin.py RECEIPT.json [DIR ...] [--repo-map URI=PATH] [--offline]
                   [--min-independent 3] [--out ledger.json]
"""
import argparse
import datetime as _dt
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile

SCHEMA = "cocivium.w10.fanin.ledger/R0"
FIELDS = (
    "worker_id", "scope", "source_uri", "source_hash_or_unknown", "output_uri",
    "output_sha256", "tests", "reviewer_identity", "authority", "collisions",
    "disposition", "next_gate", "utc",
)
UNKNOWN = "unknown"
VALIDATING = frozenset({
    "ACCEPT", "ACCEPTED", "PASS", "PASSED", "VALIDATED", "VALIDATE",
    "APPROVE", "APPROVED", "CONFIRM", "CONFIRMED",
})
DEFAULT_MIN_INDEPENDENT = 3
# Optional fields beyond the 13-field contract that link reviews into one lineage
# (CoLanding R0: "three reviews from one provider/session lineage are not three").
LINEAGE_FIELDS = ("reviewer_lineage", "session_instance_id")

GH_BLOB = re.compile(
    r"^https://github\.com/(?P<owner>[^/]+)/(?P<repo>[^/]+)/(?:blob|tree)/"
    r"(?P<rev>[0-9a-fA-F]{7,64})/(?P<path>.+)$")
PINNED = re.compile(r"^(?P<repo>.+)@(?P<rev>[0-9a-fA-F]{7,64}):(?P<path>.+)$")
HEX = re.compile(r"^[0-9a-f]+$")
# Remote repos must be plain https URLs; anything else (leading "-", ext::, file://,
# ssh, local paths) is refused unless explicitly mapped with --repo-map.
SAFE_REMOTE = re.compile(r"^https://[A-Za-z0-9.-]+(?::[0-9]+)?/[A-Za-z0-9._~/-]+$")
GIT_SAFE_CONFIG = ["-c", "protocol.allow=never", "-c", "protocol.https.allow=always",
                   "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null"]


# ---------------------------------------------------------------- helpers
def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def sha256_hex(data):
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def norm_text(value):
    if value is None:
        return UNKNOWN
    if isinstance(value, (list, dict)):
        return value
    s = str(value).strip()
    return UNKNOWN if s.lower() in ("", "unknown", "none", "null", "n/a") else s


def norm_hash(value):
    s = norm_text(value)
    if not isinstance(s, str) or s == UNKNOWN:
        return UNKNOWN
    s = s.lower()
    for prefix in ("sha256:", "sha256-", "sha1:", "git:"):
        if s.startswith(prefix):
            s = s[len(prefix):]
    return s


def parse_utc(value):
    if not isinstance(value, str) or value == UNKNOWN:
        return None
    s = value.strip().replace("Z", "+00:00")
    try:
        t = _dt.datetime.fromisoformat(s)
    except ValueError:
        return None
    if t.tzinfo is None:
        t = t.replace(tzinfo=_dt.timezone.utc)
    return t.astimezone(_dt.timezone.utc)


def parse_pinned_uri(uri):
    """Return (repo, rev, path) or None.  Accepts REPO@SHA:PATH and GitHub blob URLs."""
    if not isinstance(uri, str) or uri == UNKNOWN:
        return None
    m = GH_BLOB.match(uri)
    if m:
        return ("https://github.com/%s/%s" % (m["owner"], m["repo"]),
                m["rev"].lower(), m["path"])
    m = PINNED.match(uri)
    if m:
        return (m["repo"], m["rev"].lower(), m["path"])
    return None


def normalize_receipt(raw):
    gaps = [f for f in FIELDS if f not in raw]
    r = {f: norm_text(raw.get(f)) for f in FIELDS}
    for f in LINEAGE_FIELDS:
        if f in raw:
            r[f] = norm_text(raw.get(f))
    r["source_hash_or_unknown"] = norm_hash(raw.get("source_hash_or_unknown"))
    r["output_sha256"] = norm_hash(raw.get("output_sha256"))
    if isinstance(r["disposition"], str):
        r["disposition"] = r["disposition"].upper()
    extras = sorted(k for k in raw if k not in FIELDS and k not in LINEAGE_FIELDS)
    return r, gaps, extras


# ---------------------------------------------------------------- git resolver
class Resolver:
    """Read-only resolution of pinned git URIs."""

    def __init__(self, repo_map=None, cache_dir=None, offline=False, timeout=90,
                 allow_local_paths=False):
        self.repo_map = dict(repo_map or {})
        self.allow_local_paths = allow_local_paths
        self.cache_dir = cache_dir or os.path.join(tempfile.gettempdir(), "w10_fanin_cache")
        self.offline = offline
        self.timeout = timeout
        self._memo = {}
        self._handles = {}
        self.env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_ASKPASS="true")

    def _git(self, args, cwd=None):
        try:
            p = subprocess.run(["git"] + GIT_SAFE_CONFIG + args, cwd=cwd, capture_output=True,
                               timeout=self.timeout, env=self.env)
            return p.returncode, p.stdout, p.stderr.decode("utf-8", "replace")
        except (OSError, subprocess.TimeoutExpired) as exc:
            return 255, b"", str(exc)

    def _local_dir(self, repo):
        path = self.repo_map.get(repo)
        if path is None and self.allow_local_paths and os.path.isabs(repo) \
                and os.path.isdir(repo):
            path = repo
        if path is None:
            return None
        rc, _, _ = self._git(["-C", path, "rev-parse", "--git-dir"])
        return path if rc == 0 else None

    def handle(self, repo, rev):
        """Return (git_dir, full_sha, status, reason) for a commit, fetching if needed."""
        memo_key = (repo, rev)
        if memo_key in self._handles:
            return self._handles[memo_key]
        out = self._handle(repo, rev)
        self._handles[memo_key] = out
        return out

    def _handle(self, repo, rev):
        local = self._local_dir(repo)
        if local:
            rc, out, _ = self._git(["-C", local, "rev-parse", "--verify", "--quiet",
                                    rev + "^{commit}"])
            if rc != 0:
                return (local, None, "FALSE_RECEIPT", "COMMIT_NOT_FOUND")
            return (local, out.decode().strip(), "OK", None)
        if not SAFE_REMOTE.match(repo):
            if os.path.isabs(repo) and not repo.startswith("-") and "::" not in repo:
                # a path on someone's machine is not independently checkable here
                return (None, None, "UNVERIFIED", "LOCAL_PATH_NOT_ALLOWED")
            return (None, None, "FALSE_RECEIPT", "REPO_URI_REJECTED")
        if self.offline:
            return (None, None, "UNVERIFIED", "OFFLINE_REMOTE_NOT_CHECKED")
        rc, out, err = self._git(["ls-remote", "--", repo])
        if rc != 0:
            return (None, None, "UNVERIFIED", "TRANSPORT_UNAVAILABLE")
        full = rev
        if len(rev) < 40:
            tips = sorted({ln.split("\t")[0] for ln in out.decode().splitlines()
                           if ln.split("\t")[0].startswith(rev)})
            if len(tips) != 1:
                return (None, None, "UNVERIFIED", "SHORT_SHA_NOT_RESOLVABLE_REMOTELY")
            full = tips[0]
        cache = os.path.join(self.cache_dir, sha256_hex(repo)[:16] + ".git")
        if not os.path.isdir(cache):
            os.makedirs(self.cache_dir, exist_ok=True)
            self._git(["init", "-q", "--bare", cache])
        rc, _, _ = self._git(["--git-dir", cache, "cat-file", "-e", full + "^{commit}"])
        if rc != 0:
            rc, _, _ = self._git(["--git-dir", cache, "fetch", "-q", "--no-tags",
                                  "--depth=50", "--", repo, full])
            if rc != 0:
                # remote answered ls-remote but would not serve the commit
                return (None, None, "FALSE_RECEIPT", "COMMIT_NOT_FOUND")
        return (cache, full, "OK", None)

    def _git_dir_args(self, git_dir):
        return ["--git-dir", git_dir] if git_dir.endswith(".git") and \
            os.path.isfile(os.path.join(git_dir, "HEAD")) else ["-C", git_dir]

    def resolve_blob(self, uri):
        """Resolve REPO@SHA:PATH -> dict(status, reason, commit, blob_sha256)."""
        if uri in self._memo:
            return self._memo[uri]
        res = self._resolve_blob(uri)
        self._memo[uri] = res
        return res

    def _resolve_blob(self, uri):
        parsed = parse_pinned_uri(uri)
        if parsed is None:
            return {"status": "FALSE_RECEIPT", "reason": "URI_NOT_PINNED_OR_MALFORMED"}
        repo, rev, path = parsed
        git_dir, full, status, reason = self.handle(repo, rev)
        if status != "OK":
            return {"status": status, "reason": reason, "repo": repo, "rev": rev}
        ga = self._git_dir_args(git_dir)
        rc, out, _ = self._git(ga + ["cat-file", "blob", "%s:%s" % (full, path)])
        if rc != 0:
            return {"status": "FALSE_RECEIPT", "reason": "PATH_NOT_FOUND_AT_COMMIT",
                    "repo": repo, "commit": full, "path": path}
        return {"status": "OK", "reason": None, "repo": repo, "commit": full,
                "path": path, "blob_sha256": sha256_hex(out)}

    def is_ancestor(self, repo, a, b):
        """True/False if commit a is an ancestor of b in repo; None if unknown."""
        ga_dir, fa, sa, _ = self.handle(repo, a)
        gb_dir, fb, sb, _ = self.handle(repo, b)
        if sa != "OK" or sb != "OK" or ga_dir != gb_dir:
            return None
        rc, _, _ = self._git(self._git_dir_args(ga_dir) +
                             ["merge-base", "--is-ancestor", fa, fb])
        if rc == 0:
            return True
        if rc == 1:
            return False
        return None


# ---------------------------------------------------------------- loading
def load_inputs(paths):
    """Return list of (label, raw_receipt) in deterministic order."""
    files = []
    for p in paths:
        if os.path.isdir(p):
            for root, _, names in os.walk(p):
                files += [os.path.join(root, n) for n in names if n.endswith(".json")]
        else:
            files.append(p)
    items = []
    for f in sorted(files):
        with open(f, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        if isinstance(data, dict) and isinstance(data.get("receipts"), list):
            data = data["receipts"]
        if isinstance(data, dict):
            data = [data]
        for i, raw in enumerate(data):
            items.append(("%s#%d" % (os.path.basename(f), i), raw))
    return items


# ---------------------------------------------------------------- merge
class _UF:
    def __init__(self, n):
        self.p = list(range(n))

    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[max(ra, rb)] = min(ra, rb)


def independent_groups(recs):
    """Components of receipts linked by shared reviewer_identity or source_uri.

    Receipts with an unknown reviewer cannot count as an independent validation.
    """
    recs = [r for r in recs if r["receipt"]["reviewer_identity"] != UNKNOWN]
    uf = _UF(len(recs))
    seen = {}
    for i, r in enumerate(recs):
        rc = r["receipt"]
        tags = [("reviewer", rc["reviewer_identity"]), ("source", rc["source_uri"])]
        tags += [(f, rc[f]) for f in LINEAGE_FIELDS if f in rc]
        for tag in tags:
            if tag[1] == UNKNOWN:
                continue
            if tag in seen:
                uf.union(i, seen[tag])
            else:
                seen[tag] = i
    comps = {}
    for i, r in enumerate(recs):
        comps.setdefault(uf.find(i), []).append(r["receipt_id"])
    return sorted(sorted(c) for c in comps.values())


def order_sources(scope_recs, resolver):
    """Classify source hashes in one scope as CURRENT / STALE / FORK."""
    by_hash = {}
    for r in scope_recs:
        h = r["receipt"]["source_hash_or_unknown"]
        if h == UNKNOWN:
            continue
        by_hash.setdefault(h, []).append(r)
    hashes = sorted(by_hash)
    result = {"basis": "single_source", "current": hashes, "stale": [], "fork": False}
    if len(hashes) <= 1:
        if not hashes:
            result["basis"] = "no_known_source_hash"
        return result

    # Prefer git ancestry of source commits.
    commits = {}
    for h in hashes:
        cands = set()
        for r in by_hash[h]:
            parsed = parse_pinned_uri(r["receipt"]["source_uri"])
            if parsed:
                cands.add((parsed[0], parsed[1]))
        commits[h] = sorted(cands)[0] if len(cands) == 1 else None
    ancestry_ok = all(commits[h] is not None for h in hashes) and \
        len({commits[h][0] for h in hashes}) == 1
    dominated = set()
    if ancestry_ok:
        repo = commits[hashes[0]][0]
        for a in hashes:
            for b in hashes:
                if a == b:
                    continue
                anc = resolver.is_ancestor(repo, commits[a][1], commits[b][1])
                if anc is None:
                    ancestry_ok = False
                    break
                same = resolver.is_ancestor(repo, commits[b][1], commits[a][1])
                if anc and not same:
                    dominated.add(a)
            if not ancestry_ok:
                break
    if ancestry_ok:
        current = [h for h in hashes if h not in dominated]
        result.update(basis="git_ancestry_of_source_commit", current=current,
                      stale=sorted(dominated), fork=len(current) > 1)
        return result

    # Weak fallback: latest receipt utc per source hash.
    latest = {}
    for h in hashes:
        ts = [parse_utc(r["receipt"]["utc"]) for r in by_hash[h]]
        ts = [t for t in ts if t is not None]
        latest[h] = max(ts) if ts else None
    if any(v is None for v in latest.values()):
        result.update(basis="undetermined", current=hashes, stale=[], fork=True)
        return result
    top = max(latest.values())
    current = [h for h in hashes if latest[h] == top]
    result.update(basis="receipt_utc_weak", current=current,
                  stale=sorted(h for h in hashes if h not in current),
                  fork=len(current) > 1)
    return result


def verify(receipt, resolver):
    out_uri = receipt["output_uri"]
    claimed = receipt["output_sha256"]
    if not isinstance(out_uri, str) or out_uri == UNKNOWN:
        return {"status": "FALSE_RECEIPT", "reason": "OUTPUT_URI_MISSING"}
    if claimed == UNKNOWN or not HEX.match(claimed) or len(claimed) != 64:
        return {"status": "FALSE_RECEIPT", "reason": "OUTPUT_SHA256_MISSING_OR_MALFORMED"}
    res = dict(resolver.resolve_blob(out_uri))
    if res["status"] == "OK":
        if res["blob_sha256"] != claimed:
            res.update(status="FALSE_RECEIPT", reason="HASH_MISMATCH")
        else:
            res.update(status="VERIFIED")
    return res


def merge(items, resolver, min_independent=DEFAULT_MIN_INDEPENDENT):
    # 1. normalize and collapse exact duplicates
    unique = {}
    rejected = []
    for item in items:
        # (label, raw) or (label, raw, meta); meta carries contract_gaps/extra_fields
        # from an earlier ledger so a re-merge loses nothing (replay-safe).
        label, raw = item[0], item[1]
        meta = item[2] if len(item) > 2 and isinstance(item[2], dict) else {}
        if not isinstance(raw, dict):
            rejected.append(label)
            continue
        rec, gaps, extras = normalize_receipt(raw)
        rid = sha256_hex(canon(rec))
        u = unique.setdefault(rid, {"receipt_id": rid, "receipt": rec,
                                    "contract_gaps": set(), "extra_fields": set(),
                                    "occurrences": set()})
        u["contract_gaps"].update(gaps, meta.get("contract_gaps", ()))
        u["extra_fields"].update(extras, meta.get("extra_fields", ()))
        u["occurrences"].add(label)
    recs = [unique[k] for k in sorted(unique)]
    for r in recs:
        r["occurrences"] = sorted(r["occurrences"])
        r["contract_gaps"] = [f for f in FIELDS if f in r["contract_gaps"]]
        r["extra_fields"] = sorted(r["extra_fields"])
        r["verification"] = verify(r["receipt"], resolver)

    # 2. stale/fork analysis per scope, verified receipts only
    scopes = {}
    for r in recs:
        if r["verification"]["status"] == "VERIFIED":
            scopes.setdefault(r["receipt"]["scope"], []).append(r)
    scope_info = {s: order_sources(v, resolver) for s, v in sorted(scopes.items())}

    # 3. group by dedup key
    groups = {}
    for r in recs:
        rc = r["receipt"]
        key = (rc["scope"], rc["source_hash_or_unknown"], rc["output_sha256"])
        groups.setdefault(key, []).append(r)

    entries = []
    for key in sorted(groups, key=lambda k: canon(list(k))):
        members = groups[key]
        scope, src, out = key
        flags = set()
        live = [m for m in members if m["verification"]["status"] != "FALSE_RECEIPT"]
        verified = [m for m in members if m["verification"]["status"] == "VERIFIED"]
        if any(len(m["occurrences"]) > 1 for m in members):
            flags.add("DUPLICATE_RECEIPT_COLLAPSED")
        if len(members) > 1:
            flags.add("DUPLICATE_KEY")
        if len(live) < len(members):
            flags.add("FALSE_RECEIPT_PRESENT")
        if any(m["verification"]["status"] == "UNVERIFIED" for m in members):
            flags.add("UNVERIFIED_PRESENT")
        if any(m["contract_gaps"] for m in members):
            flags.add("CONTRACT_GAPS")
        if src == UNKNOWN:
            flags.add("SOURCE_HASH_UNKNOWN")

        positions = {}
        for m in members:
            d = m["receipt"]["disposition"]
            d = d if isinstance(d, str) else canon(d)
            positions.setdefault(d, []).append(m)
        position_list = []
        for d in sorted(positions):
            ms = positions[d]
            position_list.append({
                "disposition": d,
                "receipt_count": len(ms),
                "counted": any(m["verification"]["status"] != "FALSE_RECEIPT" for m in ms),
                "receipts": [{"receipt_id": m["receipt_id"],
                              "worker_id": m["receipt"]["worker_id"],
                              "reviewer_identity": m["receipt"]["reviewer_identity"],
                              "verification": m["verification"]["status"]} for m in ms],
            })
        live_dispositions = sorted({p["disposition"] for p in position_list if p["counted"]})

        validators = [m for m in verified if m["receipt"]["disposition"] in VALIDATING]
        vgroups = independent_groups(validators)
        n_indep = len(vgroups)

        info = scope_info.get(scope)
        if info and src in info["stale"]:
            flags.add("STALE_SOURCE")
        if info and info["fork"] and src in info["current"]:
            flags.add("SOURCE_FORK")

        if not live:
            disposition, gate = "FALSE_RECEIPT", "BLOCKED_FALSE_RECEIPT"
        elif not verified:
            disposition, gate = "HOLD_UNVERIFIED", "HOLD_VERIFY_OUTPUT"
        elif "STALE_SOURCE" in flags:
            disposition, gate = "STALE", "SUPERSEDED_BY_NEWER_SOURCE"
        elif len(live_dispositions) > 1:
            flags.add("CONFLICT")
            if any(d not in VALIDATING for d in live_dispositions):
                flags.add("MINORITY_OBJECTION_RETAINED")
            disposition, gate = "CONFLICT_HELD", "HOLD_HUMAN_OR_ELECTED_ARBITER"
        elif "SOURCE_FORK" in flags:
            disposition, gate = "HOLD_SOURCE_FORK", "HOLD_RECONCILE_SOURCE"
        elif live_dispositions[0] in VALIDATING:
            if n_indep >= min_independent:
                disposition, gate = live_dispositions[0], "MET_%d_INDEPENDENT" % min_independent
            else:
                disposition = "HOLD_INSUFFICIENT_VALIDATION"
                gate = "HOLD_NEED_%d_INDEPENDENT_HAVE_%d" % (min_independent, n_indep)
        else:
            disposition, gate = live_dispositions[0], "AS_REPORTED"

        entries.append({
            "entry_id": sha256_hex(canon(list(key))),
            "key": {"scope": scope, "source_hash": src, "output_sha256": out},
            "disposition": disposition,
            "gate": gate,
            "flags": sorted(flags),
            "positions": position_list,
            "independent_validations": n_indep,
            "validation_groups": vgroups,
            "receipts": [{
                "receipt_id": m["receipt_id"],
                "occurrences": m["occurrences"],
                "verification": m["verification"],
                "contract_gaps": m["contract_gaps"],
                "extra_fields": m["extra_fields"],
                "receipt": m["receipt"],
            } for m in members],
        })

    counts = {}
    for e in entries:
        counts[e["disposition"]] = counts.get(e["disposition"], 0) + 1
    ledger = {
        "schema": SCHEMA,
        "producer": "W10 FANIN tools/w10_fanin/fanin.py",
        "policy": {
            "dedup_key": ["scope", "source_hash_or_unknown", "output_sha256"],
            "conflict_resolution": "none; all positions retained side by side",
            "independence": "components linked by shared reviewer_identity, source_uri, "
                            "or optional reviewer_lineage / session_instance_id",
            "min_independent_validations": min_independent,
            "validating_dispositions": sorted(VALIDATING),
        },
        "input_occurrences": sum(len(r["occurrences"]) for r in recs),
        "unique_receipts": len(recs),
        "rejected_inputs": sorted(rejected),
        "inputs_digest": sha256_hex(canon(sorted(unique))),
        "scopes": scope_info,
        "false_receipts": sorted(r["receipt_id"] for r in recs
                                 if r["verification"]["status"] == "FALSE_RECEIPT"),
        "disposition_counts": dict(sorted(counts.items())),
        "entries": entries,
    }
    ledger["ledger_sha256"] = sha256_hex(canon(ledger))
    return ledger


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("inputs", nargs="+", help="receipt JSON files or directories")
    ap.add_argument("--repo-map", action="append", default=[],
                    help="URI=LOCAL_GIT_PATH, resolve URI from a local clone")
    ap.add_argument("--cache-dir", default=None)
    ap.add_argument("--offline", action="store_true",
                    help="do not contact remotes; remote outputs become UNVERIFIED")
    ap.add_argument("--allow-local-paths", action="store_true",
                    help="let receipts name absolute local repo paths (off by default)")
    ap.add_argument("--min-independent", type=int, default=DEFAULT_MIN_INDEPENDENT)
    ap.add_argument("--out", default="-")
    a = ap.parse_args(argv)
    repo_map = {}
    for m in a.repo_map:
        uri, _, path = m.partition("=")
        repo_map[uri] = path
    resolver = Resolver(repo_map, a.cache_dir, a.offline,
                        allow_local_paths=a.allow_local_paths)
    ledger = merge(load_inputs(a.inputs), resolver, a.min_independent)
    text = json.dumps(ledger, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    if a.out == "-":
        sys.stdout.write(text)
    else:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
