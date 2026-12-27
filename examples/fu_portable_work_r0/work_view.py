"""FU read-only work projection adapter. No persistence or effect authority.

Attach only to an existing, qualified FU app, with operator-supplied source
descriptors and a real private-access check. Default: private records omitted.
No request-controlled filesystem paths, model calls, learning or scheduler.
This is a candidate, not an authenticated service or a new work authority.
"""
from dataclasses import dataclass
from pathlib import Path
import hashlib
import re

MAX_BYTES = 262144

@dataclass(frozen=True)
class WorkSource:
    work_id: str
    source_sha256: str
    path: Path
    visibility: str
    decoder: object

def check_source(s):
    if not isinstance(s, WorkSource) or not re.fullmatch(r"[a-zA-Z0-9._:-]{1,160}", s.work_id):
        raise ValueError("WORK_ID")
    if not re.fullmatch(r"[a-f0-9]{64}", s.source_sha256):
        raise ValueError("SOURCE_PIN")
    if s.visibility not in ("PUBLIC", "PRIVATE") or not callable(s.decoder):
        raise ValueError("SOURCE_DESCRIPTOR")
    if not isinstance(s.path, Path) or not s.path.is_absolute():
        raise ValueError("CONFIG_PATH")

def observe(s):
    """Decoder is trusted installed code, not executable content from source."""
    base = dict(work_id=s.work_id, expected_sha256=s.source_sha256,
                authority="NONE", receiver_ack=False, automatic_adoption=False,
                source_truth_verified=False, runtime_currentness_verified=False)
    try:
        with s.path.open("rb") as f:
            raw=f.read(MAX_BYTES+1)
        if not 0<len(raw)<=MAX_BYTES:
            return dict(base, state="HOLD", reason="SOURCE_SIZE")
        if hashlib.sha256(raw).hexdigest()!=s.source_sha256:
            return dict(base, state="HOLD", reason="SOURCE_PIN_MISMATCH")
        p=s.decoder(raw,s.source_sha256,s.work_id)
        if not isinstance(p,dict) or p.get("work_id")!=s.work_id:
            return dict(base,state="HOLD",reason="WORK_ID_MISMATCH")
        # Decoder projections are data, not commands. Do not let source or
        # decoder assert authority in the outer observation.
        if p.get("authority")!="NONE" or p.get("receiver_ack") is not False or p.get("automatic_adoption") is not False:
            return dict(base,state="HOLD",reason="AUTHORITY_BOUNDARY")
        return dict(base,state="SOURCE_MATCH",projection=p,
                    meaning="Exact configured source read; not adoption or verified operational currentness.")
    except FileNotFoundError:
        return dict(base,state="HOLD",reason="SOURCE_MISSING")
    except Exception:
        return dict(base,state="HOLD",reason="SOURCE_UNREADABLE_OR_DECODER_REJECTED")

def install(app, sources, *, authorize_private=None):
    """Register a read-only view. The app must provide its own authentication.
    Omitting private authorization hides private identities, counts and contents.
    Callback must be a synchronous, trusted access-control function.
    """
    from fastapi import Request
    from fastapi.responses import JSONResponse
    srcs=tuple(sources)
    seen=set()
    for s in srcs:
        check_source(s)
        if s.work_id in seen:
            raise ValueError("DUPLICATE_WORK_ID")
        seen.add(s.work_id)
    if any(getattr(r,"path",None)=="/fu/work" for r in app.routes):
        raise ValueError("ROUTE_ALREADY_OWNED")
    if authorize_private is not None and not callable(authorize_private):
        raise ValueError("PRIVATE_ACCESS_CHECK")

    def view(request: Request):
        allow=False
        if authorize_private is not None:
            try: allow=authorize_private(request) is True
            except Exception: pass
        rows=[observe(s) for s in srcs if s.visibility=="PUBLIC" or allow]
        state="HOLD_SOURCE" if any(x["state"]=="HOLD" for x in rows) else ("SOURCE_MATCH" if rows else "NO_VISIBLE_WORK")
        return JSONResponse({"schema":"CoCivium.FU.ReadOnlyWorkView.R0",
            "state":state,"here_now":"Configured source-bound work, read only.",
            "meaning":"Observations are not accepted work or current execution authority.",
            "next_safe_action":"Review held sources and proposed work through the elected owner.",
            "work":rows,"authority":"NONE","receiver_ack":False,
            "automatic_adoption":False,"model_invoked":False,
            "external_effects":False},headers={"Cache-Control":"no-store"})
    app.add_api_route("/fu/work",view,methods=["GET"],include_in_schema=False)
    return view
