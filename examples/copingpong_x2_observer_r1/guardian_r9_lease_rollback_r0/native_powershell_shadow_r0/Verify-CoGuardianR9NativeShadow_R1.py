#!/usr/bin/env python3
"""Independent exact local readproof, native R9 shadow source; no actuating calls."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json,subprocess,os,sys
D=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR9NativeShadow_20261130_R0")
S=D/"Invoke-CoGuardianR9NativeShadow_R1.ps1"
Q=D/"GUARDIAN_NATIVE_R9_QA_20261130T1719519125277Z.json"
R=D/"GUARDIAN_NATIVE_R9_SHADOW_20261130T1719568042252Z.json"
GUARD=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\guardian_r7_task_status.json")
LIVE=Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\renderer_status.json")
R9=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoBarR9_R8_CoTray_20261130_R0\Start-CoDesktopR5_R9_R8_CoTray_R0.ps1")
def H(p):return sha256(p.read_bytes()).hexdigest()
def J(p):return json.loads(p.read_bytes())
def utc(s):return datetime.fromisoformat(s.replace("Z","+00:00"))
def check(v,label):
 if not v:raise ValueError(label)
res={"schema":"CoCivium.CoGuardian.R9NativeShadow.IndependentReadproof.R1",
"observed_utc":datetime.now(timezone.utc).isoformat(),
"state":"HOLD_INDEPENDENT_NATIVE_R9_SHADOW",
"receiver_identity":"SEPARATE_X2_PYTHON_PROCESS",
"effect":"READ_ONLY_EXACT_SHA_AND_OS_CENSUS",
"new_native_hosts":0,"scheduled_task_mutations":0,"new_scheduler":0,"external_sends":0,
"R9_lease_issued":False,"actual_R9_takeover":False,
"nonclaims":["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
 "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
 "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
 "SAME_HOST_RECEIVER_NE_OFFHOST_OR_HOSTED_SESSION",
 "NATIVE_POWERSHELL_INSPECT_NE_ELECTED_GUARDIAN_ACTION"]}
try:
 q=J(Q);r=J(R)
 check(q["state"]=="PASS_NATIVE_R9_SHADOW_NEGATIVES" and q["passed"]==q["total"]==25,"QA_HOLD")
 check(r["state"]=="PASS_R7_NATIVE_OWNER_R9_LEASE_HELD" and r["verdict"]=="HEALTHY_R7_NOOP_R9_RELEASE_HELD","LIVE_NATIVE_SHADOW_HOLD")
 check(r["process_count"]==1 and r["owner_versions"]==["R7"] and r["elected_R7_pid"]==59440,"OWNER_HOLD")
 check(r["R9_lease_issued"] is False and r["task_changed"] is False and r["native_host_started"] is False,"ACTUATION_BOUNDARY")
 check(all(r["source_pins"].values()) and all(r["evidence"].values()),"SOURCE_OR_EVIDENCE_NOT_ALL_PASS")
 check(H(R9)=="114104fadbc473ba83e6ff0063319a282e0080b66d071bc0b5eb4ee886ee932f","R9_HASH_CHANGED") # pin checked below
 ps=r"""$t=Get-ScheduledTask -TaskName 'CoGuardianTrayWatchdogR0' -ErrorAction Stop;$i=Get-ScheduledTaskInfo -TaskName 'CoGuardianTrayWatchdogR0';$p=Get-CimInstance Win32_Process -Filter 'ProcessId=59440';$x=@(Get-ScheduledTask | Where-Object {$_.TaskName -like 'CoCiviumRollbackSandbox_*'});[pscustomobject]@{taskAction=@($t.Actions | ForEach-Object{$_.Execute+' '+$_.Arguments});triggers=@($t.Triggers|ForEach-Object{$_.CimClass.CimClassName});lastResult=$i.LastTaskResult;taskUtc=$i.LastRunTime.ToUniversalTime().ToString('o');pid=if($p){$p.ProcessId}else{$null};cmd=if($p){$p.CommandLine}else{$null};sandboxTasks=$x.Count}|ConvertTo-Json -Compress"""
 cp=subprocess.run(["pwsh","-NoProfile","-NonInteractive","-Command",ps],capture_output=True,text=True,timeout=20)
 check(cp.returncode==0,"OS_PROBE_FAILED:"+cp.stderr[:120])
 now=datetime.now(timezone.utc)
 osobj=json.loads(cp.stdout)
 check(osobj["pid"]==59440 and "Start-CoDesktopR5_R7.ps1" in osobj["cmd"],"R7_PROCESS_CHANGED")
 check(osobj["taskAction"]==['wscript.exe "D:\\CoCivium\\CoFarm\\CoDesktop\\CoGuardianR7Recovery_20261130_R0\\CoGuardianPlusR7_R6.vbs"'],"GUARDIAN_TASK_ACTION_DRIFT")
 check(sorted(osobj["triggers"])==sorted(["MSFT_TaskTimeTrigger","MSFT_TaskLogonTrigger"]),"TRIGGER_DRIFT")
 check(osobj["sandboxTasks"]==0 and osobj["lastResult"]==0,"TASK_SANDBOX_OR_RUN_DRIFT")
 check(0<=(now-utc(osobj["taskUtc"])).total_seconds()<180,"TASK_STALE")
 live=J(LIVE);guardian=J(GUARD)
 check(live["pid"]==59440 and live["bar_visible"] is True and live["receiver_ack"]=="NOT_ESTABLISHED","R7_RECEIVER_STATE_DRIFT")
 check(0<=(now-utc(live["observed_at"])).total_seconds()<95,"R7_NATIVE_HEARTBEAT_STALE")
 check(guardian["state"]=="PASS_COMBINED_EXISTING_GUARDIAN_AND_R7" and
     0<=(now-utc(guardian["observed_utc"])).total_seconds()<160,"GUARDIAN_STALE")
 res.update({
  "state":"PASS_SAME_X2_NATIVE_R9_SHADOW_EXACT_READPROOF",
  "source_sha256":H(S),"native_QA_sha256":H(Q),"native_observation_sha256":H(R),
  "native_QA_test_count":q["passed"],"R9_composed_sha256":H(R9),
  "elected_R7_pid":59440,"task_action":"R7_ONLY",
  "task_last_run_utc":osobj["taskUtc"],
  "observed_R7_source_age_s":round((now-utc(live["source_observed_at"])).total_seconds(),1),
  "CoTime_ack":"NOT_ESTABLISHED",
  "live_R9_guardian_lease":"NOT_ISSUED",
  "rollback":"DISPOSABLE_TEST_ONLY_NOT_LIVE",
  "CoEx":"NOT_PROVEN"})
except Exception as e:res["error"]=type(e).__name__+":"+str(e)[:260]
raw=(json.dumps(res,sort_keys=True,indent=2)+"\n").encode()
p=D/("NATIVE_R9_READPROOF_R1_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with p.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":res["state"],"file":str(p),"sha256":H(p),"error":res.get("error")}))
if res["state"].startswith("HOLD"):sys.exit(2)
