#!/usr/bin/env python3
"""CoVaultReadproof validator, R1 + R2 (stdlib only).

Usage: python3 -I covault_readproof_validator.py RECEIPT.json [--object FILE] [--json]

Result state (CoLanding ladder):
  HOLD             a structural rule failed (rules listed)
  HASH_VERIFIED    hashes, sessions, ordering and landing ref agree, but the
                   receiver identity or the reader is only self-asserted
  RECEIVER_READBACK  as above plus a verified receiver attestation from a
                   verifier who is not the sender, and a reader who is not the sender
Dispositions KEEP_MASTER / DRAIN_SOURCE are permitted only at RECEIVER_READBACK
(DRAIN_SOURCE additionally needs retention authority R1-R3). Disposition NONE
only evaluates the state.

Exit: 0 = no structural failure and requested disposition permitted;
      1 = HOLD (structural failure, or disposition not permitted at this state);
      2 = bad input (unreadable, not JSON, duplicate keys).
R1 -> R2 changes: landing_ref kind "fs" for a LAN/NAS receiver (CoVault/server per
MasterPlan MP.CGT.0350) addressed by an opaque pointer, and privacy rule P1: a receipt
must not carry raw filesystem paths, drive letters or UNC shares (pointer-only).
R1 receipts (git kind only) still validate unchanged.
R0 -> R1 changes: structured landing_ref (L4), duplicate JSON keys rejected,
self-asserted identities and self-readback cap the state at HASH_VERIFIED (A1),
optional git blob sha check against supplied bytes (L2).
"""
import hashlib
import json
import re
import sys
from datetime import datetime

HEX64 = re.compile(r"^[0-9a-f]{64}$")
HEX40 = re.compile(r"^[0-9a-f]{40}$")
SCHEMAS = ("CoVaultReadproof.R1", "CoVaultReadproof.R2")
SCHEMA = SCHEMAS[-1]
PTR = re.compile(r"^ptr:sha256:[0-9a-f]{64}$")
RAW_PATH = re.compile(r"(^[A-Za-z]:[\\/])|(^\\\\)|(^/)|(^~[/\\]?)|(\\)|(^(file|smb|nfs|afp|cifs)://)", re.I)
DISPOSITIONS = {"NONE", "KEEP_MASTER", "DRAIN_SOURCE"}


class DuplicateKey(ValueError):
    pass


def _no_dupes(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise DuplicateKey("duplicate JSON key %r" % k)
        d[k] = v
    return d


def load_receipt(text):
    return json.loads(text, object_pairs_hook=_no_dupes)


def git_blob_sha1(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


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


def evaluate(r, object_bytes=None):
    """Return (state, failures, caps). failures/caps are lists of (rule, msg)."""
    f, caps = [], []
    if not isinstance(r, dict):
        return "HOLD", [("SCHEMA", "receipt must be a JSON object")], caps
    schema = r.get("schema")
    if schema not in SCHEMAS:
        f.append(("SCHEMA", "schema must be one of %s" % (SCHEMAS,)))

    # L1/L2 object identity and sender hash
    sha = _g(r, "object", "sha256")
    if not (isinstance(sha, str) and HEX64.match(sha)):
        f.append(("L2", "object.sha256 must be 64 lowercase hex"))
        sha = None
    elif _g(r, "object", "id") != "sha256:" + sha:
        f.append(("L1", "object.id must equal 'sha256:'+object.sha256"))
    nbytes = _g(r, "object", "bytes")
    if not (isinstance(nbytes, int) and not isinstance(nbytes, bool) and nbytes >= 0):
        f.append(("L2", "object.bytes must be a non-negative integer"))

    # L3 receiver distinct from sender, self-attested
    s_id = _g(r, "sender", "identity")
    rcv = r.get("receiver")
    if not s_id:
        f.append(("L3", "sender.identity missing"))
    if not isinstance(rcv, dict) or not rcv.get("identity"):
        f.append(("L3", "receiver block/identity missing (sender-only receipt)"))
        rcv = {}
    else:
        if rcv["identity"] == s_id:
            f.append(("L3", "receiver.identity equals sender.identity"))
        if rcv.get("attested_by") != rcv["identity"]:
            f.append(("L3", "receiver.attested_by must be the receiver, got %r" % rcv.get("attested_by")))
        # L4 receiver-side location, structured landing ref
        for k in ("vault", "path", "stored_sha256", "write_session_id"):
            if not rcv.get(k):
                f.append(("L4", "receiver.%s missing" % k))
        lr = rcv.get("landing_ref")
        kinds = ("git", "fs") if schema == "CoVaultReadproof.R2" else ("git",)
        if not isinstance(lr, dict) or lr.get("kind") not in kinds:
            f.append(("L4", "receiver.landing_ref.kind must be one of %s" % (kinds,)))
        elif lr["kind"] == "fs":
            # LAN/NAS receiver: opaque pointer, never a raw path (see P1)
            if not (isinstance(lr.get("pointer"), str) and PTR.match(lr["pointer"])):
                f.append(("L4", "fs landing_ref.pointer must be ptr:sha256:<64hex>"))
            if lr.get("pointer") != rcv.get("path"):
                f.append(("L4", "fs landing_ref.pointer != receiver.path"))
            if not lr.get("vault_id"):
                f.append(("L4", "fs landing_ref.vault_id missing"))
            if lr.get("bytes") != nbytes:
                f.append(("L4", "fs landing_ref.bytes != object.bytes"))
        else:
            if not lr.get("repo"):
                f.append(("L4", "landing_ref.repo missing"))
            for k in ("commit", "blob"):
                if not (isinstance(lr.get(k), str) and HEX40.match(lr[k])):
                    f.append(("L4", "landing_ref.%s must be 40 lowercase hex" % k))
            if lr.get("path") != rcv.get("path"):
                f.append(("L4", "landing_ref.path != receiver.path"))
            if object_bytes is not None and lr.get("blob") != git_blob_sha1(object_bytes):
                f.append(("L2", "supplied object git blob sha != landing_ref.blob"))

    if object_bytes is not None:
        actual = hashlib.sha256(object_bytes).hexdigest()
        if actual != sha:
            f.append(("L2", "supplied object hashes to %s, not object.sha256" % actual))
        if nbytes != len(object_bytes):
            f.append(("L2", "object.bytes does not match supplied object length"))

    # L5 readback by a different session
    rb = r.get("readback")
    if not isinstance(rb, dict) or not rb.get("session_id") or not rb.get("sha256") \
            or not rb.get("reader_identity"):
        f.append(("L5", "readback missing or incomplete (session_id, reader_identity, sha256)"))
        rb = None
    else:
        banned = {_g(r, "sender", "session_id"), rcv.get("write_session_id")} - {None}
        if rb["session_id"] in banned:
            f.append(("L5", "readback.session_id reuses sender/writer session"))

    # L6 hashes agree
    if sha:
        if rcv.get("stored_sha256") and rcv["stored_sha256"] != sha:
            f.append(("L6", "receiver.stored_sha256 != object.sha256"))
        if rb and rb["sha256"] != sha:
            f.append(("L6", "readback.sha256 != object.sha256"))

    # L7 ordering
    try:
        sent = _t(_g(r, "sender", "sent_utc"))
        landed = _t(rcv.get("landed_utc"))
        if not sent <= landed:
            f.append(("L7", "landed_utc precedes sent_utc"))
        if rb and not landed <= _t(rb.get("read_utc")):
            f.append(("L7", "read_utc precedes landed_utc"))
    except (ValueError, TypeError) as e:
        f.append(("L7", str(e)))

    # P1 privacy: public receipts carry pointers, not filesystem topology
    if schema == "CoVaultReadproof.R2":
        def walk(o, where):
            if isinstance(o, dict):
                for k, v in o.items():
                    walk(v, where + "." + k)
            elif isinstance(o, list):
                for i, v in enumerate(o):
                    walk(v, "%s[%d]" % (where, i))
            elif isinstance(o, str) and RAW_PATH.search(o) and not o.startswith("ptr:"):
                f.append(("P1", "raw path or share in %s" % where))
        for top in ("object", "receiver", "readback"):
            walk(r.get(top), top)

    # A1 identity assurance (caps state, not a structural failure)
    if rb and rb.get("reader_identity") == s_id:
        caps.append(("A1", "SELF_READBACK: reader_identity equals sender.identity"))
    att = rcv.get("attestation")
    if not (isinstance(att, dict) and att.get("verified") is True and att.get("method")
            and att.get("evidence_uri") and att.get("verifier_identity")):
        caps.append(("A1", "RECEIVER_SELF_ASSERTED: no verified receiver attestation"))
    elif att["verifier_identity"] == s_id:
        caps.append(("A1", "attestation verifier is the sender"))

    # Disposition and retention authority
    disp = r.get("disposition")
    if disp not in DISPOSITIONS:
        f.append(("DISP", "disposition must be one of %s" % sorted(DISPOSITIONS)))
    if disp == "DRAIN_SOURCE":
        ret = r.get("retention") or {}
        if not ret.get("authority_id") or not ret.get("policy") or not ret.get("authority_identity"):
            f.append(("R1", "DRAIN_SOURCE without retention authority"))
        else:
            if ret["authority_identity"] == s_id:
                f.append(("R2", "sender cannot grant its own retention authority"))
            try:
                drain = _t(r.get("drain_utc"))
                if not _t(ret.get("granted_utc")) <= drain:
                    f.append(("R3", "authority granted after drain"))
                if ret.get("expires_utc") and not drain < _t(ret["expires_utc"]):
                    f.append(("R3", "authority expired before drain"))
            except (ValueError, TypeError) as e:
                f.append(("R3", str(e)))

    if f:
        return "HOLD", f, caps
    return ("HASH_VERIFIED" if caps else "RECEIVER_READBACK"), f, caps


def validate(r, object_bytes=None):
    """Failures that block the receipt's requested disposition (empty = permitted)."""
    state, f, caps = evaluate(r, object_bytes)
    if f:
        return f
    if r.get("disposition") in ("KEEP_MASTER", "DRAIN_SOURCE") and state != "RECEIVER_READBACK":
        return caps
    return []


def main(argv):
    args = [a for a in argv[1:] if a != "--json"]
    as_json = "--json" in argv
    if len(args) not in (1, 3) or (len(args) == 3 and args[1] != "--object"):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        with open(args[0], encoding="utf-8") as fh:
            receipt = load_receipt(fh.read())
        obj = None
        if len(args) == 3:
            with open(args[2], "rb") as fh:
                obj = fh.read()
    except (OSError, ValueError) as e:
        print("INPUT_ERROR %s" % e, file=sys.stderr)
        return 2
    state, f, caps = evaluate(receipt, obj)
    blocking = validate(receipt, obj)
    verdict = "PASS" if not blocking else "HOLD"
    if as_json:
        print(json.dumps({"receipt": args[0], "verdict": verdict, "state": state,
                          "disposition": receipt.get("disposition"),
                          "failures": [list(x) for x in f], "caps": [list(x) for x in caps]},
                         sort_keys=True))
    else:
        print("%s %s state=%s disposition=%s" % (verdict, args[0], state, receipt.get("disposition")))
        for rule, msg in f + caps:
            print("  %s: %s" % (rule, msg))
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
