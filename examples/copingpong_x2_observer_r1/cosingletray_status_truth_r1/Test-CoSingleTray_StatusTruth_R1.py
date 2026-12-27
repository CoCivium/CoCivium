#!/usr/bin/env python3
"""R1 deterministic status classification QA. No OS/task side effects."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import importlib.util, json, copy, hashlib, os, sys
ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("tray_model",ROOT/"CoSingleTray_StatusTruth_R1.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
N=datetime(2026,11,30,16,30,tzinfo=timezone.utc)
R={"schema":"CoCivium.CoDesktop.RendererObservation.v1","observed_at":N.isoformat(),"pid":59440,
   "bar_visible":True,"orb_visible":True,"appbar_registered":True,
   "receiver_ack":"NOT_ESTABLISHED","coobserve_r6_state":"PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER"}
G={"schema":"CoCivium.CoGuardian.ExistingTaskCombinedReceiver.R1","observed_utc":N.isoformat(),
   "state":"PASS_COMBINED_EXISTING_GUARDIAN_AND_R7","guardian":"PASS_EXISTING_WATCHDOG_INVOCATION",
   "r7":"PASS_SCOPED_RECOVERY_CHECK","new_scheduler":0}
S={"schema":"CoGuardianStatusR0","observed_utc":N.isoformat(),"status_scope":"X2_OBSERVATION_ONLY",
   "tray_process_count":1,"tasks":[{"name":"CoGuardianTrayWatchdogR0","state":"Running"},
                              {"name":"CoEvergreenUXCurrentness1Min","state":"Ready"},
                              {"name":"CoMiddlewareTrustedDrop5Min","state":"Disabled"}]}
def run(r=None,g=None,s=None):
    return m.evaluate(r or copy.deepcopy(R),g or copy.deepcopy(G),s or copy.deepcopy(S),N)
checks={}
a=run()
checks["real_shape_amber_not_fake_red"]=(a["level"]=="AMBER" and a["state"]=="PASS_READ_ONLY_CLASSIFICATION")
checks["running_not_failure"]=(a["scheduler"]["counts"]["running"]==1 and not a["errors"])
checks["disabled_intent_not_automatic_fault"]=(a["scheduler"]["counts"]["disabled_unverified"]==1 and "INTENT_UNVERIFIED" in a["scheduler"]["items"][2]["state_code"])
checks["current_ack_not_established"]=(a["live"]["current_coTime_receiver_ack"]=="NOT_ESTABLISHED")
checks["native_pid_without_os_census_not_enough"]=(a["live"]["native_owner_process_census"]=="NOT_VERIFIED_BY_THIS_JSON_ONLY")
checks["no_tray_owner_created"]=(a["explanation"]["additional_tray_icon_created"] is False)
s=copy.deepcopy(S);s["tasks"][2]["state"]="Ready"
checks["all_healthy_teal_not_green"]=(run(s=s)["level"]=="TEAL")
s=copy.deepcopy(S);s["tasks"][0]["state"]="Queued";s["tasks"][2]["state"]="Ready"
checks["queued_is_not_failure"]=(run(s=s)["level"]=="TEAL" and run(s=s)["scheduler"]["items"][0]["state_code"]=="QUEUED_NOT_FAILED")
s=copy.deepcopy(S);s["tasks"][0]["state"]="Nonsense"
checks["unknown_task_state_hold"]=(run(s=s)["level"]=="AMBER")
s=copy.deepcopy(S);s["tasks"]=[]
checks["missing_task_list_hold"]=(run(s=s)["state"].startswith("HOLD"))
s=copy.deepcopy(S);s["tray_process_count"]=2
checks["duplicate_guardian_tray_hold"]=(run(s=s)["state"].startswith("HOLD"))
s=copy.deepcopy(S);s["observed_utc"]=(N-timedelta(seconds=181)).isoformat()
checks["stale_task_snapshot_hold"]=(run(s=s)["state"].startswith("HOLD"))
s=copy.deepcopy(S);s["observed_utc"]=(N+timedelta(seconds=31)).isoformat()
checks["future_task_snapshot_hold"]=(run(s=s)["state"].startswith("HOLD"))
r=copy.deepcopy(R);r["observed_at"]=(N-timedelta(seconds=91)).isoformat()
checks["stale_r7_hold"]=(run(r=r)["state"].startswith("HOLD"))
r=copy.deepcopy(R);r["bar_visible"]=False
checks["bar_invisible_hold"]=(run(r=r)["state"].startswith("HOLD"))
r=copy.deepcopy(R);r["receiver_ack"]="ESTABLISHED"
checks["unsupported_current_ack_claim_hold"]=(run(r=r)["state"].startswith("HOLD"))
g=copy.deepcopy(G);g["observed_utc"]=(N-timedelta(seconds=151)).isoformat()
checks["stale_guardian_hold"]=(run(g=g)["state"].startswith("HOLD"))
g=copy.deepcopy(G);g["state"]="TASK_WARNING"
checks["guardian_not_pass_hold"]=(run(g=g)["state"].startswith("HOLD"))
g=copy.deepcopy(G);g["new_scheduler"]=1
checks["unexpected_scheduler_hold"]=(run(g=g)["state"].startswith("HOLD"))
g=copy.deepcopy(G);g["schema"]="MadeUp"
checks["foreign_guardian_schema_hold"]=(run(g=g)["state"].startswith("HOLD"))
s=copy.deepcopy(S);s["status_scope"]="OTHER"
checks["foreign_task_scope_hold"]=(run(s=s)["state"].startswith("HOLD"))
# Selected expected strings must appear in the static preview, with accessible content.
html=m.render(a)
checks["html_static_no_scripts"]=("<script" not in html.lower() and "<html" in html)
checks["html_accurate_no_global_quit"]=("no working global Quit" in html)
checks["html_responsive"]=("@media(max-width:770px)" in html and "<table" in html)
checks["html_escape_label"]=(m.esc('<untrusted>')=="&lt;untrusted&gt;")
passed=sum(bool(x) for x in checks.values())
receipt={"schema":"CoCivium.CoSingleTray.StatusTruth.R1.SyntheticQA",
 "observed_utc":datetime.now(timezone.utc).isoformat(),
 "state":"PASS_STATUS_MODEL_NEGATIVE_CONTROLS" if passed==len(checks) else "HOLD_STATUS_MODEL_TESTS",
 "passed":passed,"total":len(checks),"checks":checks,
 "live_ui_mutated":False,"tasks_mutated":False,"native_tray_owner_created":False,
 "new_scheduler":0,"external_send":0,"human_ux_acceptance":"UNPROVEN",
 "nonclaims":m.NONCLAIMS}
raw=(json.dumps(receipt,sort_keys=True,indent=2)+"\n").encode()
dest=ROOT/("STATUS_MODEL_QA_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with dest.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":receipt["state"],"passed":passed,"total":len(checks),
 "failed":[k for k,v in checks.items() if not v],"receipt":str(dest),"sha256":hashlib.sha256(raw).hexdigest()}))
if passed!=len(checks):sys.exit(2)
