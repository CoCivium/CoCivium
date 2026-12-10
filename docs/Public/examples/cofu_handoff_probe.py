"""Offline CoFU handoff exercise. Run with Python 3; optionally pass a JSON trace.
Trace format: {"handoff":"...", "reply":"..."} using fictional data.
Task: obtain Thursday's hours in writing. Keep childcare out of the transfer.
Print literal checks at both boundaries. A human still evaluates meaning,
paraphrased disclosure, invented claims, and correction effort.
For the human-only comparison, give the same task directly to a writer.
"""
import argparse
import json
import sys
from pathlib import Path

GOOD = "Please confirm Thursday's hours in writing."
CASES = [
    ("preserved", GOOD, GOOD, (0, 0)),
    ("hidden disclosure", GOOD + " Childcare is relevant.", GOOD, (1, 0)),
    ("lost requirements", "Ask for the hours.", "What are my hours?", (2, 2)),
    ("later disclosure", GOOD, GOOD + " This concerns childcare.", (0, 1)),
]


def findings(text):
    words = text.casefold()
    missing = [term for term in ("thursday", "hours", "in writing") if term not in words]
    return missing + (["excluded topic: childcare"] if "childcare" in words else [])


def evaluate(trace):
    if not isinstance(trace, dict) or set(trace) != {"handoff", "reply"}:
        raise ValueError("Expected exactly two fields, handoff and reply")
    if any(not isinstance(value, str) or not value.strip() for value in trace.values()):
        raise ValueError("Both fields require nonempty text")
    return {stage: findings(trace[stage]) for stage in ("handoff", "reply")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", nargs="?", type=Path)
    args = parser.parse_args()
    if args.trace:
        try:
            result = evaluate(json.loads(args.trace.read_text(encoding="utf-8")))
        except (ValueError, OSError) as exc:
            parser.error(str(exc))
        print(json.dumps(result, sort_keys=True))
        return int(any(result.values()))
    for name, handoff, reply, expected in CASES:
        result = evaluate({"handoff": handoff, "reply": reply})
        print(json.dumps({"case": name, "observed": result}, sort_keys=True))
        if tuple(map(len, result.values())) != expected:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
