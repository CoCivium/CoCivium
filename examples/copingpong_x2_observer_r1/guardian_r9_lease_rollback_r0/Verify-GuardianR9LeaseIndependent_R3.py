#!/usr/bin/env python3
"""Independent same-X2 Guardian R9 lease source and task readback. No modifications."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json,subprocess,sys,os,re,xml.etree.ElementTree as ET
ROOT=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR9LeaseRollback_20261130_R0")
P=ROOT/"GUARDIAN_R9_PREFLIGHT_20261130T1639168301074Z.json"
QA=ROOT/"LEASE_ROLLBACK_POLICY_QA_20261130T164003934006Z.json"
R7=Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\renderer_status.json")
GUARD=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\guardian_r7_task_status.json")
COMPOSED=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoBarR9_R8_CoTray_20261130_R0\Start-CoDesktopR5_R9_R8_CoTray_R0.ps1")
POLICY=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoBarR9_R8_CoTray_20261130_R0\Resolve-CoR9ComposedPostBootDecision_R0.ps1")
WRAPPER=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\CoGuardianPlusR7_R6.vbs")
KNOWN={
 "preflight_source":(ROOT/"Invoke-GuardianR9LeasePreflight_R0.ps1",None),
 "pure_policy":(ROOT/"CoGuardianR9LeasePolicy_R0.py",None),
 "pure_tests":(ROOT/"Test-CoGuardianR9LeasePolicy_R0.py",None),
 "preflight_receipt":(P,None),
 "policy_qa":(QA,None),
 "composed_host":(COMPOSED,"114104fadbc473ba83e6ff0063319a282e0080b66d071bc0b5eb4ee886ee932f"),
 "composed_policy":(POLICY,"7fdd11ef4babc56bf12e2f4f510e0323457257759e829fd554bc9d2298e03cc3"),
 "incumbent_r7_wrapper":(WRAPPER,"dfd12854fb8001f5250892336bde622e516698a7aea04f138a3595bb2efdcaa3")
}
def H(p):return sha256(p.read_bytes()).hexdigest()
def J(p):return json.loads(p.read_bytes())
def need(v,msg):
 if not v:raise ValueError(msg)
def utc_dt(v):return datetime.fromisoformat(v.replace("Z","+00:00"))
r={"schema":"CoCivium.CoGuardian.R9LeaseRollback.LocalIndependentReader.R3",
 "observed_utc":datetime.now(timezone.utc).isoformat(),"state":"HOLD_LEASE_RECEIVER_RECHECK",
 "receiver_identity":"SECOND_SEPARATE_X2_PYTHON_PROCESS",
 "task_mutations":0,"new_schedulers":0,"new_tasks":0,"external_sends":0,
 "lease_issued":False,"rollback_executed":False,"native_R9_started":False,
 "CoTime_receiver_ack":"NOT_ESTABLISHED",
 "nonclaims":["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
 "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
 "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
 "SAME_HOST_READER_NE_INDEPENDENT_HOST_OR_HOSTED_VENDOR",
 "EXACT_XML_SNAPSHOT_NE_PROVEN_ROLLBACK_TRANSACTION",
 "ELIGIBILITY_DECISION_NE_USER_APPROVAL"]}
try:
 pre=J(P);qa=J(QA)
 need(pre["state"]=="PASS_SOURCE_PREFLIGHT_WITH_RELEASE_HOLD" and pre["source_checks_passed"]==pre["source_checks_total"]==23,"PREFLIGHT_NOT_23_PASS")
 need(qa["passed"]==qa["total"]==38 and qa["state"]=="PASS_PURE_LEASE_ROLLBACK_NEGATIVE_CONTROLS","NEGATIVE_CONTROLS_NOT_38")
 need(pre["may_reconfigure_task"] is False and pre["may_stop_R7"] is False and pre["may_start_R9"] is False,"WRONG_EFFECT_BOUNDARY")
 need(len(pre["release_holds"])==5,"LIVE_EFFECT_HOLDS_CHANGED")
 snap=Path(pre["private_snapshot_path"])
 need(snap.parent==ROOT and snap.name.startswith("GuardianTaskSnapshot_") and snap.suffix==".xml","PRIVATE_XML_PATH_SCOPE")
 need(H(snap)==pre["private_snapshot_sha256"],"FROZEN_XML_HASH")
 # First strict parser failure was accurate: XML declared UTF-16 but bytes were UTF-8.
 norm_receipt=J(ROOT/"NORMALIZED_XML_RECEIPT_20261130T164102575206Z.json")
 norm=Path(norm_receipt["normalized_file"])
 need(norm.parent==ROOT,"NORMALIZED_RESTORE_PATH_SCOPE")
 need(H(norm)==norm_receipt["normalized_sha256"],"NORMALIZED_XML_SHA")
 original_text=snap.read_bytes().decode("utf-8-sig")
 declaration_end=original_text.find("?>")
 need(0<declaration_end<200 and "<?xml" in original_text[:declaration_end],"ORIGINAL_XML_DECLARATION_MISSING")
 declaration=original_text[:declaration_end+2]
 need("utf-16" in declaration.lower(),"XML_SOURCE_ENCODING_NOT_AS_EXPECTED")
 corrected=re.sub("utf-16","utf-8",declaration,count=1,flags=re.I)
 need(corrected!=declaration,"XML_DECLARATION_REPLACEMENT_FAILED")
 need((corrected+original_text[len(declaration):]).encode("utf-8")==norm.read_bytes(),"XML_BODY_CHANGED")
 ET.fromstring(norm.read_bytes())
 need(norm_receipt["restore_execution"]=="NOT_EXECUTED","FALSE_ROLLBACK_CLAIM")
 pins={}
 for key,(p,want) in KNOWN.items():
  got=H(p);pins[key]={"sha256":got,"path":str(p)}
  if want:need(got==want,"SOURCE_DRIFT_"+key)
 # Re-read exact task action/triggers, no mutation. Do not inspect private accounts.
 ps=r"""$t=Get-ScheduledTask -TaskName 'CoGuardianTrayWatchdogR0' -ErrorAction Stop;$i=Get-ScheduledTaskInfo -TaskName 'CoGuardianTrayWatchdogR0';$p=Get-CimInstance Win32_Process -Filter 'ProcessId=59440';[pscustomobject]@{state=[string]$t.State;actions=@($t.Actions|ForEach-Object{$_.Execute+' '+$_.Arguments});triggers=@($t.Triggers|ForEach-Object{$_.CimClass.CimClassName});principal=$t.Principal.UserId;multiple=[string]$t.Settings.MultipleInstances;lastResult=$i.LastTaskResult;lastRunUtc=$i.LastRunTime.ToUniversalTime().ToString('o');ownerProcess=if($p){$p.ProcessId}else{$null};ownerCmd=if($p){$p.CommandLine}else{''}}|ConvertTo-Json -Depth 5 -Compress"""
 cp=subprocess.run(["pwsh","-NoProfile","-NonInteractive","-Command",ps],capture_output=True,text=True,timeout=15)
 need(cp.returncode==0,"LIVE_TASK_READ_FAILED_"+cp.stderr[:100])
 task=json.loads(cp.stdout)
 need(task["lastResult"]==0 and task["principal"]=="Owner" and task["multiple"]=="IgnoreNew","LIVE_TASK_TASK_OR_PRINCIPAL_DRIFT")
 need(len(task["actions"])==1 and task["actions"][0].lower().startswith("wscript.exe ") and
      "CoGuardianPlusR7_R6.vbs" in task["actions"][0],"LIVE_TASK_NOT_R7")
 need(sorted(task["triggers"])==sorted(["MSFT_TaskTimeTrigger","MSFT_TaskLogonTrigger"]),"TRIGGER_DRIFT")
 need(task["ownerProcess"]==59440 and "Start-CoDesktopR5_R7.ps1" in task["ownerCmd"],"R7_OWNER_NOT_SAME")
 now=datetime.now(timezone.utc)
 need((now-utc_dt(task["lastRunUtc"])).total_seconds()<180,"TASK_READBACK_STALE")
 live=J(R7);g=J(GUARD)
 need(live["pid"]==59440 and live["bar_visible"] is True and live["receiver_ack"]=="NOT_ESTABLISHED","R7_STATUS_SCOPE")
 need(g["state"]=="PASS_COMBINED_EXISTING_GUARDIAN_AND_R7","GUARDIAN_RECOVERY_NOT_PASS")
 need((now-utc_dt(live["observed_at"])).total_seconds()<100 and
      (now-utc_dt(g["observed_utc"])).total_seconds()<170,"LIVE_STATUS_STALE")
 r.update({"state":"PASS_INDEPENDENT_GUARDIAN_R9_PREFLIGHT_WITH_CUTOVER_HELD",
    "preflight_receipt_sha256":H(P),"negative_control_sha256":H(QA),
    "frozen_private_task_sha256":H(snap),"normalized_restore_candidate_sha256":H(norm),"selected_immutable_sources":pins,
    "source_checks_passed":23,"policy_negative_controls_passed":38,
    "current_task_action":"PINNED_R7_WSCRIPT_WRAPPER","actual_task_result":task["lastResult"],
    "last_task_run_utc":task["lastRunUtc"],"native_live_R7_pid":live["pid"],
    "live_lease_receipt":"NOT_ISSUED",
    "live_rollback":"NOT_EXECUTED",
    "release_holds":pre["release_holds"],"receiver_effect":"SAME_X2_EXACT_OBJECT_READPROOF_ONLY"})
except Exception as exc:r["error"]=type(exc).__name__+":"+str(exc)[:230]
raw=(json.dumps(r,indent=2,sort_keys=True)+"\n").encode()
p=ROOT/("GUARDIAN_R9_INDEPENDENT_R3_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with p.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":r["state"],"file":str(p),"sha256":H(p),"error":r.get("error"),
 "source_checks":r.get("source_checks_passed"),"negative_controls":r.get("policy_negative_controls_passed")}))
if r["state"].startswith("HOLD"):sys.exit(2)
