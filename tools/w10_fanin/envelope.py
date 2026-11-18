#!/usr/bin/env python3
"""W10 J3: CoLanding R0 envelope validator and envelope fan-in (stdlib only).

Implements the checks in docs/CoOps/COSESSIONMESH_COLANDING_CONTRACT_R0.md
(candidate/copre-cof2b-release-rail-20261118 @ 2f8b5d2c):

* required fields and types; worker_id in W01..W10
* CoSHAT: envelope_sha256 = sha256(canonical JSON minus envelope_sha256/signature)
* landing state: a worker's own assertion is PREPARED at most; SOURCE_VISIBLE /
  HASH_VERIFIED only by this reader's own git readback of output_refs;
  RECEIVER_READBACK / INTEGRATED are never granted from envelope text
* signature without a verified key registry -> UNVERIFIED; gated kinds without
  authority_ref -> HOLD even when signed
* secrets / tokens / private keys anywhere -> REJECT; personal identifiers in a
  public envelope -> REJECT
* self-review never counts; reviewer_ids in a work envelope are claims only,
  independent validation comes from separate kind=review envelopes
* identity = (worker_id, session_instance_id, cycle_id, job_id, attempt_id);
  same worker in different sessions is never merged; superseded attempts are
  retained as OBSOLETE

Usage:
  python3 envelope.py validate ENVELOPES... [--reader ID] [resolver options]
  python3 envelope.py fanin    ENVELOPES... [--out ledger.json] [resolver options]
  python3 envelope.py seal     ENVELOPE.json      # print with envelope_sha256 filled
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fanin  # noqa: E402

SCHEMA_VERSION = "CoLanding.Envelope.R0"
REQUIRED = (
    "schema_version", "worker_id", "session_instance_id", "cycle_id", "job_id",
    "attempt_id", "object_id", "kind", "input_refs", "output_refs", "dependency_ids",
    "produced_utc", "claimed_actor", "evidence", "tests", "disposition",
    "authority_ref_or_null", "reviewer_ids", "collision_scope", "successor_job_ids",
    "hold_reason_or_null", "privacy_class",
)
LIST_FIELDS = ("input_refs", "output_refs", "dependency_ids", "evidence", "tests",
               "reviewer_ids", "successor_job_ids")
NULLABLE = ("authority_ref_or_null", "hold_reason_or_null")
EXCLUDED_FROM_HASH = ("envelope_sha256", "signature")
WORKER_ID = re.compile(r"^W(0[1-9]|10)$")
PRIVACY_CLASSES = ("public", "internal", "private")
GATED_KINDS = ("merge", "publish", "deploy", "dns", "credential", "payment",
               "authority_change", "destructive", "release")
STATES = ("PREPARED", "SOURCE_VISIBLE", "HASH_VERIFIED", "RECEIVER_READBACK", "INTEGRATED")
CLAIM_LEVEL = {"PREPARED": 0, "LOCAL_ONLY": 0, "SOURCE_VISIBLE": 1, "PUSHED": 1,
               "HASH_VERIFIED": 2, "RECEIVER_READBACK": 3, "LANDED": 3, "ACK": 3,
               "ACKNOWLEDGED": 3, "CUSTODY": 3, "INTEGRATED": 4, "MERGED": 4}
SECRET_PATTERNS = (
    ("github_token", re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})")),
    ("anthropic_key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{10,}")),
    ("openai_key", re.compile(r"\bsk-(proj-)?[A-Za-z0-9]{20,}")),
    ("aws_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private_key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("bearer", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/=-]{16,}")),
    ("password_assignment", re.compile(r"(?i)\b(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*\S{6,}")),
    ("url_credentials", re.compile(r"https?://[^/\s:@]+:[^/\s@]+@")),
)
PERSONAL_PATTERNS = (
    ("email", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("phone", re.compile(r"(?<![\w-])\+\d[\d ()-]{8,}\d\b")),
    ("windows_user_path", re.compile(r"(?i)[A-Z]:\\Users\\[^\\\s]+")),
    ("posix_home_path", re.compile(r"/(home|Users)/[^/\s]+/")),
)
HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def coshat(env):
    body = {k: v for k, v in env.items() if k not in EXCLUDED_FROM_HASH}
    return fanin.sha256_hex(fanin.canon(body))


def seal(env):
    out = {k: v for k, v in env.items() if k != "envelope_sha256"}
    out["envelope_sha256"] = coshat(out)
    return out


def _strings(obj, path="$"):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k in sorted(obj):
            yield from _strings(k, path + ".<key>")
            yield from _strings(obj[k], "%s.%s" % (path, k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from _strings(v, "%s[%d]" % (path, i))


def _ref_ok(ref, allow_unknown):
    if not isinstance(ref, dict) or not isinstance(ref.get("uri"), str) or not ref["uri"]:
        return False
    h = fanin.norm_hash(ref.get("sha256_or_commit"))
    if h == fanin.UNKNOWN:
        return allow_unknown
    return bool(HEX40.match(h) or HEX64.match(h))


def readback(ref, resolver):
    """This reader's own check of one output ref -> (state, detail)."""
    uri = ref.get("uri", "")
    h = fanin.norm_hash(ref.get("sha256_or_commit"))
    parsed = fanin.parse_pinned_uri(uri)
    if parsed is None:
        return "PREPARED", {"reason": "OUTPUT_URI_NOT_PINNED"}
    if HEX64.match(h):
        v = resolver.resolve_blob(uri)
        if v["status"] == "OK" and v.get("blob_sha256") == h:
            return "HASH_VERIFIED", {"commit": v["commit"], "path": v["path"]}
        if v["status"] == "OK":
            return "PREPARED", {"reason": "HASH_MISMATCH", "observed": v.get("blob_sha256")}
        return "PREPARED", {"reason": v.get("reason"), "status": v["status"]}
    # commit-only ref: the commit SHA must equal the pinned rev and exist
    repo, rev, _ = parsed
    if HEX40.match(h) and not h.startswith(rev):
        return "PREPARED", {"reason": "REF_SHA_DIFFERS_FROM_URI_REV"}
    _, full, status, reason = resolver.handle(repo, rev)
    if status == "OK" and (not HEX40.match(h) or full == h):
        return "SOURCE_VISIBLE", {"commit": full, "note": "commit visible; no content sha256"}
    return "PREPARED", {"reason": reason, "status": status}


def validate(env, resolver, reader="W10"):
    """Return a validation report dict for one envelope (never raises)."""
    errors, holds, flags = [], [], []
    if not isinstance(env, dict):
        return {"object_id": None, "identity": [None] * 5, "envelope_sha256_computed": None,
                "valid": False, "errors": ["NOT_AN_OBJECT"], "holds": [], "flags": [],
                "privacy_findings": [], "supported_state": "PREPARED", "readback": [],
                "reader": reader}
    missing = [f for f in REQUIRED if f not in env]
    if missing:
        errors.append("MISSING_FIELDS:" + ",".join(missing))
    if env.get("schema_version") != SCHEMA_VERSION:
        errors.append("SCHEMA_VERSION")
    if not WORKER_ID.match(str(env.get("worker_id", ""))):
        errors.append("WORKER_ID_NOT_W01_W10")
    for f in ("session_instance_id", "cycle_id", "job_id", "attempt_id", "object_id",
              "kind", "claimed_actor", "collision_scope", "disposition"):
        if f in env and (not isinstance(env[f], str) or not env[f].strip()):
            errors.append("EMPTY_OR_NON_STRING:" + f)
    for f in LIST_FIELDS:
        if f in env and not isinstance(env[f], list):
            errors.append("NOT_A_LIST:" + f)
    for f in NULLABLE:
        if f in env and env[f] is not None and not isinstance(env[f], str):
            errors.append("NOT_STRING_OR_NULL:" + f)
    if fanin.parse_utc(env.get("produced_utc")) is None:
        errors.append("PRODUCED_UTC_UNPARSEABLE")
    if env.get("privacy_class") not in PRIVACY_CLASSES:
        errors.append("PRIVACY_CLASS")
    ins = env.get("input_refs") if isinstance(env.get("input_refs"), list) else []
    outs = env.get("output_refs") if isinstance(env.get("output_refs"), list) else []
    if any(not _ref_ok(r, True) for r in ins):
        errors.append("INPUT_REF_MALFORMED")
    if not outs:
        errors.append("NO_OUTPUT_REFS")
    if any(not _ref_ok(r, False) for r in outs):
        errors.append("OUTPUT_REF_MALFORMED_OR_UNKNOWN_HASH")

    # CoSHAT
    declared = env.get("envelope_sha256")
    computed = coshat(env)
    if declared is None:
        flags.append("UNSEALED")
    elif fanin.norm_hash(declared) != computed:
        errors.append("ENVELOPE_SHA256_MISMATCH")

    # privacy
    privacy = []
    for path, s in _strings(env):
        for name, rx in SECRET_PATTERNS:
            if rx.search(s):
                privacy.append({"path": path, "class": "secret:" + name})
        if env.get("privacy_class") == "public":
            for name, rx in PERSONAL_PATTERNS:
                if rx.search(s) and not path.endswith(".uri"):
                    privacy.append({"path": path, "class": "personal:" + name})
    if privacy:
        errors.append("PRIVACY_REJECT")

    # authority / signatures
    if "signature" in env:
        flags.append("SIGNATURE_UNVERIFIED_NO_KEY_REGISTRY")
    kind = str(env.get("kind", "")).lower()
    if any(g in kind for g in GATED_KINDS) and not env.get("authority_ref_or_null"):
        holds.append("GATED_KIND_WITHOUT_AUTHORITY" +
                     ("_SIGNED_STILL_HOLD" if "signature" in env else ""))
    if env.get("authority_ref_or_null"):
        flags.append("AUTHORITY_REF_CLAIMED_NOT_VERIFIED")
    if env.get("hold_reason_or_null"):
        holds.append("DECLARED_HOLD:" + str(env["hold_reason_or_null"])[:120])

    # reviewers
    actor = env.get("claimed_actor")
    rids = env.get("reviewer_ids") if isinstance(env.get("reviewer_ids"), list) else []
    if any(r in (actor, env.get("worker_id")) for r in rids):
        flags.append("SELF_REVIEW_EXCLUDED")
    if kind == "review" and actor != env.get("worker_id"):
        flags.append("REVIEW_ACTOR_WORKER_MISMATCH_NOT_COUNTED")
    if rids and kind != "review":
        flags.append("REVIEWER_IDS_ARE_CLAIMS_ONLY")

    # landing state from this reader's own readback (never from envelope text)
    states, details = [], []
    if not errors:
        for r in outs:
            st, det = readback(r, resolver)
            states.append(st)
            details.append(dict(det, uri=r.get("uri"), state=st))
    supported = min(states, key=STATES.index) if states else "PREPARED"
    if actor == reader:
        flags.append("READER_IS_PRODUCER_NOT_INDEPENDENT")
        supported = "PREPARED"
    claim = str(env.get("disposition", "")).upper()
    claimed_level = max((lvl for word, lvl in CLAIM_LEVEL.items()
                         if re.search(r"\b%s\b" % word, claim)), default=None)
    if claimed_level is not None and claimed_level > STATES.index(supported):
        flags.append("OVERCLAIM:%s>%s" % (claim, supported))
    return {
        "object_id": env.get("object_id"),
        "identity": [env.get(k) for k in ("worker_id", "session_instance_id", "cycle_id",
                                         "job_id", "attempt_id")],
        "envelope_sha256_computed": computed,
        "valid": not errors,
        "errors": sorted(errors),
        "holds": sorted(holds),
        "flags": sorted(flags),
        "privacy_findings": privacy,
        "supported_state": supported,
        "readback": details,
        "reader": reader,
    }


def supersession(envs_reports):
    """Mark earlier attempts of the same (worker, session, cycle, job) OBSOLETE."""
    by_job = {}
    for env, rep in envs_reports:
        if rep["valid"]:
            by_job.setdefault(tuple(rep["identity"][:4]), []).append((env, rep))
    for _, group in by_job.items():
        attempts = sorted({e["attempt_id"] for e, _ in group})
        if len(attempts) < 2:
            continue
        latest = max(group, key=lambda er: (fanin.parse_utc(er[0]["produced_utc"]),
                                            er[0]["attempt_id"]))[0]["attempt_id"]
        for env, rep in group:
            if env["attempt_id"] != latest:
                rep["flags"] = sorted(set(rep["flags"]) | {"OBSOLETE_SUPERSEDED_ATTEMPT"})
    by_wj = {}
    for env, rep in envs_reports:
        if rep["valid"]:
            by_wj.setdefault((env["worker_id"], env["job_id"]), set()).add(
                env["session_instance_id"])
    for env, rep in envs_reports:
        if rep["valid"] and len(by_wj[(env["worker_id"], env["job_id"])]) > 1:
            rep["flags"] = sorted(set(rep["flags"]) | {"PARALLEL_SESSIONS_SAME_JOB"})


def _producers(pairs):
    """(collision_scope, output sha256) -> actors/workers that produced it (non-review)."""
    prod = {}
    for env, rep in pairs:
        if rep["valid"] and env["kind"].lower() != "review":
            for ref in env["output_refs"]:
                k = (env["collision_scope"], fanin.norm_hash(ref.get("sha256_or_commit")))
                prod.setdefault(k, set()).update({env["claimed_actor"], env["worker_id"]})
    return prod


def mark_self_reviews(pairs):
    prod = _producers(pairs)
    for env, rep in pairs:
        if rep["valid"] and env["kind"].lower() == "review":
            for ref in env["output_refs"]:
                k = (env["collision_scope"], fanin.norm_hash(ref.get("sha256_or_commit")))
                if prod.get(k, set()) & {env["claimed_actor"], env["worker_id"]}:
                    rep["flags"] = sorted(set(rep["flags"]) | {"SELF_REVIEW_EXCLUDED"})


def to_receipts(env, rep):
    """Adapt a validated envelope to fan-in receipts (one per sha256 output ref)."""
    if not rep["valid"] or "OBSOLETE_SUPERSEDED_ATTEMPT" in rep["flags"]:
        return []
    src = env["input_refs"][0] if env["input_refs"] else {"uri": "unknown",
                                                          "sha256_or_commit": "unknown"}
    is_review = env["kind"].lower() == "review" and not (
        {"SELF_REVIEW_EXCLUDED", "REVIEW_ACTOR_WORKER_MISMATCH_NOT_COUNTED"} & set(rep["flags"]))
    # A validation's "source" is the evidence it rests on: for a review, its own
    # readback/test evidence; reviews resting on one evidence object count once.
    source_uri = src["uri"]
    if is_review:
        ev = [e for e in env["evidence"] if isinstance(e, dict) and e.get("uri")]
        source_uri = ev[0]["uri"] if ev else "unknown"
    disposition = env["disposition"]
    if rep["holds"]:
        disposition = "HOLD"
    out = []
    for ref in env["output_refs"]:
        h = fanin.norm_hash(ref.get("sha256_or_commit"))
        if not HEX64.match(h):
            continue
        r = {
            "worker_id": env["worker_id"], "scope": env["collision_scope"],
            "source_uri": source_uri, "source_hash_or_unknown": src.get("sha256_or_commit"),
            "output_uri": ref["uri"], "output_sha256": h,
            "tests": env["tests"], "reviewer_identity":
                env["claimed_actor"] if is_review else "unknown",
            "authority": env["authority_ref_or_null"] or "none",
            "collisions": env["collision_scope"], "disposition": disposition,
            "next_gate": env["successor_job_ids"], "utc": env["produced_utc"],
            "session_instance_id": env["session_instance_id"],
        }
        if isinstance(env.get("reviewer_lineage"), str):
            r["reviewer_lineage"] = env["reviewer_lineage"]
        out.append(r)
    return out


def envelope_fanin(items, resolver, reader="W10", min_independent=3):
    pairs = [(env, validate(env, resolver, reader)) for _, env in items]
    supersession(pairs)
    mark_self_reviews(pairs)
    receipts = []
    for (label, _), (env, rep) in zip(items, pairs):
        for i, r in enumerate(to_receipts(env, rep)):
            receipts.append(("%s/out%d" % (label, i), r))
    ledger = fanin.merge(receipts, resolver, min_independent)
    reports = sorted(({"input": label, **rep} for (label, _), (_, rep) in zip(items, pairs)),
                     key=lambda r: (str(r["object_id"]), str(r["envelope_sha256_computed"]), r["input"]))
    out = {
        "schema": "cocivium.w10.envelope_fanin/R0",
        "envelope_reports": reports,
        "rejected_envelopes": [r["input"] for r in reports if not r["valid"]],
        "independence_basis": "self-declared worker_id/claimed_actor/session/lineage; "
                              "UNAUTHENTICATED until a verified key registry exists",
        "ledger": ledger,
    }
    out["output_sha256"] = fanin.sha256_hex(fanin.canon(out))
    return out


def _resolver_from(a):
    repo_map = dict(m.partition("=")[::2] for m in a.repo_map)
    return fanin.Resolver(repo_map, a.cache_dir, a.offline,
                          allow_local_paths=a.allow_local_paths)


def main(argv=None):
    ap = argparse.ArgumentParser(description="CoLanding R0 envelope tools")
    ap.add_argument("cmd", choices=("validate", "fanin", "seal"))
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--reader", default="W10")
    ap.add_argument("--repo-map", action="append", default=[])
    ap.add_argument("--cache-dir", default=None)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--allow-local-paths", action="store_true")
    ap.add_argument("--min-independent", type=int, default=3)
    ap.add_argument("--out", default="-")
    a = ap.parse_args(argv)
    if a.cmd == "seal":
        with open(a.inputs[0], encoding="utf-8") as fh:
            result = seal(json.load(fh))
        rc = 0
    else:
        items = fanin.load_inputs(a.inputs)
        res = _resolver_from(a)
        if a.cmd == "validate":
            result = [dict(input=l, **validate(e, res, a.reader)) for l, e in items]
            rc = 0 if all(r["valid"] for r in result) else 1
        else:
            result = envelope_fanin(items, res, a.reader, a.min_independent)
            rc = 0
    text = json.dumps(result, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    if a.out == "-":
        sys.stdout.write(text)
    else:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)
    return rc


if __name__ == "__main__":
    sys.exit(main())
