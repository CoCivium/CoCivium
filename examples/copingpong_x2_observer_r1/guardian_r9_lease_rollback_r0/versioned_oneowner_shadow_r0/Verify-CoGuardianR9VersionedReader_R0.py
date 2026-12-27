#!/usr/bin/env python3
"""Separate X2 exact-source reader for Guardian R9 versioned shadow successor.
Only reads current Task Scheduler/Win32 process status and byte-pinned files.
"""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json,sys,subprocess,re,os
ROOT=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR9LeaseRollback_20261130_R0")
S=ROOT/"R9_VERSIONED_SHADOW_20261130T165633293045Z.json"
PQ=ROOT/"R9_OWNER_SHADOW_QA_20261130T165554506323Z.json"
CQ=ROOT/"R9_PROCESS_CENSUS_QA_R1_20261130T165714230595Z.json"
P=ROOT/"CoGuardianR9OneOwnerShadowPolicy_R0.py"
O=ROOT/"Observe-CoGuardianR9VersionedShadow_R0.py"
G=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\guardian_r7_task_status.json")
R7=Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\renderer_status.json")
C=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoBarR9_R8_CoTray_20261130_R0\Start-CoDesktopR5_R9_R8_CoTray_R0.ps1")
def H(p):return sha256(p.read_bytes()).hexdigest()
def J(p):return json.loads(p.read_bytes())
def dt(s):return datetime.fromisoformat(s.replace("Z","+00:00"))
r={"schema":"CoCivium.CoGuardian.R9VersionedShadow.IndependentReaderR0",
"observed_utc":datetime.now(timezone.utc).isoformat(),
"state":"HOLD_READER_NOT_QUALIFIED",
"receiver":"SEPARATE_LOCAL_X2_PYTHON_PROCESS",
"new_task":0,"new_scheduler":0,"new_native_host":0,
"task_mutation":False,"external_sends":0,
"live_R9_lease":False,"hosted_provider_ack":False,
"nonclaims":["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
"NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
"NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
"HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
"SAME_MACHINE_READER_NE_OFFHOST_FAILOVER",
"SHADOW_PROCESS_CENSUS_NE_ELECTED_GUARDIAN_R9_WATCHDOG"]}
try:
 s=J(S);qa=J(PQ);c=J(CQ)
 assert H(S)=="6294bab7cd1a24f834b870b541cd279d7140b1c03de90ca141e87ff4c3af0f74","SHADOW_RECEIPT_SHA"
 assert H(PQ)=="45ccb4987f9119b1d69b14521220b3df744fbf355266a3f38437ebf0a0415660","QA_RECEIPT_SHA"
 assert H(CQ)=="058aef13a1ffca7aabae9526eba4456caa62fbfc6e14272d75a364120b9be72b","CENSUS_RECEIPT_SHA"
 assert s["state"]=="PASS_OBSERVED_R7_SINGLE_OWNER_AND_R9_HOLD" and s["verdict"]=="HEALTHY_R7_NOOP_R9_RELEASE_HELD","SHADOW_NOT_PASS"
 assert s["source_hashes"]["policy"]==H(P) and s["source_hashes"]["R9_composed_launcher"]==H(C),"SOURCE_PIN_DRIFT"
 assert s["source_pin_checks"] and all(s["source_pin_checks"].values()),"SOURCE_CHECKS_MISSING"
 assert s["live_native_process_types"]==["R7"] and s["elected_R7_pid"]==59440,"SHADOW_OWNER_NOT_R7"
 assert qa["passed"]==qa["total"]==54 and c["passed"]==c["total"]==8,"NEGATIVE_CONTROL_REGRESSION"
 assert c["legacy_misses_composed_R9"] and c["legacy_can_count_observer_source_mentions"],"LEGACY_CENSUS_DEFECT_NOT_VERIFIED"
 assert s["task_action_R7_pinned"] and s["task_trigger_pair_exact"] and s["task_settings_exact"],"LIVE_TASK_IDENTITY_NOT_QUALIFIED"
 assert s["guardian_versioned_lease_issued"] is False and s["native_processes_started"]==0 and s["tasks_mutated"]==0,"FALSE_EFFECT_CLAIM"
 ps=r"""$t=Get-ScheduledTask -TaskName 'CoGuardianTrayWatchdogR0' -ErrorAction Stop;$i=Get-ScheduledTaskInfo -TaskName 'CoGuardianTrayWatchdogR0';$p=Get-CimInstance Win32_Process -Filter 'ProcessId=59440';$extra=@(Get-CimInstance Win32_Process -Filter "Name='pwsh.exe'" | Where-Object{($_.CommandLine -notmatch '\s-Command\s') -and ($_.CommandLine -match '\s-File\s') -and ($_.CommandLine -match 'Start-CoDesktopR5_R\d.*\.ps1')});[pscustomobject]@{task_action=@($t.Actions|ForEach-Object{$_.Execute+' '+$_.Arguments});task_triggers=@($t.Triggers|ForEach-Object{$_.CimClass.CimClassName});lastResult=$i.LastTaskResult;lastUtc=$i.LastRunTime.ToUniversalTime().ToString('o');pid=if($p){$p.ProcessId}else{$null};command=if($p){$p.CommandLine}else{$null};other_runnable_native_count=$extra.Count;native_pids=@($extra|ForEach-Object{$_.ProcessId})}|ConvertTo-Json -Depth 4 -Compress"""
 x=subprocess.run(["pwsh","-NoLogo","-NoProfile","-NonInteractive","-Command",ps],capture_output=True,text=True,timeout=18)
 assert x.returncode==0,("OS_READER_FAILED",x.stderr[:160])
 osread=json.loads(x.stdout)
 assert osread["pid"]==59440 and "Start-CoDesktopR5_R7.ps1" in osread["command"],"R7_PROCESS_CHANGED"
 assert osread["other_runnable_native_count"]==1 and osread["native_pids"]==[59440],"MULTIPLE_NATIVE_HOSTS"
 assert osread["task_action"]==['wscript.exe "D:\\CoCivium\\CoFarm\\CoDesktop\\CoGuardianR7Recovery_20261130_R0\\CoGuardianPlusR7_R6.vbs"'],"GUARDIAN_ACTION_CHANGED"
 assert sorted(osread["task_triggers"])==sorted(["MSFT_TaskTimeTrigger","MSFT_TaskLogonTrigger"]),"TASK_TRIGGERS_CHANGED"
 assert osread["lastResult"]==0,"TASK_LAST_RUN_FAILED"
 now=datetime.now(timezone.utc)
 assert 0<=(now-dt(osread["lastUtc"])).total_seconds()<185,"TASK_LAST_RUN_STALE"
 live=J(R7);guardian=J(G)
 assert live["pid"]==59440 and live["bar_visible"] is True and live["receiver_ack"]=="NOT_ESTABLISHED","R7_RECEIPT_CHANGED"
 assert (now-dt(live["observed_at"])).total_seconds()<100,"R7_RECEIPT_STALE"
 assert guardian["state"]=="PASS_COMBINED_EXISTING_GUARDIAN_AND_R7" and (now-dt(guardian["observed_utc"])).total_seconds()<165,"GUARDIAN_RECEIPT_STALE"
 r.update({"state":"PASS_SAME_X2_EXACT_VERSIONED_SHADOW_READPROOF",
     "shadow_receipt_sha256":H(S),"negative_controls_QA_sha256":H(PQ),
     "census_regression_QA_sha256":H(CQ),
     "source_hashes":{"policy":H(P),"observer":H(O),"R9_composed":H(C)},
     "policy_cases":54,"census_cases":8,
     "live_single_owner_pid":live["pid"],
     "R7_Guardian_last_run_utc":osread["lastUtc"],
     "R7_Guardian_last_result":osread["lastResult"],
     "lease_verdict":"HEALTHY_R7_NOOP_R9_RELEASE_HELD",
     "source_CoTime_age_seconds":round((now-dt(live["source_observed_at"])).total_seconds()),
     "R9_release":"HOLD_UNELECTED_NO_RECEIVER",
     "CoEx":"NOT_PROVEN"})
except Exception as ex:
 r["error"]=type(ex).__name__+":"+str(ex)[:235]
raw=(json.dumps(r,sort_keys=True,indent=2)+"\n").encode()
p=ROOT/("R9_VERSIONED_READPROOF_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with p.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":r["state"],"sha256":H(p),"file":str(p),
"error":r.get("error"),"policy_cases":r.get("policy_cases"),"census_cases":r.get("census_cases")}))
if r["state"].startswith("HOLD"):sys.exit(2)
