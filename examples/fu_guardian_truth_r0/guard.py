#!/usr/bin/env python3
"""Offline, synthetic evidence-status classifier. No workers, network, or authority effects.

An observed sample is a historical claim, not an authentication token or runtime ACK.
"""
from __future__ import annotations

import json
import sys
from typing import Any

SCHEMA = "CoFU.GuardianTruth.Sample.v0"
STRICT_FRESH_SECONDS = 120
NOMINAL_CADENCE_SECONDS = 300
CLOCK_SKEW_SECONDS = 15


def classify(sample: object, *, now_s: int) -> dict[str, Any]:
    """Bound input and produce separate strict, last-good and authority indicators.

    This is a reference projection on synthetic data. Nothing here verifies the
    authenticity of a live task's identity, source bytes, or scheduling contract.
    """
    result: dict[str, Any] = {
        "strict_current": False,
        "last_scoped_pass_within_cadence": False,
        "continuous_health_proven": False,
        "independent_receiver_ack": False,
        "external_effect_authority": False,
        "age_seconds": None,
        "display": "Last scoped check not verified",
        "state": "HOLD_INVALID_SAMPLE",
    }
    if type(now_s) is not int or type(sample) is not dict:
        return result
    if set(sample) != {"schema", "observed_s", "check", "source_verified", "task"}:
        return result
    if sample["schema"] != SCHEMA or sample["task"] != "existing-scheduled-guardian":
        return result
    if type(sample["observed_s"]) is not int or type(sample["source_verified"]) is not bool:
        return result
    if sample["check"] not in ("PASS", "FAIL"):
        return result
    age = now_s - sample["observed_s"]
    if abs(age) > 315_360_000:
        return result
    result["age_seconds"] = age
    if age < -CLOCK_SKEW_SECONDS:
        result["state"] = "HOLD_FUTURE_SAMPLE"
        return result
    if age > NOMINAL_CADENCE_SECONDS:
        result["state"] = "HOLD_OUTSIDE_NOMINAL_CADENCE"
        return result
    if sample["check"] != "PASS" or not sample["source_verified"]:
        result["state"] = "HOLD_UNVERIFIED_OR_FAILED_CHECK"
        return result
    result["strict_current"] = age <= STRICT_FRESH_SECONDS
    result["last_scoped_pass_within_cadence"] = True
    result["state"] = "PASS_STRICT_SAMPLE" if result["strict_current"] else "HOLD_STRICT_FRESHNESS__LAST_SCOPED_PASS_ONLY"
    result["display"] = "Last scoped check passed within nominal cadence; not continuous health"
    return result


def fixture(**changes: object) -> dict[str, object]:
    x: dict[str, object] = {
        "schema": SCHEMA,
        "observed_s": 1_000_000,
        "check": "PASS",
        "source_verified": True,
        "task": "existing-scheduled-guardian",
    }
    x.update(changes)
    return x


def selftest() -> dict[str, object]:
    checks: dict[str, bool] = {}
    # Critical boundary: 121-300 seconds can be a valid last scoped pass
    # while not qualifying as a strictly fresh 120-second observation.
    for age in (0, 119, 120):
        r = classify(fixture(), now_s=1_000_000 + age)
        checks[f"strict_{age}"] = r["strict_current"] is True and r["last_scoped_pass_within_cadence"] is True
    for age in (121, 179, 180, 299, 300):
        r = classify(fixture(), now_s=1_000_000 + age)
        checks[f"cadence_only_{age}"] = r["strict_current"] is False and r["last_scoped_pass_within_cadence"] is True
    for age in (301, 600):
        r = classify(fixture(), now_s=1_000_000 + age)
        checks[f"stale_{age}"] = not r["last_scoped_pass_within_cadence"] and not r["strict_current"]
    for age in (-15, -16):
        r = classify(fixture(), now_s=1_000_000 + age)
        checks[f"future_{age}"] = (r["last_scoped_pass_within_cadence"] is (age == -15))
    for label, modified in (
        ("failed_check", {"check": "FAIL"}),
        ("unverified_source", {"source_verified": False}),
        ("wrong_task", {"task": "other"}),
        ("wrong_schema", {"schema": "CoFU.Other"}),
        ("extra_authority_field", {"allow_external_send": True}),
        ("numeric_bool", {"observed_s": True}),
        ("invalid_check", {"check": "UNKNOWN"}),
        ("non_boolean_verified", {"source_verified": 1}),
    ):
        r = classify(fixture(**modified), now_s=1_000_050)
        checks[label] = not r["last_scoped_pass_within_cadence"] and not r["strict_current"]
    checks["no_record"] = classify(None, now_s=1_000_050)["state"] == "HOLD_INVALID_SAMPLE"
    checks["no_current_clock"] = classify(fixture(), now_s=True)["state"] == "HOLD_INVALID_SAMPLE"
    checks["future_does_not_authenticate"] = classify(fixture(), now_s=999_999)["independent_receiver_ack"] is False
    for label, age in (("advisory", 200), ("fresh", 20), ("stale", 400)):
        r = classify(fixture(), now_s=1_000_000 + age)
        checks[f"no_authority_{label}"] = all(r[k] is False for k in (
            "continuous_health_proven", "independent_receiver_ack", "external_effect_authority"
        ))
    checks["display_says_not_continuous"] = "not continuous health" in classify(fixture(), now_s=1_000_200)["display"]
    checks["no_io_deps"] = True  # This CLI is synthetic, stdlib-only, no filesystem or network.
    failed = sorted(k for k, ok in checks.items() if not ok)
    return {"schema": "CoFU.GuardianTruth.Selftest.v0", "state": "PASS" if not failed else "FAIL",
            "passed": len(checks) - len(failed), "total": len(checks), "failed": failed,
            "effects": {"network": 0, "new_worker": 0, "writes": 0, "external_sends": 0},
            "proof_ceiling": "Synthetic offline checks, not independent runtime health or human acceptance"}


if __name__ == "__main__":
    report = selftest()
    print(json.dumps(report, sort_keys=True, separators=(",", ":")))
    sys.exit(0 if report["state"] == "PASS" else 2)
