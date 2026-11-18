#!/usr/bin/env python3
"""Regenerate W08 R1 example receipts deterministically: python3 -I make_examples.py OUTDIR
All identities, refs and attestations are SYNTHETIC; none is evidence of a real landing."""
import copy
import hashlib
import json
import sys

out = sys.argv[1]
body = b"W08 canary (synthetic example, not landed). harmless text.\n"
h = hashlib.sha256(body).hexdigest()
blob = hashlib.sha1(b"blob %d\0" % len(body) + body).hexdigest()
path = "canary/w08-20261118T173000Z-S1w08.txt"
base = {
    "schema": "CoVaultReadproof.R1",
    "receipt_id": "receipt:w08:example",
    "note": "SYNTHETIC EXAMPLE; identities, refs and attestation are illustrative, not evidence of a landing",
    "object": {"id": "sha256:" + h, "sha256": h, "bytes": len(body), "path": path},
    "sender": {"identity": "claude-w08-sender", "session_id": "S1-w08", "sent_utc": "2026-11-18T17:30:00Z"},
    "receiver": {
        "identity": "covault-receiver", "attested_by": "covault-receiver", "vault": "CoCivium/CoVault",
        "path": path, "stored_sha256": h, "write_session_id": "RCV-1", "landed_utc": "2026-11-18T17:30:05Z",
        "landing_ref": {"kind": "git", "repo": "CoCivium/CoVault", "commit": "e" * 40, "path": path, "blob": blob},
        "attestation": {"method": "SYNTHETIC_signed_commit", "verifier_identity": "covault-key-registry-verifier",
                        "evidence_uri": "synthetic://not-real", "verified": True},
    },
    "readback": {"session_id": "S2-w08-readback", "reader_identity": "covault-auditor",
                 "method": "git_fresh_clone", "read_utc": "2026-11-18T17:31:00Z", "sha256": h},
    "disposition": "KEEP_MASTER",
    "nonclaims": ["LANDED_NE_PICKED_UP", "LANDED_NE_INTEGRATED", "BRANCH_NE_MAIN", "SYNTHETIC_NE_EVIDENCE"],
}


def w(name, r, expect):
    r = copy.deepcopy(r)
    r["receipt_id"] = "receipt:w08:" + name
    r["expected"] = expect
    with open("%s/%s.json" % (out, name), "w", encoding="utf-8") as fh:
        fh.write(json.dumps(r, indent=2, sort_keys=True) + "\n")


w("accept_keep_master", base, "PASS:RECEIVER_READBACK")

a = copy.deepcopy(base)
a["receiver"].update(identity="claude-w08-sender", attested_by="claude-w08-sender", write_session_id="S1-w08")
w("reject_a_sender_only", a, "HOLD:L3")

b = copy.deepcopy(base)
b["readback"]["sha256"] = hashlib.sha256(body + b"x").hexdigest()
w("reject_b_hash_mismatch", b, "HOLD:L6")

c = copy.deepcopy(base)
del c["readback"]
w("reject_c_missing_readback", c, "HOLD:L5")

d = copy.deepcopy(base)
d["disposition"] = "DRAIN_SOURCE"
d["drain_utc"] = "2026-11-18T17:40:00Z"
w("reject_d_drain_no_authority", d, "HOLD:R1")

e = copy.deepcopy(base)
del e["receiver"]["attestation"]
w("hold_self_asserted_keep_master", e, "HOLD:A1")

g = copy.deepcopy(e)
g["disposition"] = "NONE"
g["readback"]["reader_identity"] = "claude-w08-sender"
w("state_hash_verified_none", g, "PASS:HASH_VERIFIED")

# duplicate key: a second "sha256" inside readback hides a mismatching value
txt = json.dumps(base, indent=2, sort_keys=True)
txt = txt.replace('"read_utc"', '"sha256": "%s",\n    "read_utc"' % ("0" * 64), 1)
with open("%s/reject_dup_keys.json.txt" % out, "w", encoding="utf-8") as fh:
    fh.write(txt + "\n")
