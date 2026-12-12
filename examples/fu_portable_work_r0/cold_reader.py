"""FU R0 public, read-only cold-reader candidate (Python 3.10+).

python cold_reader.py --self-test
python cold_reader.py exported.json
python cold_reader.py proposed.json --prior previous.json

Standard library only. No network, writes, model, permissions or execution.
Reads the existing browser envelope, not a replacement schema. Strict checks
for duplicate keys, real calendar dates and unpaired surrogates are proposed
interoperability safeguards, not claims about the incumbent JS validator.
An imported timestamp is an untrusted hint, never authenticated causality.
Browser reference: f84586aad8b92e3688bf96ec3a316b58cac029a0.
"""
import argparse
import datetime
import hashlib
import json
import pathlib
import re
import sys

LIMIT = 16000
FIELDS = dict(name=160, goal=1200, context=1200, source=360, next_deed=600)
FIXED = dict(schema="CoCivium.FU.PortableWork.R0", state="DRAFT",
             authority="NONE", consent=False, receiver_ack=False,
             execution="NOT_EXECUTED")
KEYS = set(FIELDS) | set(FIXED) | {"work_id", "created_utc", "updated_utc"}
BROWSER_BLOB = "43509b80c4bad08814352ba30b20b4c99dcbb07c"

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def unique_pairs(items):
    result = {}
    for k, v in items:
        require(k not in result, "DUPLICATE_KEY")
        result[k] = v
    return result

def reject_constant(_):
    raise ValueError("NON_JSON_NUMBER")

def instant(x):
    require(type(x) is str and re.fullmatch(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\.[0-9]{3}Z", x),
        "TIME_SHAPE")
    try:
        return datetime.datetime.strptime(x, "%Y-%m-%dT%H:%M:%S.%fZ")
    except ValueError:
        raise ValueError("TIME_CALENDAR") from None

def parse(raw):
    require(0 < len(raw) <= LIMIT, "BYTE_LIMIT")
    try:
        o = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_pairs,
                       parse_constant=reject_constant)
    except (UnicodeError, RecursionError):
        raise ValueError("ENCODING_OR_DEPTH") from None
    require(type(o) is dict and set(o) == KEYS, "SHAPE")
    for k, v in FIXED.items():
        require(type(o[k]) is type(v) and o[k] == v, "NO_AUTHORITY_OR_ACK")
    w = o["work_id"]
    require(type(w) is str and w.startswith("fu-local-")
            and re.fullmatch(r"[a-z0-9-]{8,90}", w), "WORK_ID")
    for k, limit in FIELDS.items():
        v = o[k]
        require(type(v) is str, "TEXT_TYPE")
        try:
            units = len(v.encode("utf-16-le")) // 2
        except UnicodeError:
            raise ValueError("UNPAIRED_SURROGATE") from None
        require(units <= limit, "TEXT_LIMIT")
        if k in ("name", "goal"):
            require(bool(v.strip().strip("\ufeff").strip()), "EMPTY_REQUIRED")
    require(instant(o["updated_utc"]) >= instant(o["created_utc"]), "TIME_ORDER")
    return o

def load(path):
    with pathlib.Path(path).open("rb") as f:
        raw = f.read(LIMIT + 1)
    return raw, parse(raw)

def semantic(o):
    return sha(json.dumps(o, sort_keys=True, ensure_ascii=True,
                          separators=(",", ":")).encode("ascii"))

def compare(old, new):
    if old["work_id"] != new["work_id"]:
        return "DIFFERENT_WORK_REVIEW"
    if semantic(old) == semantic(new):
        return "EXACT_SEMANTIC_REPLAY"
    if old["created_utc"] != new["created_utc"]:
        return "HOLD_CREATION_CONFLICT"
    a, b = instant(old["updated_utc"]), instant(new["updated_utc"])
    if b < a:
        return "HOLD_APPARENTLY_OLDER"
    if b == a:
        return "HOLD_SAME_TIME_CONFLICT"
    return "NEWER_CLAIM_REVIEW_REQUIRED"

def observe(raw, o, prior=None, *, prior_raw=None):
    # Additive receipt binding, not authentication or ancestry verification.
    # Object-only callers retain the existing API and explicitly unknown bytes.
    require(prior is not None or prior_raw is None, "PRIOR_RAW_WITHOUT_OBJECT")
    prior_input = dict(present=prior is not None, raw_sha256=None,
                       semantic_sha256=semantic(prior) if prior is not None else None,
                       work_id=prior["work_id"] if prior is not None else None,
                       raw_binding="OBJECT_ONLY_RAW_UNKNOWN" if prior is not None
                       else "NO_PRIOR_SUPPLIED")
    if prior_raw is not None:
        require(type(prior_raw) is bytes, "PRIOR_RAW_TYPE")
        parsed_prior = parse(prior_raw)
        require(semantic(parsed_prior) == semantic(prior), "PRIOR_RAW_OBJECT_MISMATCH")
        prior_input.update(raw_sha256=sha(prior_raw), raw_binding="MATCHED_PARSED_PRIOR")
    return dict(schema="CoCivium.FU.ColdReaderObservation.R0",
                state="VALID_DRAFT_OBSERVED", raw_sha256=sha(raw),
                semantic_sha256=semantic(o), browser_blob_reference=BROWSER_BLOB,
                comparison=compare(prior, o) if prior is not None else None,
                prior_input=prior_input,
                authority="NONE", receiver_ack=False, executed=False,
                automatic_adoption=False, source_truth_verified=False,
                independent_host_verified=False, secure_deletion=False)

def self_test():
    enc = lambda x: json.dumps(x, ensure_ascii=True).encode("ascii")
    o = dict(FIXED, work_id="fu-local-fictional01", name="Fictional study",
             goal="Compare completion", context="", source="Not evidence",
             next_deed="Review", created_utc="2026-01-01T00:00:00.000Z",
             updated_utc="2026-01-01T00:00:01.000Z")
    checks = {}
    def check(n, ok):
        checks[n] = bool(ok)
        require(ok, n)
    def refused(n, raw):
        try:
            parse(raw)
        except ValueError:
            checks[n] = True
        else:
            raise AssertionError(n)
    good = parse(enc(o))
    check("valid", good == o)
    check("byte_vs_semantic", sha(enc(o)) != sha(json.dumps(o, indent=2).encode())
          and semantic(good) == semantic(parse(json.dumps(o, indent=2).encode())))
    for k, v in (("receiver_ack", True), ("authority", "EXECUTE"),
                 ("execution", "EXECUTED"), ("consent", 0),
                 ("name", " "), ("name", "\U0001f600"*81),
                 ("context", "\ud800"), ("updated_utc", "2026-02-30T00:00:01.000Z"),
                 ("updated_utc", "2025-01-01T00:00:00.000Z")):
        refused(k + ":" + str(len(checks)), enc(dict(o, **{k:v})))
    refused("duplicate", enc(o)[:-1] + b',"authority":"NONE"}')
    refused("unknown", enc(dict(o, unknown=True)))
    refused("missing", enc({k:v for k,v in o.items() if k!="goal"}))
    refused("oversize", b" "*(LIMIT+1))
    refused("malformed", b"{")
    refused("array", b"[]")
    check("replay", compare(good, good) == "EXACT_SEMANTIC_REPLAY")
    new = parse(enc(dict(o, goal="Corrected", updated_utc="2026-01-01T00:00:02.000Z")))
    check("older_held", compare(new, good) == "HOLD_APPARENTLY_OLDER")
    check("newer_review", compare(good, new) == "NEWER_CLAIM_REVIEW_REQUIRED")
    check("same_time_conflict", compare(good, dict(good, goal="Other")) ==
          "HOLD_SAME_TIME_CONFLICT")
    check("different_id", compare(good, dict(good, work_id="fu-local-other")) ==
          "DIFFERENT_WORK_REVIEW")
    check("creation_conflict", compare(good, dict(good,
          created_utc="2025-01-01T00:00:00.000Z")) == "HOLD_CREATION_CONFLICT")
    obs = observe(enc(o), good)
    check("no_effect", not any(obs[k] for k in ("receiver_ack", "executed",
          "automatic_adoption", "source_truth_verified", "independent_host_verified",
          "secure_deletion")))
    return dict(state="PASS_SYNTHETIC_COLD_READER", passed=len(checks),
                checks=checks, independent_receiver_ack=False)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", nargs="?")
    p.add_argument("--prior")
    p.add_argument("--self-test", action="store_true")
    a = p.parse_args()
    try:
        if a.self_test and not a.file and not a.prior:
            result = self_test()
        else:
            require(a.file is not None and not a.self_test, "INPUT_REQUIRED")
            raw, obj = load(a.file)
            prior_raw, prior = load(a.prior) if a.prior else (None, None)
            result = observe(raw, obj, prior, prior_raw=prior_raw)
        print(json.dumps(result, sort_keys=True, indent=2))
        return 0
    except (ValueError, OSError) as e:
        # Do not echo input content or local file paths.
        reason = str(e) if type(e) is ValueError else type(e).__name__
        print(json.dumps(dict(state="HOLD_INVALID_OR_UNREADABLE", reason=reason,
                              receiver_ack=False, executed=False)))
        return 2

if __name__ == "__main__":
    sys.exit(main())
