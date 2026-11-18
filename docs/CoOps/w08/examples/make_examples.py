import json, hashlib, copy, sys
out = sys.argv[1]
body = b"W08 canary (synthetic example, not landed). harmless text.\n"
h = hashlib.sha256(body).hexdigest()
base = {
 "schema": "CoVaultReadproof.R0",
 "receipt_id": "receipt:w08:example",
 "note": "SYNTHETIC EXAMPLE; identities and refs are illustrative, not evidence of a landing",
 "object": {"id": "sha256:" + h, "sha256": h, "bytes": len(body), "path": "canary/w08-20261118T173000Z.txt"},
 "sender": {"identity": "claude-w08-sender", "session_id": "S1-w08", "sent_utc": "2026-11-18T17:30:00Z"},
 "receiver": {"identity": "covault-receiver", "attested_by": "covault-receiver", "vault": "CoCivium/CoVault",
              "path": "canary/w08-20261118T173000Z.txt", "landing_ref": "commit:EXAMPLE0000000000000000000000000000000000",
              "stored_sha256": h, "write_session_id": "RCV-1", "landed_utc": "2026-11-18T17:30:05Z"},
 "readback": {"session_id": "S2-w08-readback", "reader_identity": "claude-w08-reader", "read_utc": "2026-11-18T17:31:00Z", "sha256": h},
 "disposition": "KEEP_MASTER",
 "nonclaims": ["LANDED_NE_PICKED_UP", "LANDED_NE_INTEGRATED", "BRANCH_NE_MAIN"]
}
def w(name, r, expect):
    r = copy.deepcopy(r); r["receipt_id"] = "receipt:w08:" + name; r["expected"] = expect
    json.dump(r, open(f"{out}/{name}.json", "w"), indent=2, sort_keys=True); open(f"{out}/{name}.json","a").write("\n")
w("accept_keep_master", base, "PASS")
a = copy.deepcopy(base); a["receiver"] = {"identity": "claude-w08-sender", "attested_by": "claude-w08-sender", "vault": "CoCivium/CoVault",
     "path": base["object"]["path"], "landing_ref": "self-reported", "stored_sha256": h, "write_session_id": "S1-w08", "landed_utc": "2026-11-18T17:30:05Z"}
w("reject_a_sender_only", a, "HOLD:L3")
b = copy.deepcopy(base); b["readback"]["sha256"] = hashlib.sha256(body + b"x").hexdigest()
w("reject_b_hash_mismatch", b, "HOLD:L6")
c = copy.deepcopy(base); del c["readback"]
w("reject_c_missing_readback", c, "HOLD:L5")
d = copy.deepcopy(base); d["disposition"] = "DRAIN_SOURCE"; d["drain_utc"] = "2026-11-18T17:40:00Z"
w("reject_d_drain_no_authority", d, "HOLD:R1")
