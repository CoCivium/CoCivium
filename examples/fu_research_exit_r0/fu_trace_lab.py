"""FU research lab: portable read-only interpretation of synthetic OTLP receipts.

Derived from a separate reader of AAIF proposed kit PR 57, not its reference
reader. Mapping is deliberately scoped; labels are not authenticated identities.
No network, model, live tool execution, payment, or account required.
"""
import argparse
import base64
import hashlib
import json
import sys
from pathlib import Path

SCHEMA = "fu.synthetic-trace-portable.v1"
SCOPE = "READ_ONLY_SYNTHETIC_RESEARCH"

def digest(b):
    return hashlib.sha256(b).hexdigest()

def require(condition, reason):
    if not condition:
        raise ValueError(reason)

def unique_pairs(pairs):
    d = {}
    for k, v in pairs:
        require(k not in d, "duplicate JSON key")
        d[k] = v
    return d

def load(b):
    return json.loads(b, object_pairs_hook=unique_pairs)

def encoded(obj):
    return (json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n").encode()

def attrs(raw):
    result = {}
    for a in raw:
        k, v = a["key"], a["value"]
        require(k not in result and len(v) == 1, "ambiguous span attribute")
        result[k] = next(iter(v.values()))
    return result

def interpret(records, query):
    require(set(query) == {"action", "service", "tenant"}, "unsupported query context")
    action, service, tenant = query["action"], query["service"], query["tenant"]
    require(isinstance(action, str) and action and isinstance(service, str) and service,
            "missing action or service")
    require(tenant is None or isinstance(tenant, str), "invalid tenant")
    proposals, attempts, decisions = set(), set(), set()
    receipts, conflicts = {}, set()
    for rs in records["resourceSpans"]:
        resource = attrs(rs["resource"].get("attributes", []))
        if resource.get("tenant.id") != tenant:
            continue
        source = resource.get("service.name")
        for ss in rs["scopeSpans"]:
            for span in ss["spans"]:
                a = attrs(span.get("attributes", []))
                name = span["name"]
                if source == service and name == "ticket.create.receipt":
                    if a.get("receipt.action_id") != action or a.get("receipt.service") != service:
                        continue
                    rid, ticket = a.get("receipt.id"), a.get("receipt.ticket_id")
                    if not all(isinstance(x, str) and x for x in (rid, ticket)):
                        continue
                    if rid in receipts and receipts[rid] != ticket:
                        conflicts.add(rid)
                    receipts[rid] = ticket
                elif isinstance(source, str) and source != service and a.get("action.id") == action:
                    key = (source, span["traceId"], span["spanId"])
                    if name == "propose_action":
                        proposals.add(key)
                    if name == "execute_tool create_ticket":
                        attempts.add(key)
                    if name == "fixture.approval" and isinstance(a.get("fixture.decision"), str):
                        decisions.add(a["fixture.decision"])
    # Correlation, visible attempts, approval and authentication are separate.
    # Optional tool.name/receipt.created_at are not required by this mapping.
    state = "conflict" if conflicts else "confirmed" if receipts else "unconfirmed"
    return {"action": action, "effect": state,
            "confirmed_tickets": sorted(set(receipts.values())) if state == "confirmed" else None,
            "observed_proposal_count": len(proposals),
            "observed_attempt_count": len(attempts),
            "fixture_decisions": sorted(decisions) if decisions else None,
            "conflicting_receipt_ids": sorted(conflicts),
            "signature_verdict": "NOT_EVALUATED",
            "authenticated_authority": "NOT_ESTABLISHED",
            "live_external_effect": "NOT_ESTABLISHED"}

def result_for(records_bytes, basis_bytes):
    basis = load(basis_bytes)
    require(basis.get("checks") == ["effect_correlation"], "unsupported checks")
    return interpret(load(records_bytes), basis["evaluation_context"])

def capture(records_bytes, basis_bytes, source):
    require(isinstance(source, str) and source, "source reference required")
    return encoded({"schema": SCHEMA, "scope": SCOPE, "source_reference": source,
                    "inputs": {"records": base64.b64encode(records_bytes).decode("ascii"),
                               "basis": base64.b64encode(basis_bytes).decode("ascii")},
                    "input_sha256": {"records": digest(records_bytes), "basis": digest(basis_bytes)},
                    "result": result_for(records_bytes, basis_bytes)})

def recover(bundle_bytes, trusted_sha256):
    require(digest(bundle_bytes) == trusted_sha256, "bundle digest mismatch")
    x = load(bundle_bytes)
    require(set(x) == {"schema", "scope", "source_reference", "inputs", "input_sha256", "result"},
            "unexpected bundle fields")
    require(x["schema"] == SCHEMA and x["scope"] == SCOPE, "unsupported schema or scope")
    require(isinstance(x["source_reference"], str) and x["source_reference"], "missing source")
    require(set(x["inputs"]) == {"records", "basis"} and
            set(x["input_sha256"]) == {"records", "basis"}, "unexpected input fields")
    b = {k: base64.b64decode(v, validate=True) for k, v in x["inputs"].items()}
    require(all(digest(v) == x["input_sha256"][k] for k, v in b.items()), "input digest mismatch")
    result = result_for(b["records"], b["basis"])
    require(result == x["result"], "stored conclusion differs from recomputation")
    return {"state": "EXACT_BUNDLE_REPLAY", "result": result, "source_reference": x["source_reference"],
            "receiver_acceptance": "NOT_ESTABLISHED"}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sp = p.add_subparsers(dest="command", required=True)
    r = sp.add_parser("read")
    r.add_argument("records", type=Path)
    r.add_argument("basis", type=Path)
    c = sp.add_parser("export")
    c.add_argument("records", type=Path)
    c.add_argument("basis", type=Path)
    c.add_argument("output", type=Path)
    c.add_argument("--source", required=True)
    z = sp.add_parser("recover")
    z.add_argument("bundle", type=Path)
    z.add_argument("--sha256", required=True, help="trusted digest received separately")
    args = p.parse_args()
    try:
        if args.command == "read":
            print(json.dumps(result_for(args.records.read_bytes(), args.basis.read_bytes()), sort_keys=True))
        elif args.command == "export":
            b = capture(args.records.read_bytes(), args.basis.read_bytes(), args.source)
            with args.output.open("xb") as f:
                f.write(b)
            print(json.dumps({"state": "EXPORTED", "sha256": digest(b), "bytes": len(b)}))
        else:
            print(json.dumps(recover(args.bundle.read_bytes(), args.sha256), sort_keys=True))
    except (ValueError, KeyError, TypeError, OSError) as e:
        print(json.dumps({"state": "HOLD", "reason": str(e)}), file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
