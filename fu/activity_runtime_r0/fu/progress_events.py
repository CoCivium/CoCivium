"""Bounded, public-safe FU activity event projection."""
import json
from datetime import datetime, timezone

STATES = {"active", "waiting", "failed", "verified"}
def event(work_id, state, action, receipt=None):
    if state not in STATES or not work_id or not action:
        raise ValueError("invalid event")
    if state == "verified" and not receipt:
        raise ValueError("verified requires receipt reference")
    return {"utc": datetime.now(timezone.utc).isoformat(),
            "work_id": work_id, "state": state, "action": action,
            "receipt": receipt}

def encode(record):
    return json.dumps(record, ensure_ascii=True)

if __name__ == "__main__":
    assert event("canary", "active", "checking")["state"] == "active"
    try:
        event("canary", "verified", "checking")
    except ValueError:
        pass
    else:
        raise AssertionError("missing receipt accepted")
    print(encode(event("canary", "waiting", "independent verification")))
