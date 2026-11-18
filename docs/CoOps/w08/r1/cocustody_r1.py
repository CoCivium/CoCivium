#!/usr/bin/env python3
"""CoCustody R1: exact-object readproof validator, CoLanding envelope, git readback (stdlib only).

Supersedes nothing: R0 (../covault_readproof_validator.py) is kept unchanged as history.

Subcommands
  validate RECEIPT.json [--object FILE]   exit 0 only if ExState == RECEIVER_READBACK
                                          and the disposition is permitted; else 1 (HOLD); 2 bad input
  readback REPO_DIR REF PATH              print {commit, blob, sha256, bytes} for PATH at REF
  envelope ENVELOPE.json                  verify envelope_sha256 + required fields + privacy scan
  seal ENVELOPE.json                      print the envelope with envelope_sha256 filled in

R1 changes vs R0 (from W08 R0 known weaknesses):
  W1 landing_ref must be git:<commit40|64>:<blob40|64>; free strings fail L4.
  W2 identities are still self-asserted; R1 reports SIGNATURE_UNVERIFIED in nonclaims, never PASSes it as identity.
  W3 duplicate JSON keys, NaN/Infinity are rejected (rule J).
  W4 the reader identity must differ from the sender (rule L5b), not only the session.
  + ExState mapping onto the CoLanding state machine; receiver path traversal rejected (L4b).
"""
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime

SCHEMA = "CoVaultReadproof.R1"
ENVELOPE_SCHEMA = "CoLanding.Envelope.R0"
HEX64 = re.compile(r"^[0-9a-f]{64}$")
LANDING_REF = re.compile(r"^git:(?P<commit>[0-9a-f]{40}|[0-9a-f]{64}):(?P<blob>[0-9a-f]{40}|[0-9a-f]{64})$")
DISPOSITIONS = {"KEEP_MASTER", "DRAIN_SOURCE", "HOLD"}
STATES = ["PREPARED", "SOURCE_VISIBLE", "HASH_VERIFIED", "RECEIVER_READBACK"]
ENVELOPE_FIELDS = [
    "schema_version", "worker_id", "session_instance_id", "cycle_id", "job_id", "attempt_id", "object_id",
    "kind", "input_refs", "output_refs", "dependency_ids", "produced_utc", "claimed_actor", "evidence",
    "tests", "disposition", "authority_ref_or_null", "reviewer_ids", "collision_scope", "successor_job_ids",
    "hold_reason_or_null", "privacy_class",
]
SECRETISH = re.compile(r"(ghp_|gho_|ghs_|github_pat_|sk-[A-Za-z0-9]{16}|Bearer\s|BEGIN [A-Z ]*PRIVATE KEY|"
                       r"(?i:password|passwd|secret|api[_-]?key|access[_-]?token)\s*[:=])")


# ---------- strict JSON ----------
class StrictJSONError(ValueError):
    pass


def _no_dupes(pairs):
    seen = {}
    for k, v in pairs:
        if k in seen:
            raise StrictJSONError("duplicate key %r" % k)
        seen[k] = v
    return seen


def _no_const(c):
    raise StrictJSONError("non-finite number %s" % c)


def loads_strict(text):
    return json.loads(text, object_pairs_hook=_no_dupes, parse_constant=_no_const)


def canonical(obj):
    """CoSHAT canonical UTF-8 JSON: sorted keys, compact separators."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


# ---------- helpers ----------
def _t(s):
    if not isinstance(s, str) or not s.endswith("Z"):
        raise ValueError("utc must be ISO-8601 ending in Z: %r" % (s,))
    return datetime.fromisoformat(s[:-1] + "+00:00")


def _g(d, *keys):
    for k in keys:
        if not isinstance(d, dict) or k not in d:
            return None
        d = d[k]
    return d


def _safe_relpath(p):
    return (isinstance(p, str) and p and not p.startswith("/") and "\\" not in p
            and all(seg not in ("", ".", "..") for seg in p.split("/")))


# ---------- readproof ----------
def assess(r, object_bytes=None):
    """Return (exstate, failures). failures: list of (rule, msg). exstate is the highest
    CoLanding state the receipt itself supports; RECEIVER_READBACK requires zero failures."""
    f = []
    if not isinstance(r, dict):
        return "PREPARED", [("SCHEMA", "receipt must be a JSON object")]
    if r.get("schema") != SCHEMA:
        f.append(("SCHEMA", "schema must be %s" % SCHEMA))

    sha = _g(r, "object", "sha256")
    sender_ok = True
    if not (isinstance(sha, str) and HEX64.match(sha)):
        f.append(("L2", "object.sha256 must be 64 lowercase hex")); sha = None; sender_ok = False
    elif _g(r, "object", "id") != "sha256:" + sha:
        f.append(("L1", "object.id must equal 'sha256:'+object.sha256")); sender_ok = False
    nbytes = _g(r, "object", "bytes")
    if not (isinstance(nbytes, int) and not isinstance(nbytes, bool) and nbytes >= 0):
        f.append(("L2", "object.bytes must be a non-negative integer")); sender_ok = False
    if object_bytes is not None:
        if hashlib.sha256(object_bytes).hexdigest() != sha:
            f.append(("L2", "supplied object does not hash to object.sha256")); sender_ok = False
        if nbytes != len(object_bytes):
            f.append(("L2", "object.bytes does not match supplied object length")); sender_ok = False

    s_id = _g(r, "sender", "identity")
    if not s_id:
        f.append(("L3", "sender.identity missing"))
    rcv = r.get("receiver")
    receiver_ok = True
    if not isinstance(rcv, dict) or not rcv.get("identity"):
        f.append(("L3", "receiver block/identity missing (sender-only receipt)")); rcv = {}; receiver_ok = False
    else:
        if rcv["identity"] == s_id:
            f.append(("L3", "receiver.identity equals sender.identity")); receiver_ok = False
        if rcv.get("attested_by") != rcv["identity"]:
            f.append(("L3", "receiver.attested_by must be the receiver")); receiver_ok = False
        for k in ("vault", "path", "landing_ref", "stored_sha256", "write_session_id", "landed_utc"):
            if not rcv.get(k):
                f.append(("L4", "receiver.%s missing" % k)); receiver_ok = False
        if rcv.get("landing_ref") and not LANDING_REF.match(str(rcv["landing_ref"])):
            f.append(("L4", "receiver.landing_ref must be git:<commit>:<blob> (lowercase hex)")); receiver_ok = False
        if rcv.get("path") and not _safe_relpath(rcv["path"]):
            f.append(("L4b", "receiver.path must be a safe relative path")); receiver_ok = False

    rb = r.get("readback")
    readback_ok = True
    if not isinstance(rb, dict) or not rb.get("session_id") or not rb.get("sha256") or not rb.get("reader_identity"):
        f.append(("L5", "readback missing or incomplete")); rb = None; readback_ok = False
    else:
        banned = {_g(r, "sender", "session_id"), rcv.get("write_session_id")} - {None}
        if rb["session_id"] in banned:
            f.append(("L5", "readback.session_id reuses sender/writer session")); readback_ok = False
        if rb["reader_identity"] == s_id:
            f.append(("L5b", "readback.reader_identity equals sender.identity")); readback_ok = False
        if rb.get("landing_ref") and rcv.get("landing_ref") and rb["landing_ref"] != rcv["landing_ref"]:
            f.append(("L5", "readback.landing_ref differs from receiver.landing_ref")); readback_ok = False

    stored_ok = bool(sha) and rcv.get("stored_sha256") == sha
    if sha and rcv.get("stored_sha256") and not stored_ok:
        f.append(("L6", "receiver.stored_sha256 != object.sha256"))
    if sha and rb and rb["sha256"] != sha:
        f.append(("L6", "readback.sha256 != object.sha256")); readback_ok = False

    try:
        sent = _t(_g(r, "sender", "sent_utc"))
        if rcv.get("landed_utc"):
            landed = _t(rcv["landed_utc"])
            if not sent <= landed:
                f.append(("L7", "landed_utc precedes sent_utc")); receiver_ok = False
            if rb and not landed <= _t(rb.get("read_utc")):
                f.append(("L7", "read_utc precedes landed_utc")); readback_ok = False
    except (ValueError, TypeError) as e:
        f.append(("L7", str(e))); receiver_ok = readback_ok = False

    disp = r.get("disposition")
    if disp not in DISPOSITIONS:
        f.append(("DISP", "disposition must be one of %s" % sorted(DISPOSITIONS)))
    if disp == "DRAIN_SOURCE":
        ret = r.get("retention") or {}
        if not (ret.get("authority_id") and ret.get("policy") and ret.get("authority_identity")):
            f.append(("R1", "DRAIN_SOURCE without retention authority"))
        else:
            if ret["authority_identity"] in {s_id}:
                f.append(("R2", "sender cannot grant its own retention authority"))
            try:
                drain = _t(r.get("drain_utc"))
                if not _t(ret.get("granted_utc")) <= drain:
                    f.append(("R3", "authority granted after drain"))
                if ret.get("expires_utc") and not drain < _t(ret["expires_utc"]):
                    f.append(("R3", "authority expired before drain"))
            except (ValueError, TypeError) as e:
                f.append(("R3", str(e)))

    if not sender_ok or not s_id:
        state = "PREPARED"
    elif not receiver_ok:
        state = "PREPARED"
    elif not stored_ok:
        state = "SOURCE_VISIBLE"
    elif not readback_ok:
        state = "HASH_VERIFIED"
    else:
        state = "RECEIVER_READBACK" if not f else "HASH_VERIFIED"
    return state, f


# ---------- git readback (run in a session/checkout that did NOT write the object) ----------
def git_readback(repo_dir, ref, path):
    if not _safe_relpath(path):
        raise ValueError("unsafe path")

    def git(*a):
        return subprocess.run(["git", "-C", repo_dir] + list(a), check=True, capture_output=True).stdout

    commit = git("rev-parse", "--verify", ref + "^{commit}").decode().strip()
    blob = git("rev-parse", "--verify", "%s:%s" % (commit, path)).decode().strip()
    if git("cat-file", "-t", blob).decode().strip() != "blob":
        raise ValueError("path is not a blob")
    data = git("cat-file", "blob", blob)
    return {"commit": commit, "blob": blob, "landing_ref": "git:%s:%s" % (commit, blob),
            "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}


# ---------- CoLanding envelope ----------
def seal(env):
    body = {k: v for k, v in env.items() if k not in ("envelope_sha256", "signature")}
    out = dict(env)
    out["envelope_sha256"] = hashlib.sha256(canonical(body)).hexdigest()
    return out


def check_envelope(env):
    f = []
    if not isinstance(env, dict):
        return [("E0", "envelope must be an object")]
    if env.get("schema_version") != ENVELOPE_SCHEMA:
        f.append(("E1", "schema_version must be %s" % ENVELOPE_SCHEMA))
    for k in ENVELOPE_FIELDS:
        if k not in env:
            f.append(("E2", "missing field %s" % k))
    if not re.fullmatch(r"W(0[1-9]|10)", str(env.get("worker_id"))):
        f.append(("E3", "worker_id must be W01-W10"))
    if env.get("envelope_sha256") != seal(env)["envelope_sha256"]:
        f.append(("E4", "envelope_sha256 mismatch"))
    for ref in (env.get("input_refs") or []) + (env.get("output_refs") or []):
        if not (isinstance(ref, dict) and ref.get("uri") and ref.get("sha256_or_commit")):
            f.append(("E5", "each ref needs uri and sha256_or_commit"))
    if env.get("disposition") in ("RECEIVER_READBACK", "INTEGRATED") and not env.get("reviewer_ids"):
        f.append(("E6", "receiver/integration state without reviewer_ids"))
    if SECRETISH.search(canonical({k: v for k, v in env.items() if k != "envelope_sha256"}).decode("utf-8")):
        f.append(("E7", "envelope contains secret-like content"))
    return f


# ---------- CLI ----------
def _load(path):
    with open(path, encoding="utf-8") as fh:
        return loads_strict(fh.read())


def main(argv):
    try:
        cmd = argv[1]
        if cmd == "validate" and len(argv) in (3, 5):
            r = _load(argv[2])
            obj = None
            if len(argv) == 5:
                if argv[3] != "--object":
                    raise IndexError
                with open(argv[4], "rb") as fh:
                    obj = fh.read()
            state, fails = assess(r, obj)
            ok = not fails and state == "RECEIVER_READBACK"
            print(json.dumps({"verdict": "PASS" if ok else "HOLD", "exstate": state,
                              "failures": ["%s: %s" % x for x in fails],
                              "nonclaims": ["SIGNATURE_UNVERIFIED", "LANDED_NE_INTEGRATED"]}, indent=1))
            return 0 if ok else 1
        if cmd == "readback" and len(argv) == 5:
            print(json.dumps(git_readback(argv[2], argv[3], argv[4]), indent=1))
            return 0
        if cmd == "envelope" and len(argv) == 3:
            fails = check_envelope(_load(argv[2]))
            print(json.dumps({"verdict": "PASS" if not fails else "HOLD",
                              "failures": ["%s: %s" % x for x in fails]}, indent=1))
            return 0 if not fails else 1
        if cmd == "seal" and len(argv) == 3:
            print(json.dumps(seal(_load(argv[2])), indent=2, sort_keys=True))
            return 0
    except IndexError:
        pass
    except (OSError, ValueError, subprocess.CalledProcessError) as e:
        print("INPUT_ERROR %s" % e, file=sys.stderr)
        return 2
    print(__doc__.strip(), file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
