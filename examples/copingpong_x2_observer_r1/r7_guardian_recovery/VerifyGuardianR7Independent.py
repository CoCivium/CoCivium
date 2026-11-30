#!/usr/bin/env python3
"""Independent exact X2 scheduled Guardian-to-R7 recovery readback. No machine mutations."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import subprocess, json, time, os, sys
D=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0")
R7=Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7")
U=Path(r"D:\CoCivium\CoFarm\CoObserve_IsolatedReceiver_20261130_R6\RECEIVER_ACK_R6.json")
G=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianTray_R0_20261114\CoGuardianWatchdog_R0.vbs")
EVENT=D/"events"/"event_20261130T1429068378187Z_48376173c0a748f4a73b54241c72dc94.json"
FAIL=D/"crash_recovery_receipt_20261130T1428428963891Z.json"
PINS={"CoGuardianPlusR7_R5.vbs":"0c9cfd9bff91333b4ac1e416ab71151c8b4a813229d0026f907800314fbdaa1b",
 "Invoke-CoGuardianAndR7_R5.ps1":"dceb30cfaf337cf2d7acbce4506b5e76c505a0284aac1dae3832221db2c02380",
 "Invoke-CoBarR7Recovery_R2.ps1":"e451485d38cb067b99354f0e62753b9582a4c61cd6860734f84cd56dc35dc71e"}
def H(p):return sha256(p.read_bytes()).hexdigest()
def J(p):return json.loads(p.read_bytes())
def need(v,label):
 if not v:raise ValueError(label)
def iso(v):return datetime.fromisoformat(v.replace("Z","+00:00")).astimezone(timezone.utc)
def ps(command):
 p=subprocess.run(["pwsh","-NoProfile","-NonInteractive","-Command",command],text=True,capture_output=True,timeout=16)
 need(p.returncode==0,"POWERSHELL_READBACK_"+p.stderr[:90])
 return json.loads(p.stdout)
def current():
 s=J(R7/"renderer_status.json")
 need(s["pid"]==59440,"WRONG_LIVE_PID")
 need(s["bar_visible"] and s["orb_visible"] and s["appbar_registered"],"INVISIBLE_BAR")
 need(s["coobserve_r6_state"]=="PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER","R6_NOT_PICKED_UP")
 need(s["receiver_ack"]=="NOT_ESTABLISHED","UNJUSTIFIED_COTIME_ACK")
 need(s["coobserve_r6_human_input"]==0 and s["coobserve_r6_new_schedulers"]==0,"SCOPED_BOUNDARY")
 need((datetime.now(timezone.utc)-iso(s["observed_at"])).total_seconds()<90,"STATUS_STALE")
 return s
qa={"schema":"CoCivium.CoBarR7.GuardianUnattendedCrashRecoveryIndependentQA.R0",
 "observed_utc":datetime.now(timezone.utc).isoformat(),
 "state":"HOLD_INDEPENDENT_QA",
 "coverage":"EXACT_X2_R7_AND_ORIGINAL_GUARDIAN_TASK_ONLY",
 "ux_state":"UX_ACCEPTANCE_UNPROVEN",
 "no_new_schedulers":True,"no_external_sends":True,
 "nonclaims":["BOUNDED_RECOVERY_NE_COLD_REBOOT_PROOF","ONE_HOST_NE_OFF_HOST_FAILOVER",
   "HISTORICAL_R6_NE_CURRENT_WORK","NATIVE_UI_VISIBLE_NE_HUMAN_ACCEPTANCE",
   "LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
   "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
   "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
   "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY"]}
try:
 for n,v in PINS.items():need(H(D/n)==v,"SOURCE_DRIFT_"+n)
 need(H(G)=="fb6b0b7725b7497d3dc042cf7ca04eb14b0e735169e303649cac096f475f532b","GUARDIAN_ORIGINAL_DRIFT")
 need(H(U)=="84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a","R6_DRIFT")
 e=J(EVENT);need(e["state"]=="PASS_UNEXPECTED_R7_PROCESS_RECOVERED" and e["original_pid"]==60000 and e["launched_pid"]==59440 and e["live_ack_verified"] and e["new_scheduler"]==0,"RECOVERY_EVENT")
 f=J(FAIL);need(f["state"]=="HOLD_SCHEDULED_AUTO_RECOVERY" and f["fallback_restored_pid"] is None,"FAILURE_HISTORY_DISAPPEARED")
 s=current()
 ack=R7/"r5_r6_receiver_ack_59440.json"
 a=J(ack);need(a["receiver_pid"]==59440 and a["work_id"]=="CoObserve.IsolatedReceiver.20261130.R6" and a["source_ack_sha256"]==H(U),"NEW_RECEIVER_ACK")
 need(H(ack)==s["coobserve_r6_ack_sha256"]==e["new_ack_sha256"],"R7_STATUS_ACK_LINK")
 need(not a["user_acceptance"] and a["host_currentness_ack"]=="NOT_ESTABLISHED","UNSUPPORTED_ACCEPTANCE")
 need(H(R7/"r5_r6_receiver_ack_60000.json")=="d51848878143e022e28338066f85127f2268ceeded4e3317600237c032b21ad0","OLD_ACK_MUTATED")
 status=J(D/"guardian_r7_task_status.json")
 need(status["state"]=="PASS_COMBINED_EXISTING_GUARDIAN_AND_R7" and status["guardian"]=="PASS_EXISTING_WATCHDOG_INVOCATION" and status["r7"]=="PASS_SCOPED_RECOVERY_CHECK","COMBINED_STATUS")
 need(iso(status["observed_utc"])>=iso(e["utc"])-__import__("datetime").timedelta(seconds=10),"COMBINED_STATUS_TIME")
 query=r"""$t=Get-ScheduledTask -TaskName 'CoGuardianTrayWatchdogR0';$i=Get-ScheduledTaskInfo -TaskName 'CoGuardianTrayWatchdogR0';$p=@(Get-CimInstance Win32_Process -Filter "Name='pwsh.exe'" | Where-Object {$_.CommandLine -match 'Start-CoDesktopR5_R[0-9]+\.ps1'}|Select-Object ProcessId,CommandLine);[pscustomobject]@{action=($t.Actions|ForEach-Object{$_.Execute+' '+$_.Arguments}) -join ';';principal=$t.Principal.UserId;logon=[string]$t.Principal.LogonType;multiple=[string]$t.Settings.MultipleInstances;task_last=$i.LastRunTime.ToUniversalTime().ToString('o');task_result=$i.LastTaskResult;processes=$p;old_60000=($null -ne (Get-CimInstance Win32_Process -Filter 'ProcessId=60000'))} | ConvertTo-Json -Depth 5 -Compress"""
 task=ps(query)
 need(task["action"].lower().startswith("wscript.exe ") and "CoGuardianPlusR7_R5.vbs" in task["action"],"TASK_ACTION_DRIFT")
 need(task["principal"]=="Owner" and task["logon"]=="Interactive" and task["multiple"]=="IgnoreNew" and task["task_result"]==0,"TASK_POLICY_OR_RESULT")
 need(iso(task["task_last"])>=iso(e["utc"])-__import__("datetime").timedelta(seconds=10),"SCHEDULE_NOT_WITNESSED")
 need(not task["old_60000"],"OLD_PID_ALIVE")
 procs=task["processes"]
 if isinstance(procs,dict):procs=[procs]
 need(len(procs)==1 and procs[0]["ProcessId"]==59440 and "Start-CoDesktopR5_R7.ps1" in procs[0]["CommandLine"],"MULTIPLE_OR_WRONG_NATIVE_OWNERS")
 for _ in range(135):
  time.sleep(.2)
  later=current()
  if later["coobserve_r6_check_utc"]!=s["coobserve_r6_check_utc"]:break
 need(later["coobserve_r6_check_utc"]!=s["coobserve_r6_check_utc"],"NO_TIMER_REFRESH")
 delta=(iso(later["coobserve_r6_check_utc"])-iso(s["coobserve_r6_check_utc"])).total_seconds()
 need(10<=delta<=35,"WRONG_TIMER_CADENCE")
 need(H(ack)==later["coobserve_r6_ack_sha256"],"ACK_CHANGED_ON_TICK")
 qa.update(state="PASS_SCHEDULED_GUARDIAN_RECOVERED_CRASHED_R7_WITH_SINGLE_OWNER",
  previous_pid=60000, current_pid=59440,
  guardian_task_last_utc=task["task_last"],independent_timer_delta_s=round(delta,2),
  previous_failed_canary_preserved=True,manual_fallback_used_for_success=False,
  current_source_kind="HISTORICAL_R6_ONLY",content_quality="NOT_REASSESSED",
  evidence_sha256={"task_change":H(next(D.glob("task_rebind_r5_*.json"))),
    "recovery_event":H(EVENT),"receiver_ack":H(ack),
    "previous_failed_canary":H(FAIL),"new_wrapper":H(D/"CoGuardianPlusR7_R5.vbs"),
    "helper":H(D/"Invoke-CoBarR7Recovery_R2.ps1")},
  lifecycle_evidence={"unexpected_R7_exit_to_restarted_owner":"PICKED_UP__EXACT_RECEIVER_READPROOF",
   "independent_same_host_check":"PASS","reboot":"NOT_TESTED","off_host":"NOT_TESTED"})
except Exception as ex:
 qa["error"]=type(ex).__name__+":"+str(ex)[:220]
raw=(json.dumps(qa,sort_keys=True,indent=2)+"\n").encode()
path=D/("IndependentGuardianQA_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with path.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":qa["state"],"pid":qa.get("current_pid"),"cadence":qa.get("independent_timer_delta_s"),
 "file":str(path),"sha256":sha256(raw).hexdigest(),"error":qa.get("error")}))
if qa["state"].startswith("HOLD"):sys.exit(2)
