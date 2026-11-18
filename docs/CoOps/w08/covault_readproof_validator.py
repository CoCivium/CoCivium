#!/usr/bin/env python3
"""CoVaultReadproof.R0 validator (stdlib only).

Usage: python3 -I covault_readproof_validator.py RECEIPT.json [--object FILE]
Exit 0 = PASS (LANDED / disposition permitted); exit 1 = HOLD; exit 2 = bad input.
With --object, the file's bytes are re-hashed and compared with object.sha256.
"""
import hashlib
import json
import re
import sys
from datetime import datetime

HEX64 = re.compile(r"^[0-9a-f]{64}$")
SCHEMA = "CoVaultReadproof.R0"
DISPOSITIONS = {"KEEP_MASTER", "DRAIN_SOURCE"}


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


def validate(r, object_bytes=None):
    """Return a list of (rule, message) failures; empty list means PASS."""
    f = []
    if r.get("schema") != SCHEMA:
        f.append(("SCHEMA", "schema must be %s" % SCHEMA))

    # L1/L2 object identity and sender hash
    sha = _g(r, "object", "sha256")
    if not (isinstance(sha, str) and HEX64.match(sha)):
        f.append(("L2", "object.sha256 must be 64 lowercase hex"))
        sha = None
    elif _g(r, "object", "id") != "sha256:" + sha:
        f.append(("L1", "object.id must equal 'sha256:'+object.sha256"))
    if object_bytes is not None:
        actual = hashlib.sha256(object_bytes).hexdigest()
        if actual != sha:
            f.append(("L2", "supplied object hashes to %s, not object.sha256" % actual))
        if _g(r, "object", "bytes") != len(object_bytes):
            f.append(("L2", "object.bytes does not match supplied object length"))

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
        # L4 receiver-side location
        for k in ("vault", "path", "landing_ref", "stored_sha256", "write_session_id"):
            if not rcv.get(k):
                f.append(("L4", "receiver.%s missing" % k))

    # L5 readback by a different session
    rb = r.get("readback")
    if not isinstance(rb, dict) or not rb.get("session_id") or not rb.get("sha256"):
        f.append(("L5", "readback missing or incomplete"))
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
        if rb:
            if not landed <= _t(rb.get("read_utc")):
                f.append(("L7", "read_utc precedes landed_utc"))
    except (ValueError, TypeError) as e:
        f.append(("L7", str(e)))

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
    return f


def main(argv):
    if len(argv) not in (2, 4) or (len(argv) == 4 and argv[2] != "--object"):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as fh:
            receipt = json.load(fh)
        obj = None
        if len(argv) == 4:
            with open(argv[3], "rb") as fh:
                obj = fh.read()
    except (OSError, json.JSONDecodeError) as e:
        print("INPUT_ERROR %s" % e, file=sys.stderr)
        return 2
    fails = validate(receipt, obj)
    if fails:
        print("HOLD " + argv[1])
        for rule, msg in fails:
            print("  %s: %s" % (rule, msg))
        return 1
    print("PASS %s disposition=%s" % (argv[1], receipt["disposition"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
