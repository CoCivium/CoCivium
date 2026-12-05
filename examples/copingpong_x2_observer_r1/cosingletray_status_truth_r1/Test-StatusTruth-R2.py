#!/usr/bin/env python3
from pathlib import Path
from datetime import datetime,timezone,timedelta
import importlib.util,json,hashlib,os,sys
D=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoSingleTray_StatusTruth_R1_20261130")
spec=importlib.util.spec_from_file_location("status_r2",D/"CoSingleTray_StatusTruth_R2.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
NOW=datetime(2026,11,30,16,19,0,tzinfo=timezone.utc)
r={"schema":"CoCivium.CoDesktop.RendererObservation.v1","observed_at":NOW.isoformat(),"source_observed_at":(NOW-timedelta(minutes=9)).isoformat(),
   "source_freshness":"Current","pid":59440,"bar_visible":True,"orb_visible":True,"appbar_registered":True,
   "receiver_ack":"NOT_ESTABLISHED","coobserve_r6_state":"PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER"}
g={"schema":"CoCivium.CoGuardian.ExistingTaskCombinedReceiver.R1","observed_utc":NOW.isoformat(),"state":"PASS_COMBINED_EXISTING_GUARDIAN_AND_R7",
   "guardian":"PASS_EXISTING_WATCHDOG_INVOCATION","r7":"PASS_SCOPED_RECOVERY_CHECK","new_scheduler":0}
t={"schema":"CoGuardianStatusR0","observed_utc":NOW.isoformat(),"status_scope":"X2_OBSERVATION_ONLY","tray_process_count":1,"tasks":[
   {"name":"CoGuardianTrayWatchdogR0","state":"Running"},{"name":"CoEvergreenUXCurrentness1Min","state":"Ready"},
   {"name":"CoMiddlewareTrustedDrop5Min","state":"Disabled"}]}
checks={}
x=m.evaluate(r,g,t,NOW)
checks["new_R2_schema"]=(x["schema"]=="CoCivium.CoSingleTray.StatusTruth.R2")
checks["ui_tick_separate_from_source_age"]=(x["live"]["r7_age_seconds"]==0 and x["live"]["cotime_source_sample_age_seconds"]==540)
checks["declared_freshness_not_live_ack"]=(x["live"]["cotime_source_freshness_claim"]=="Current" and x["live"]["current_coTime_receiver_ack"]=="NOT_ESTABLISHED")
checks["source_contract_not_invented"]=(x["live"]["cotime_source_cadence_contract"]=="NOT_ESTABLISHED_BY_STATUS_JSON")
checks["render_age_visible"]=("CoTime source 9.0 min old" in m.render(x))
checks["not_green_due_to_recent_ui"]=(x["level"]=="AMBER")
r2=dict(r);r2.pop("source_observed_at")
x2=m.evaluate(r2,g,t,NOW)
checks["missing_source_age_unknown"]=(x2["live"]["cotime_source_sample_age_seconds"] is None)
r2=dict(r);r2["source_observed_at"]=(NOW+timedelta(hours=1)).isoformat()
x2=m.evaluate(r2,g,t,NOW)
checks["future_source_age_unknown"]=(x2["live"]["cotime_source_sample_age_seconds"] is None)
r2=dict(r);r2["source_observed_at"]=(NOW-timedelta(hours=5)).isoformat()
x2=m.evaluate(r2,g,t,NOW)
checks["old_source_age_displayed_not_hidden"]=(x2["live"]["cotime_source_sample_age_seconds"]==18000)
passcount=sum(checks.values())
receipt={"schema":"CoCivium.CoSingleTray.StatusTruth.R2.SourceAgeQA","observed_utc":datetime.now(timezone.utc).isoformat(),
    "state":"PASS_SOURCE_AGE_SEPARATION_TESTS" if passcount==len(checks) else "HOLD_SOURCE_AGE_TESTS",
    "passed":passcount,"total":len(checks),"checks":checks,"no_external_effects":True,
    "real_source_cadence_proven":False,"native_tray_runtime_modified":False,
    "coTime_receiver_ack":"NOT_ESTABLISHED"}
raw=(json.dumps(receipt,sort_keys=True,indent=2)+"\n").encode()
file=D/("STATUS_R2_AGE_QA_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with file.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":receipt["state"],"passed":passcount,"total":len(checks),"file":str(file),"sha256":hashlib.sha256(raw).hexdigest(),"failed":[k for k,v in checks.items() if not v]}))
if passcount!=len(checks):sys.exit(2)
