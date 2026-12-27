#!/usr/bin/env python3
"""Separate X2 verification of disposable Guardian Task Scheduler rollback rehearsal.
No OS modifications, no task registration, no native appbar actions.
"""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json,subprocess,os,sys
D=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR9LeaseRollback_20261130_R0")
W=D/"Test-GuardianDisposableRollback_R0.ps1"
P=D/"DISPOSABLE_REHEARSAL_20261130T1649398294684Z.json"
R=D/"DISPOSABLE_REHEARSAL_20261130T1649524934853Z.json"
N=D/"GuardianTaskRestoreUtf8_20261130T164102575206Z.xml"
B=D/"NATIVE_INMEM_XML_QA_R2_20261130T1644226822845Z.json"
S=Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\renderer_status.json")
G=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\guardian_r7_task_status.json")
def H(p):return sha256(p.read_bytes()).hexdigest()
def J(p):return json.loads(p.read_bytes())
def check(x,msg):
    if not x:raise ValueError(msg)
def tstamp(x):return datetime.fromisoformat(x.replace("Z","+00:00"))
out={
"schema":"CoCivium.CoGuardian.R9Rollback.DisposableTaskIndependentReceiver.R0",
"observed_utc":datetime.now(timezone.utc).isoformat(),
"state":"HOLD_INDEPENDENT_REHEARSAL_READBACK",
"receiver_identity":"NEW_X2_PYTHON_PROCESS_NOT_WRITER",
"rollbacks_performed_on_live_Guardian":0,"new_sched_task_persisted":None,
"external_sends":0,"new_native_hosts":0,
"not_equivalent_to_live_cutover":True,
"nonclaims":["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
 "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
 "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
 "SAME_X2_READER_NE_OFFHOST_RECOVERY",
 "DISABLED_SANDBOX_TRIAL_NE_LIVE_GUARDIAN_LEASE",
 "SOURCE_TEST_NE_WINDOWS_COLD_REBOOT"]}
try:
    pre=J(P);r=J(R);b=J(B)
    check(pre["state"]=="PASS_DISPOSABLE_TASK_PREFLIGHT_NO_EFFECT","PREFLIGHT_NOT_PASS")
    check(r["state"]=="PASS_ISOLATED_DISABLED_TASK_UPDATE_ROLLBACK_AND_CLEANUP","TASK_REHEARSAL_NOT_PASS")
    check(r["isolated_task_created"] and r["replacement_from_normalized_XML_accepted"] and
      r["reversed_to_sandbox_baseline"] and r["isolated_task_deleted"],"MISSING_TASK_TRANSACTION_STAGE")
    check(r["incumbent_guardian_unchanged"] and r["incumbent_R7_unchanged"],"WRITER_DID_NOT_PRESERVE_INCUMBENT")
    check(r["pre_task_snapshot_SHA256_UTF8"]==r["post_task_snapshot_SHA256_UTF8"],"TASK_XML_CHANGED")
    check(r["isolated_task_name"].startswith("CoCiviumRollbackSandbox_"),"SANDBOX_NAME_SCOPE")
    check(r["test_action_exec_count"]==0 and r["output_covers_real_R7_restart"] is False,"ACTUATOR_EFFECT_MISCLAIM")
    check(b["passed"]==b["total"]==13,"NATIVE_XML_GATE_NOT_PASS")
    check(H(N)=="06cad508f350eb3fba3659d5faecaaf5d7c4e709ab25c38d5a6a7aed3c0d954b","XML_SOURCE_DRIFT")
    ps="""$s=@(Get-ScheduledTask -ErrorAction Stop|Where-Object{$_.TaskName -like 'CoCiviumRollbackSandbox_*'});$t=Get-ScheduledTask -TaskName 'CoGuardianTrayWatchdogR0' -ErrorAction Stop;$i=Get-ScheduledTaskInfo -TaskName 'CoGuardianTrayWatchdogR0';$p=Get-CimInstance Win32_Process -Filter 'ProcessId=59440';[pscustomobject]@{sandboxes=$s.Count;action=@($t.Actions|ForEach-Object{$_.Execute+' '+$_.Arguments});triggers=@($t.Triggers|ForEach-Object{$_.CimClass.CimClassName});result=$i.LastTaskResult;last_utc=$i.LastRunTime.ToUniversalTime().ToString('o');pid=if($p){$p.ProcessId}else{$null};cmd=if($p){$p.CommandLine}else{''}}|ConvertTo-Json -Compress"""
    run=subprocess.run(["pwsh","-NoLogo","-NoProfile","-NonInteractive","-Command",ps],capture_output=True,text=True,timeout=15)
    check(run.returncode==0,"OS_TASK_READ_FAILED")
    osstate=json.loads(run.stdout)
    check(osstate["sandboxes"]==0,"RESIDUAL_SANDBOX_TASKS")
    check(len(osstate["action"])==1 and osstate["action"][0].startswith("wscript.exe ") and
       "CoGuardianPlusR7_R6.vbs" in osstate["action"][0],"REAL_GUARDIAN_ACTION_CHANGED")
    check(sorted(osstate["triggers"])==sorted(["MSFT_TaskTimeTrigger","MSFT_TaskLogonTrigger"]),"GUARDIAN_TRIGGERS_CHANGED")
    check(osstate["result"]==0,"GUARDIAN_TASK_LAST_RUN_FAILED")
    check(osstate["pid"]==59440 and "Start-CoDesktopR5_R7.ps1" in osstate["cmd"],"R7_PROCESS_NOT_INCUMBENT")
    now=datetime.now(timezone.utc)
    check((now-tstamp(osstate["last_utc"])).total_seconds()<150,"GUARDIAN_SCHEDULER_STALE")
    live=J(S);g=J(G)
    check(live["pid"]==59440 and live["bar_visible"] is True and live["appbar_registered"] is True and
          live["receiver_ack"]=="NOT_ESTABLISHED","R7_LIVE_NOT_QUALIFIED")
    check(g["state"]=="PASS_COMBINED_EXISTING_GUARDIAN_AND_R7","GUARDIAN_ACTION_NOT_CURRENT")
    check((now-tstamp(live["observed_at"])).total_seconds()<100,"R7_STATUS_STALE")
    check((now-tstamp(g["observed_utc"])).total_seconds()<165,"GUARDIAN_STATUS_STALE")
    out.update({
      "state":"PASS_INDEPENDENT_DISPOSABLE_TASK_TRANSACTION_AND_CLEANUP",
      "writer_source_sha256":H(W),
      "writer_receipt_sha256":H(R),
      "preflight_sha256":H(P),
      "normalized_xml_sha256":H(N),
      "native_inmemory_qa_sha256":H(B),
      "test_task_name":r["isolated_task_name"],
      "transitions":["CREATED_DISABLED_NO_TRIGGERS",
                     "UPDATED_FROM_XML_DISABLED_WITH_NOOP_ACTION",
                     "ROLLED_BACK_TO_INITIAL_DISABLED_NOOP_DEFINITION",
                     "TASK_DELETED_AND_INDEPENDENTLY_UNOBSERVED"],
      "new_sched_task_persisted":False,
      "incumbent_guardian_xml_sha256_before_after":r["pre_task_snapshot_SHA256_UTF8"],
      "live_Guardian_Action":"R7_PINNED_WRAPPER",
      "live_Guardian_last_result":osstate["result"],
      "live_native_R7_pid":live["pid"],
      "live_R7_ack":"NOT_ESTABLISHED",
      "qualified_scope":"SAME_HOST_SCHEDULER_SANDBOX_NOT_LIVE_R9_REPLACEMENT",
      "CoEx":"NOT_PROVEN"
    })
except Exception as e:
    out["error"]=type(e).__name__+":"+str(e)[:220]
raw=(json.dumps(out,sort_keys=True,indent=2)+"\n").encode()
p=D/("DISPOSABLE_INDEPENDENT_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with p.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":out["state"],"sha256":H(p),"file":str(p),"error":out.get("error"),
"sandbox_remaining":out.get("new_sched_task_persisted")}))
if out["state"].startswith("HOLD"):sys.exit(2)
