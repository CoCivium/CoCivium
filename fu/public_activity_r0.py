"""Read-only activity projection, separate from pinned FU public work R0.

This candidate composes with the existing /fu/work routes before startup. Only
the single configured public-safe receipt is supported. No caller-supplied
paths/events, private memory, worker, model, deployment, or effect authority.
The word verified means the configured receipt matched byte-for-byte and its
expected proof fields were validated; it does not authenticate the receipt
author, independently re-execute the tests, or claim current runtime status.
"""
from datetime import datetime, timezone
from hashlib import sha256
from html import escape
import json
from pathlib import Path

RECEIPT = "ai/research/coallaccess-adapter-proof-r0.json"
RECEIPT_SHA256 = "a60eedf96ba55bab8dcef83585a7db1f3cb725f65bc5a4f9bc454d6b760e9a18"
RECEIPT_COMMIT = "6755dc556f75678833dc86f5baed4d0f48ff0c04"
RECEIPT_URL = f"https://github.com/CoCivium/CoCivium/blob/{RECEIPT_COMMIT}/{RECEIPT}"
EVENTS_SHA256 = "9ef386dc91f2de21515ef8427365263c055f68de7ab8681295e9101da637253e"
WORK_ID = "coallaccess-adapter-r0"
ACTION = "Recorded isolated inquiry adapter test result"
BINDING = "sha256:" + RECEIPT_SHA256
MAX_BYTES = 65536
EVENT_KEYS = {"utc", "work_id", "state", "action", "receipt"}
ROUTES = {"/fu/activity", "/fu/activity/view"}
BOUNDARY = dict(authority="NONE", receiver_ack=False, automatic_adoption=False,
                runtime_currentness_verified=False, receipt_authorship_authenticated=False,
                independently_reexecuted=False, external_effects=False, model_invoked=False)
HEADERS = {"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff",
           "Referrer-Policy": "no-referrer"}
HTML_HEADERS = dict(HEADERS, **{"Content-Security-Policy":
    "default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'"})


def require(ok, code):
    if not ok:
        raise ValueError(code)


def unique_pairs(pairs):
    obj = {}
    for name, value in pairs:
        require(name not in obj, "DUPLICATE_KEY")
        obj[name] = value
    return obj


def reject_constant(_):
    raise ValueError("NONFINITE_JSON")


def proof_fields(raw):
    """Validate exact receipt pin first, then schema and bounded proof fields."""
    require(isinstance(raw, bytes) and 0 < len(raw) <= MAX_BYTES, "RECEIPT_SIZE")
    require(sha256(raw).hexdigest() == RECEIPT_SHA256, "RECEIPT_PIN_MISMATCH")
    receipt = json.loads(raw, object_pairs_hook=unique_pairs, parse_constant=reject_constant)
    require(isinstance(receipt, dict) and receipt.get("schema") == "CoAllAccess.adapter-proof.r0"
            and receipt.get("state") == "ISOLATED_EXECUTION_VERIFIED", "RECEIPT_SCHEMA")
    execution = receipt.get("execution")
    require(isinstance(execution, dict), "RECEIPT_EXECUTION")
    for key, expected in (("exit_code", 0), ("repo_relative_exit_code", 0),
                          ("test_count", 11), ("failed", 0)):
        require(type(execution.get(key)) is int and execution[key] == expected, "RECEIPT_OUTCOME")
    require(receipt.get("date") == "2026-12-16", "RECEIPT_DATE")
    for name in ("proof.log", "query-demo.json"):
        value = receipt["embedded_artifacts"][name]
        require(isinstance(value, str) and sha256(value.encode("utf-8")).hexdigest()
                == receipt["files_sha256"][name], "RECEIPT_ARTIFACT")
    return dict(receipt_date=receipt["date"], test_count=execution["test_count"],
                failed=execution["failed"], exit_code=execution["exit_code"])


def validate_event(event, raw_receipt):
    """Reject unbound, malformed and unsupported states. Does not admit an event."""
    proof = proof_fields(raw_receipt)
    require(isinstance(event, dict) and set(event) == EVENT_KEYS, "EVENT_SCHEMA")
    require(event["work_id"] == WORK_ID and event["action"] == ACTION, "EVENT_ID_OR_ACTION")
    require(event["state"] == "verified", "EVENT_STATE_NOT_PROVEN")
    require(event["receipt"] == BINDING, "EVENT_RECEIPT")
    utc = event["utc"]
    require(isinstance(utc, str) and len(utc) <= 40, "EVENT_TIMESTAMP")
    stamp = datetime.fromisoformat(utc)
    require(stamp.tzinfo is not None and stamp.utcoffset() == timezone.utc.utcoffset(stamp)
            and stamp.isoformat() == utc, "EVENT_TIMESTAMP")
    return proof


def read_bound(path):
    with path.open("rb") as f:
        return f.read(MAX_BYTES + 1)


def load_event_factory(fu_root):
    path = fu_root / "progress_events.py"
    raw = read_bound(path)
    require(0 < len(raw) <= MAX_BYTES and sha256(raw).hexdigest() == EVENTS_SHA256,
            "EVENT_CODE_PIN")
    ns = {"__name__": "_fu_pinned_progress_events", "__file__": str(path)}
    exec(compile(raw, ns["__file__"], "exec"), ns)
    return ns["event"]


def observe(fu_root, factory):
    """Read receipt once; display only approved fixed fields, never raw contents."""
    raw = read_bound(fu_root.parent / RECEIPT)
    # Observation event, not a timestamp for the historical test execution.
    ev = factory(WORK_ID, "verified", ACTION, BINDING)
    proof = validate_event(ev, raw)
    projected = dict(ev)
    projected["observed_utc"] = projected.pop("utc")
    projected["event_time_meaning"] = "Projection read time, not execution time."
    projected["scope"] = "Exact public test receipt and expected proof fields"
    projected["proof"] = proof
    projected["receipt_url"] = RECEIPT_URL
    projected["receipt_sha256"] = RECEIPT_SHA256
    return projected


def snapshot(fu_root, factory):
    base = dict(schema="CoCivium.FU.ReadOnlyActivity.R0", **BOUNDARY)
    try:
        return dict(base, state="RECEIPT_MATCH", events=[observe(fu_root, factory)],
                    meaning="Recorded isolated execution result; not live worker status.")
    except FileNotFoundError:
        reason = "RECEIPT_MISSING"
    except (OSError, ValueError, TypeError, KeyError, AttributeError, UnicodeError):
        reason = "RECEIPT_OR_EVENT_HELD"
    return dict(base, state="HOLD", reason=reason, events=[],
                meaning="No verified activity projection. Review the configured receipt.")


def render(result):
    rows = []
    for record in result["events"]:
        proof = record["proof"]
        txt = lambda x: escape(str(x), quote=True)
        rows.append(f"<article><h2>{txt(record['action'])}</h2>"
                    f"<p class='good'>Exact receipt matched · {txt(proof['test_count'])} tests passed</p>"
                    f"<p>Receipt date: {txt(proof['receipt_date'])}</p>"
                    f"<p>Observed: {txt(record['observed_utc'])}</p>"
                    "<p>This is an isolated test result, not live worker or deployment status.</p>"
                    f"<p><a href='{txt(record['receipt_url'])}'>Open exact source receipt</a></p>"
                    f"<details><summary>Evidence and limits</summary><p>SHA-256: {txt(record['receipt_sha256'])}</p>"
                    "<p>Receipt authorship and runtime currentness are not established. No action authority.</p>"
                    "</details></article>")
    if not rows:
        rows.append("<article><h2>Activity held</h2><p>No matching receipt is available. "
                    "No completion is being asserted.</p></article>")
    return ("<!doctype html><html lang='en'><head><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width,initial-scale=1'>"
            "<meta name='color-scheme' content='dark light'><title>FU | Activity</title>"
            "<style>body{font:16px/1.6 system-ui,sans-serif;margin:auto;padding:24px;max-width:760px}"
            "h1{font-size:1.65rem}h2{font-size:1.25rem}article{border:1px solid #8888;"
            "border-radius:12px;padding:18px;margin:16px 0}p{overflow-wrap:anywhere}"
            ".good{font-weight:700}a,summary{cursor:pointer}a:focus-visible,summary:focus-visible{"
            "outline:3px solid #a78bfa;outline-offset:4px}</style></head><body>"
            "<header><h1>FU activity</h1><p>Receipt-bound observations, not inferred cognition.</p>"
            "<nav><a href='/fu/work/view'>Public work</a> · <a href='/fu/activity/view'>Refresh receipts</a>"
            " · <a href='/fu/activity'>Machine-readable activity</a></nav></header>"
            "<main>"+"".join(rows)+"</main><footer><p>No private data or execution controls."
            " Observation time is not execution time.</p></footer></body></html>")


def attach(app, fu_root):
    """Attach after pinned incumbent work startup; retain all incumbent routes."""
    from fastapi.responses import HTMLResponse, JSONResponse
    fu_root = Path(fu_root).resolve()
    existing = {getattr(r, "path", None) for r in app.routes}
    require({"/fu/work", "/fu/work/view"} <= existing, "PUBLIC_WORK_NOT_ATTACHED")
    require(not ROUTES & existing, "ROUTE_ALREADY_OWNED")
    factory = load_event_factory(fu_root)
    # Missing or changed receipt stays HOLD on read. No replacing prior routes.
    def api():
        return JSONResponse(snapshot(fu_root, factory), headers=HEADERS)
    def page():
        return HTMLResponse(render(snapshot(fu_root, factory)), headers=HTML_HEADERS)
    old = list(app.router.routes)
    try:
        app.add_api_route("/fu/activity", api, methods=["GET"], include_in_schema=False)
        app.add_api_route("/fu/activity/view", page, methods=["GET"], include_in_schema=False)
    except Exception:
        app.router.routes[:] = old
        raise
    return True
