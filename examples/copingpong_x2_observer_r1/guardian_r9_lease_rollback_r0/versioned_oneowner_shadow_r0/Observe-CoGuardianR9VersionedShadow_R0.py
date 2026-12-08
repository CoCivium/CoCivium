#!/usr/bin/env python3
"""One-shot native X2 R7/R9 Guardian shadow successor.

EFFECTS: reads selected local evidence and Win32_Process/Task Scheduler, creates
one immutable private JSON receipt. NEVER starts/stops anything or registers tasks.
"""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json,sys,subprocess,re,importlib.util,os
ROOT=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR9LeaseRollback_20261130_R0")
R7_START=Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\Start-CoDesktopR5_R7.ps1")
R7_STATUS=R7_START.parent/"renderer_status.json"
R7_EXIT=R7_START.parent/"last_exit.json"
G_ROOT=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0")
GUARD_STATUS=G_ROOT/"guardian_r7_task_status.json"
GUARD_WRAPPER=G_ROOT/"CoGuardianPlusR7_R6.vbs"
R9_SRC=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoBarR9_R8_CoTray_20261130_R0\Start-CoDesktopR5_R9_R8_CoTray_R0.ps1")
ROLLBACK=ROOT/"DISPOSABLE_INDEPENDENT_20261130T165043738744Z.json"
QA=ROOT/"R9_OWNER_SHADOW_QA_20261130T165554506323Z.json"
FENCE=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoBarR9_OneOwnerHostCandidate_20261130_R0\R2_FinalCommitFence_20261130\RELEASE_FENCE_R2.json")
MOD=ROOT/"CoGuardianR9OneOwnerShadowPolicy_R0.py"
PIN={
"r7":"f0a36b87eb129dca05790412b1272399d4c16cad5a0a796844f4d9c78be99e23",
"wrapper":"dfd12854fb8001f5250892336bde622e516698a7aea04f138a3595bb2efdcaa3",
"r9":"114104fadbc473ba83e6ff0063319a282e0080b66d071bc0b5eb4ee886ee932f",
"reader":"d3b2db9ccd56feef72eac57796283ee39632acfaf45d57b3489fcc6eb209f737",
"qa":"45ccb4987f9119b1d69b14521220b3df744fbf355266a3f38437ebf0a0415660"
}
def h(p):return sha256(p.read_bytes()).hexdigest()
def j(p):return json.loads(p.read_bytes())
def age(s,now):
 try:return (now-datetime.fromisoformat(s.replace("Z","+00:00"))).total_seconds()
 except (TypeError,ValueError,AttributeError):return None
def probe():
    ps=r"""$task=Get-ScheduledTask -TaskName 'CoGuardianTrayWatchdogR0' -ErrorAction Stop;$inf=Get-ScheduledTaskInfo -TaskName 'CoGuardianTrayWatchdogR0' -ErrorAction Stop;$proc=@(Get-CimInstance Win32_Process -Filter "Name='pwsh.exe' OR Name='powershell.exe'" -ErrorAction Stop|Select-Object ProcessId,Name,CommandLine,SessionId);[pscustomobject]@{task=@{name=$task.TaskName;actions=@($task.Actions|ForEach-Object{$_.Execute+' '+$_.Arguments});triggers=@($task.Triggers|ForEach-Object{$_.CimClass.CimClassName});principal=$task.Principal.UserId;logon=[string]$task.Principal.LogonType;runLevel=[string]$task.Principal.RunLevel;multiple=[string]$task.Settings.MultipleInstances;state=[string]$task.State;lastResult=$inf.LastTaskResult;lastRunUtc=$inf.LastRunTime.ToUniversalTime().ToString('o')};processes=@($proc|ForEach-Object{[pscustomobject]@{pid=$_.ProcessId;name=$_.Name;cmd=$_.CommandLine;session=$_.SessionId}})}|ConvertTo-Json -Depth 7 -Compress"""
    q=subprocess.run(["pwsh","-NoLogo","-NoProfile","-NonInteractive","-Command",ps],capture_output=True,text=True,timeout=20)
    if q.returncode!=0:raise ValueError("PROBE_FAILED_"+q.stderr[:150])
    return json.loads(q.stdout)
# The entire parsed commandline must describe a native -File entrypoint. Reject
# the observer's -Command own source, even if it mentions '-File' text.
FILE_RE=re.compile(r'(?i)(?:^|\s)-file\s+(?:"([^"]+)"|([^\s]+))')
NATIVE_RE=re.compile(r'(?i)^Start-CoDesktopR5_R[0-9][^\\\/]*\.ps1$')
def classify_proc(p):
    cmd=p.get("cmd") or ""
    if re.search(r"(?i)\s-command\s",cmd):return None
    match=FILE_RE.search(cmd)
    if not match:return None
    path=(match.group(1) or match.group(2)).strip().rstrip('"')
    base=Path(path).name
    # Windows Path basename is not portable, so also split native backslashes.
    base=re.split(r"[/\\]",path)[-1]
    if not NATIVE_RE.fullmatch(base):return None
    if p.get("name","").lower() not in ("pwsh.exe","powershell.exe"):
        return "UNKNOWN"
    normal=path.replace("/","\\").lower()
    if normal==str(R7_START).lower():return "R7"
    if normal==str(R9_SRC).lower():return "R9"
    return "OTHER"
def main():
 now=datetime.now(timezone.utc)
 schema="CoCivium.CoGuardian.R9VersionedSuccessorShadow.R0"
 output={"schema":schema,"observed_utc":now.isoformat(),"state":"HOLD_UNVERIFIED_SHADOW_SUCCESSOR",
 "effect":"ONE_IMMUTABLE_LOCAL_RECEIPT_ONLY","tasks_mutated":0,"new_tasks":0,
 "native_processes_started":0,"native_processes_stopped":0,"scheduler_created":0,"external_sends":0,
 "guardian_versioned_lease_issued":False,"guardian_live_action_modified":False,
 "CoTime_receiver_ack":"NOT_ESTABLISHED",
 "nonclaims":["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
 "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
 "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
 "POLICY_SHADOW_NOT_A_LIVE_GUARDIAN_SERVICE",
 "HISTORICAL_R6_PICKUP_NE_CURRENT_COTIME_ACK",
 "ABSENCE_OF_COBAR_NE_PERMISSION_TO_RESTART",
 "SANDBOX_ROLLBACK_NE_LIVE_R7_R9_CUTOVER"]}
 try:
    spec=importlib.util.spec_from_file_location("co_guardian_r9_decider",MOD)
    mod=importlib.util.module_from_spec(spec);sys.modules[spec.name]=mod;spec.loader.exec_module(mod)
    a=j(R7_STATUS);g=j(GUARD_STATUS);f=j(FENCE);roll=j(ROLLBACK);qa=j(QA)
    native=probe()
    task=native["task"]
    cand=[]
    for p in native["processes"]:
       v=classify_proc(p)
       if v:cand.append((p["pid"],v))
    owners=tuple(x[1] for x in cand)
    pinchecks={
     "r7":h(R7_START)==PIN["r7"],"r9":h(R9_SRC)==PIN["r9"],
     "guardian_R7_wrapper":h(GUARD_WRAPPER)==PIN["wrapper"],
     "rollback_exact_reader":h(ROLLBACK)==PIN["reader"] and roll["state"]=="PASS_INDEPENDENT_DISPOSABLE_TASK_TRANSACTION_AND_CLEANUP" and roll["new_sched_task_persisted"] is False,
     "pure_policy_QA":h(QA)==PIN["qa"] and qa["passed"]==qa["total"]==54 and qa["state"]=="PASS_PURE_ONE_OWNER_POLICY_NEGATIVE_CONTROLS"
    }
    actualpid=cand[0][0] if len(cand)==1 and owners==("R7",) else None
    task_action=(task["actions"]==['wscript.exe "'+str(GUARD_WRAPPER)+'"'])
    settings=task["principal"]=="Owner" and task["logon"]=="Interactive" and task["runLevel"]=="Limited" and task["multiple"]=="IgnoreNew"
    task_triggers=sorted(task["triggers"])==sorted(["MSFT_TaskTimeTrigger","MSFT_TaskLogonTrigger"])
    exit_state=j(R7_EXIT) if R7_EXIT.is_file() else {}
    e=mod.Inputs(
      source_pins_exact=all(pinchecks.values()),
      task_action_incumbent=task_action,
      task_triggers_exact=task_triggers,
      task_settings_exact=settings,
      task_last_result_zero=(task["lastResult"]==0),
      task_last_age_s=age(task["lastRunUtc"],now),
      native_paths=owners,
      unknown_native_paths_present=any(v=="OTHER" for _,v in cand),
      r7_pid_actual=actualpid,
      r7_pid_status=a.get("pid"),
      r7_status_age_s=age(a.get("observed_at"),now),
      r7_visible=a.get("bar_visible") is True,
      r7_appbar_registered=a.get("appbar_registered") is True,
      r7_orb_visible=a.get("orb_visible") is True,
      guardian_age_s=age(g.get("observed_utc"),now),
      guardian_receipt_pass=g.get("state")=="PASS_COMBINED_EXISTING_GUARDIAN_AND_R7",
      cotime_receiver_ack=a.get("receiver_ack","UNKNOWN"),
      last_exit_reason=exit_state.get("exit_reason"),
      last_exit_source=exit_state.get("reason_source"),
      last_exit_matches_pid=(exit_state.get("pid")==a.get("pid") and exit_state.get("schema")=="CoCivium.CoDesktop.RendererExit.v1"),
      prior_boot_verified=False,
      r9_fence_hold_exact=f.get("state")=="HOLD_NO_LIVE_CUTOVER",
      authorized_current_R9_lease=False
    )
    verdict=mod.decide(e)
    output.update({
      "state":"PASS_OBSERVED_R7_SINGLE_OWNER_AND_R9_HOLD" if verdict==mod.Verdict.HEALTHY_R7_NOOP_R9_RELEASE_HELD else "HOLD_R9_VERSIONED_SHADOW_PRECHECK",
      "verdict":verdict.value,
      "live_native_process_count":len(cand),
      "live_native_process_types":list(owners),
      "elected_R7_pid":actualpid,
      "R7_status_pid":a.get("pid"),
      "task_action_R7_pinned":task_action,
      "task_trigger_pair_exact":task_triggers,
      "task_settings_exact":settings,
      "source_pin_checks":pinchecks,
      "TaskScheduler_last_result":task["lastResult"],
      "TaskScheduler_last_run_utc":task["lastRunUtc"],
      "Guardian_observed_utc":g.get("observed_utc"),
      "R7_heartbeat_utc":a.get("observed_at"),
      "R7_source_sample_utc":a.get("source_observed_at"),
      "R7_sample_age_seconds":age(a.get("source_observed_at"),now),
      "R7_brief_visible":a.get("brief_visible"),
      "Guardian_R9_receiver_ack":"NOT_ESTABLISHED",
      "rollback_qualified":"DISABLED_NOOP_SANDBOX_TRANSACTION_ONLY",
      "R9_current_release_fence":"HOLD_NO_LIVE_CUTOVER" if e.r9_fence_hold_exact else "NOT_VERIFIED",
      "last_exit_reason_source":"UNVERIFIED_FOR_ACTUATION",
      "source_hashes":{"policy":h(MOD),"R7_launcher":h(R7_START),"R9_composed_launcher":h(R9_SRC),
                       "Guardian_current_wrapper":h(GUARD_WRAPPER),"rollback_reader":h(ROLLBACK),"synthetic_QA":h(QA)},
      "ux_summary":{"CoHereNow":"R7 native bar elected; Guardian recovers R7",
        "Meaning":"R9 versioned successor has no lease; no hosted session recovery inferred",
        "NextSafeAction":"Reconcile R9 lease target to a single authorized task and native owner, with stop/rollback proof",
        "Evidence":"Local exact source pins and Task Scheduler readback",
        "state":"UX_ACCEPTANCE_UNPROVEN"},
    })
 except Exception as ex:output["error"]=type(ex).__name__+":"+str(ex)[:215]
 raw=(json.dumps(output,sort_keys=True,indent=2)+"\n").encode()
 rec=ROOT/("R9_VERSIONED_SHADOW_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
 with rec.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
 print(json.dumps({"state":output["state"],"verdict":output.get("verdict"),"receipt":str(rec),
 "sha256":sha256(raw).hexdigest(),"error":output.get("error"),"actual_owners":output.get("live_native_process_types")}))
 return 0 if output["state"].startswith("PASS_") else 2
if __name__=="__main__":sys.exit(main())
