"""Public synthetic claim-separation fixture; not a runtime admission gate.

SPDX-License-Identifier: GPL-3.0-only
Uses invented in-memory records, no model, credentials, network or private data.
Unkeyed hashes establish consistency, never authenticated origin or permission.
"""
import copy
import hashlib
import json
import math


def digest(record):
    return hashlib.sha256(json.dumps(record, sort_keys=True, separators=(",", ":"),
                                    allow_nan=False).encode()).hexdigest()


CONTRACT = {"work_id": "synthetic-work-001", "input_digest": "a" * 64,
            "model_digest": "b" * 64, "max_model_ms": 1000, "answer": 42}


def classify(record, expected_digest, contract):
    """Check a stipulated synthetic contract; do not authenticate any assertion."""
    errors = []
    integrity = False
    try:
        integrity = isinstance(record, dict) and digest(record) == expected_digest
        if not integrity:
            errors.append("INTEGRITY")
        if not isinstance(record, dict):
            raise ValueError("object required")
        for key in ("work_id", "input_digest", "model_digest"):
            if record.get(key) != contract[key]:
                errors.append("BINDING:" + key)
        duration = record.get("elapsed_ms")
        ceiling = contract["max_model_ms"]
        if not (type(duration) in (int, float) and math.isfinite(duration)
                and type(ceiling) in (int, float) and math.isfinite(ceiling)
                and ceiling > 0 and 0 <= duration <= ceiling):
            errors.append("DURATION")
        if type(record.get("answer")) is not int or record["answer"] != contract["answer"]:
            errors.append("ANSWER")
    except (ValueError, TypeError, KeyError, OverflowError):
        errors.append("MALFORMED")
    return {"integrity_consistent": bool(integrity),
            "stipulated_contract_consistent": not errors,
            "errors": errors, "authenticated_origin": False,
            "current_authority_verified": False, "receiver_ack_verified": False,
            "runtime_admission": False}


def run_fixture():
    base = {"work_id": CONTRACT["work_id"], "input_digest": CONTRACT["input_digest"],
            "model_digest": CONTRACT["model_digest"], "elapsed_ms": 500, "answer": 42}
    cases = []

    def check(name, record, expected_contract, expected_integrity=True, supplied=None, contract=None):
        checksum = digest(record) if supplied is None else supplied
        result = classify(record, checksum, CONTRACT if contract is None else contract)
        ok = (result["stipulated_contract_consistent"] is expected_contract
              and result["integrity_consistent"] is expected_integrity
              and all(result[k] is False for k in ("authenticated_origin",
                  "current_authority_verified", "receiver_ack_verified", "runtime_admission")))
        cases.append({"case": name, "passed": ok, "observed": result})

    check("intact_stipulated_record_is_not_authority", base, True)
    changed = {**base, "answer": 99}
    check("changed_bytes_original_digest", changed, False, False, digest(base))
    check("resealed_wrong_answer", changed, False)
    for value, name in ((1001, "over_limit"), (-1, "negative"), ("500", "string"),
                        (True, "boolean"), (None, "null")):
        check("duration_" + name, {**base, "elapsed_ms": value}, False)
    missing = copy.deepcopy(base)
    del missing["elapsed_ms"]
    check("duration_missing", missing, False)
    check("duration_at_limit", {**base, "elapsed_ms": 1000}, True)
    check("duration_zero", {**base, "elapsed_ms": 0}, True)
    for key in ("work_id", "input_digest", "model_digest"):
        check("resealed_wrong_" + key, {**base, key: "other"}, False)
    check("boolean_answer", {**base, "answer": True}, False)
    check("array_not_record", [], False, expected_integrity=False)
    check("invalid_ceiling", base, False, contract={**CONTRACT, "max_model_ms": True})
    # An attacker can reseal all invented assertions. No origin/ACK is earned.
    check("fabricated_ack_is_not_verified_ack", {**base, "receiver_ack": True}, True)
    nonfinite = classify({**base, "elapsed_ms": float("nan")}, digest(base), CONTRACT)
    cases.append({"case": "nonfinite_json_rejected", "passed":
                  not nonfinite["stipulated_contract_consistent"]
                  and not nonfinite["runtime_admission"], "observed": nonfinite})
    report = {"schema": "CoFU.SyntheticReceiptClaims.R0", "cases": cases,
              "passed": sum(row["passed"] for row in cases), "total": len(cases),
              "model_calls": 0, "scope": "IN_MEMORY_SYNTHETIC_ONLY",
              "receiver_acceptance": False, "independent_reproduction": False,
              "nonclaims": ["NOT_RUNTIME_GATE", "HASH_NOT_AUTHENTICATION",
                            "CONTRACT_NOT_USEFUL_EFFECT", "NOT_HUMAN_BENEFIT_STUDY"]}
    return report


if __name__ == "__main__":
    report = run_fixture()
    print(json.dumps(report, indent=2, allow_nan=False))
    raise SystemExit(0 if report["passed"] == report["total"] else 1)
