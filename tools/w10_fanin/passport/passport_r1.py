#!/usr/bin/env python3
"""Proposed R1 capability-passport validator (W10 challenge to the R0 candidate).

R0 = tests/test_coomni_capability_passport_r0.py @ CoCivium candidate a34c5665.
R1 keeps every R0 outcome for R0's own fixtures and adds what R0 accepts silently:
  * source_revision must be an immutable 40/64-hex id (not 'main', 'HEAD', 'example-only')
  * limitations must be non-empty (every worker has some)
  * receiver_readproof must be recomputable: {uri: REPO@<rev>:<path>, sha256, observed_utc},
    pinned to the passport's own source_ref + source_revision
  * optional recomputation by a verifier: hash of the exact bytes at that commit
  * a verifier that is the worker itself only yields SELF_VERIFIED (not independent)
  * string-only capability claims are flagged CAPABILITY_UNEVIDENCED (capability != authority)
The worker being its own receiver is legitimate: it is how a handoff is received.
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fanin  # noqa: E402

R0_REQUIRED = {"worker_id", "provider", "model_id", "source_ref", "source_revision",
               "capabilities", "limitations", "tool_access", "authority_scope",
               "privacy_scope", "alternatives", "recommended_work_id",
               "receiver_id", "receiver_readproof"}
DOC_FIELDS = ("unavailable_capabilities", "selected_work_id", "task_evidence")
IMMUTABLE = re.compile(r"^[0-9a-f]{40}([0-9a-f]{24})?$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def validate(p, resolver=None, verifier_id=None):
    """Return (state, flags). Never raises on malformed input."""
    if not isinstance(p, dict):
        return "HOLD_MISSING_FIELDS", ["NOT_AN_OBJECT"]
    missing = sorted(R0_REQUIRED - set(p))
    if missing:
        return "HOLD_MISSING_FIELDS", missing
    flags = [f"DOC_FIELD_ABSENT:{f}" for f in DOC_FIELDS if f not in p]
    caps = p.get("capabilities") or []
    if any(not (isinstance(c, dict) and c.get("evidence")) for c in caps):
        flags.append("CAPABILITY_UNEVIDENCED")
    if not p["source_ref"] or not p["source_revision"]:
        return "HOLD_UNBOUND_SOURCE", flags
    if not IMMUTABLE.match(str(p["source_revision"]).lower()):
        return "HOLD_MUTABLE_OR_PLACEHOLDER_REVISION", flags
    if not p.get("limitations"):
        return "HOLD_NO_LIMITATIONS", flags
    rp = p["receiver_readproof"]
    if rp is None:
        return "SOURCE_ONLY_NO_PICKUP", flags
    if not p["receiver_id"]:
        return "HOLD_NO_RECEIVER_ID", flags
    if not (isinstance(rp, dict) and isinstance(rp.get("uri"), str)
            and HEX64.match(str(rp.get("sha256", ""))) and rp.get("observed_utc")):
        return "HOLD_READPROOF_NOT_RECOMPUTABLE", flags
    parsed = fanin.parse_pinned_uri(rp["uri"])
    rev = str(p["source_revision"]).lower()
    if not parsed or parsed[2] != p["source_ref"] or not (rev.startswith(parsed[1]) or parsed[1].startswith(rev)):
        return "HOLD_READPROOF_NOT_BOUND_TO_SOURCE", flags
    if resolver is None:
        return "RECEIVER_EVIDENCE_PRESENT_UNVERIFIED", flags
    v = resolver.resolve_blob(rp["uri"])
    if v.get("status") != "OK":
        return "READPROOF_UNVERIFIED_" + str(v.get("reason")), flags
    if v["blob_sha256"] != rp["sha256"]:
        return "HOLD_READPROOF_HASH_MISMATCH", flags
    if verifier_id is None or verifier_id in (p["worker_id"], p["receiver_id"]):
        return "SELF_VERIFIED_NOT_INDEPENDENT", flags
    return "RECEIVER_EVIDENCE_VERIFIED_NOT_ACCEPTANCE", flags
