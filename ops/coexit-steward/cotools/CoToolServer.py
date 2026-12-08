"""CoToolServer r0 - READ-ONLY OpenAPI tool server for CoChat (Open WebUI) on 127.0.0.1:4100. No writes, no shell input,
no secrets, no drained ChatGPT content (tool output can reach a frontier model if one is selected).
Run with LiteLLM's python (has fastapi + uvicorn)."""
import json, subprocess
from fastapi import FastAPI, Query
import uvicorn
CS = r"D:\.RickOnLimits\CoSteward"; PY = r"C:\Python314\python.exe"
app = FastAPI(title="CoTools (read-only)", version="0.1", description="Live, read-only facts about X2 and CoCivium work: health, status, discovery queue, accounts registry (no addresses), sessions, recent receipts, toolbelt.")
def run(args, t=90): return subprocess.run(args, capture_output=True, text=True, timeout=t).stdout
def latest_by_fp(p):
    d = {}
    for l in open(p, encoding="utf-8"):
        try: o = json.loads(l); d[o["fp"]] = o
        except Exception: pass
    return d
@app.get("/health", operation_id="get_health", summary="X2 service-level objectives over the last 7 days (availability, freshness, error budget)")
def health(): return {"report": run([PY, CS + r"\CoHealth.py", "report"]).splitlines()}
@app.get("/status", operation_id="get_status", summary="One-glance status of X2: services up, keys present (never values), scheduled tasks, spend, queue sizes")
def status(): return {"status": run(["pwsh", "-NoProfile", "-File", CS + r"\STATUS.ps1"]).splitlines()}
@app.get("/discovery", operation_id="get_discovery", summary="Open work items from the daily local discovery scan, grouped by repo and category")
def discovery(limit: int = Query(20, le=200)):
    items = [o for o in latest_by_fp(CS + r"\discovery\queue.jsonl").values() if o.get("status") == "new"]
    by = {}
    for o in items: by[o["repo"] + "/" + o["category"]] = by.get(o["repo"] + "/" + o["category"], 0) + 1
    return {"open": len(items), "by_repo_category": by, "sample": [{k: o[k] for k in ("repo", "path", "category", "detail")} for o in items[:limit]]}
@app.get("/accounts", operation_id="get_accounts", summary="Registry of AI/email/code/infra accounts: provider, role, plan, status (active, dormant, ignore). Never passwords or addresses.")
def accounts(status: str = ""):
    a = json.load(open(CS + r"\registry\accounts.json", encoding="utf-8"))["accounts"]
    return [{k: x.get(k) for k in ("id", "provider", "kind", "identity", "plan", "purpose", "status")} for x in a if not status or status.lower() in x.get("status", "").lower()]
@app.get("/sessions", operation_id="get_sessions", summary="Live work lanes across AI providers and where each one's HANDOFF lives")
def sessions(): return json.load(open(CS + r"\registry\sessions.json", encoding="utf-8"))["sessions"]
@app.get("/receipts", operation_id="get_receipts", summary="Most recent job receipts: what the machines actually did, newest last")
def receipts(n: int = Query(15, le=100)):
    out = []
    for l in open(CS + r"\receipts.jsonl", encoding="utf-8").read().splitlines()[-n:]:
        try: o = json.loads(l); out.append({k: o[k] for k in list(o)[:8]})
        except Exception: pass
    return out
@app.get("/toolbelt", operation_id="get_toolbelt", summary="How sessions and agents reach X2's tools, services and scheduled jobs")
def toolbelt(): return {"toolbelt": open(CS + r"\TOOLBELT.md", encoding="utf-8").read()}
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=4100, log_level="warning")
