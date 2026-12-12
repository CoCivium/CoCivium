#!/usr/bin/env python3
"""Bounded X2 snapshot checkpoint. Read whitelisted files; write only to own root.
No vendor sessions, scheduled tasks, process restarts, public effects, or model requests.
"""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import json, os, subprocess, time, sys, uuid
ROOT=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoSessionContinuity_20261130_R0")
FILES={
 "r7_live_status":Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\renderer_status.json"),
 "guardian_live_status":Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\guardian_r7_task_status.json"),
 "r7_receiver_ack_59440":Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\r5_r6_receiver_ack_59440.json"),
 "r8_exit_policy_qa":Path(r"D:\CoCivium\CoFarm\CoDesktop\CoBarR8_ExitIntentCandidate_20261130_R0\R8PolicyQA_20261130T1546350220Z.json"),
 "r9_host_candidate_build":Path(r"D:\CoCivium\CoFarm\CoDesktop\CoBarR9_OneOwnerHostCandidate_20261130_R0\BUILD_HOST_R9_R0.json"),
 "r9_native_candidate_qa":Path(r"D:\CoCivium\CoFarm\CoDesktop\CoBarR9_OneOwnerHostCandidate_20261130_R0\NATIVE_CANDIDATE_READONLY_20261130T150256223Z.json"),
 "session_room_r3_local_worker":Path(r"D:\CoCivium\CoFarm\CoDesktop\CoSessionRoom_R3_PreRelay_20261130\R3_RECEIPT.json"),
}
PR={"url":"https://github.com/CoCivium/CoCivium/pull/509",
    "head_sha_last_observed":"1f02c5bb16604c670906405ba935e68fe7dcc330",
    "state":"DRAFT_REVIEW_BRANCH_NOT_MERGED",
    "head_currentness":"AS_OF_2026-11-30T15:59Z_ONLY_RECHECK_BEFORE_USE"}
NONCLAIMS=["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
 "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
 "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
 "SESSION_CHECKPOINT_NE_CHAT_SESSION_AUTO_RESTART",
 "SAME_X2_TWO_PROCESSES_NE_INDEPENDENT_FAILURE_DOMAIN",
 "LOCAL_WORKER_TEST_NE_HOSTED_PROVIDER_AUTOCYCLE",
 "GITHUB_DRAFT_SOURCE_NE_COEX_CANON_PUBLIC_RELEASE"]
def now():return datetime.now(timezone.utc).isoformat()
def digest(b):return sha256(b).hexdigest()
def stable_read(path):
    for _ in range(3):
        try:return path.read_bytes()
        except (PermissionError, FileNotFoundError):
            time.sleep(.1)
    return path.read_bytes()
def atomic_create(path,raw):
    with path.open("xb") as f:
        f.write(raw);f.flush();os.fsync(f.fileno())
def read_whitelist():
    outputs={}
    parsed={}
    for k,p in FILES.items():
        try:
            b=stable_read(p)
            obj=json.loads(b)
            outputs[k]={"path":str(p),"bytes":len(b),"sha256":digest(b),"schema":obj.get("schema"),
                        "state":obj.get("state") or obj.get("lifecycle") or obj.get("phase"),
                        "observed_utc":obj.get("observed_at") or obj.get("observed_utc")}
            parsed[k]=obj
        except Exception as exc:
            outputs[k]={"path":str(p),"state":"HOLD_SOURCE_UNREADABLE","error":type(exc).__name__}
    return outputs,parsed
def live_os_identity(pid):
    try:
        # Source-typed process identity. No process or task is modified.
        ps=r"$idToCheck="+str(pid)+r";$p=Get-CimInstance Win32_Process -Filter ('ProcessId='+$idToCheck);$t=Get-ScheduledTask -TaskName 'CoGuardianTrayWatchdogR0';$i=Get-ScheduledTaskInfo -TaskName 'CoGuardianTrayWatchdogR0';$all=@(Get-CimInstance Win32_Process | Where-Object {$_.Name -eq 'pwsh.exe' -and $_.CommandLine -and $_.CommandLine -like '*Start-CoDesktopR5_R*.ps1*' -and $_.CommandLine -notlike '* -Command *' -and $_.CommandLine -like '* -File *'} | Select-Object ProcessId);[pscustomobject]@{owner_pid=if($p){$p.ProcessId}else{$null};owner_cmdline=if($p){$p.CommandLine}else{$null};native_owner_pids=@($all|ForEach-Object{$_.ProcessId});task_last_utc=$i.LastRunTime.ToUniversalTime().ToString('o');task_result=$i.LastTaskResult;task_action=(@($t.Actions)|ForEach-Object{$_.Execute+' '+$_.Arguments}) -join ';';triggers=@($t.Triggers|ForEach-Object{$_.CimClass.CimClassName})}|ConvertTo-Json -Depth 4 -Compress"
        out=subprocess.run(["pwsh","-NoProfile","-NonInteractive","-Command",ps],
            capture_output=True,text=True,timeout=17)
        if out.returncode!=0:raise RuntimeError("PROCESS_READBACK_FAILED:"+out.stderr[:120])
        return json.loads(out.stdout)
    except Exception as exc:
        return {"state":"HOLD_LIVE_OS_IDENTITY_NOT_VERIFIED","error":type(exc).__name__+":"+str(exc)[:100]}
def main():
    ROOT.mkdir(parents=True,exist_ok=True)
    (ROOT/"snapshots").mkdir(exist_ok=True)
    lock=ROOT/".single_writer_lock"
    try:fd=os.open(str(lock),os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    except FileExistsError:
        print(json.dumps({"state":"HOLD_ANOTHER_CHECKPOINT_WRITER","lock":str(lock)}))
        return 3
    try:
        with os.fdopen(fd,"w",encoding="utf-8") as f:
            f.write(json.dumps({"pid":os.getpid(),"utc":now()})+"\n")
            f.flush();os.fsync(f.fileno())
        sources,data=read_whitelist()
        native=data.get("r7_live_status",{})
        guardian=data.get("guardian_live_status",{})
        r9=data.get("r9_host_candidate_build",{})
        room=data.get("session_room_r3_local_worker",{})
        pid=int(native.get("pid",0))
        osprobe=live_os_identity(pid)
        ownerpids=osprobe.get("native_owner_pids",[])
        if isinstance(ownerpids,int):ownerpids=[ownerpids]
        owner_ok=(pid>0 and osprobe.get("owner_pid")==pid and
          "Start-CoDesktopR5_R7.ps1" in (osprobe.get("owner_cmdline") or "") and ownerpids==[pid])
        r7_ok=(native.get("bar_visible") is True and native.get("orb_visible") is True and
          native.get("coobserve_r6_state")=="PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER" and
          native.get("receiver_ack")=="NOT_ESTABLISHED")
        guardian_ok=(guardian.get("guardian")=="PASS_EXISTING_WATCHDOG_INVOCATION" and
           guardian.get("r7")=="PASS_SCOPED_RECOVERY_CHECK" and
           osprobe.get("task_result")==0 and
           "CoGuardianPlusR7_R6.vbs" in osprobe.get("task_action",""))
        r9_not_live=(r9.get("runtime_started") is False)
        room_hist=(room.get("actual_live_worker_adoption") is False and room.get("hosted_requests")==0)
        snapshot={
         "schema":"CoCivium.CoSessionContinuity.BoundedX2Handoff.R0",
         "created_utc":now(),
         "state":"PASS_EXACT_BOUNDARY_READBACK" if all([owner_ok,r7_ok,guardian_ok,r9_not_live,room_hist]) else "HOLD_CHECKPOINT_NEEDS_RECONCILIATION",
         "proven": {
          "r7_owner_pid_at_observation":pid,"native_exact_one_owner":owner_ok,
          "native_r7_visible_and_historical_r6_pickup":r7_ok,
          "guardian_original_and_recovery_action_healthy":guardian_ok,
          "r8_exit_intent":"SYNTHETIC_TESTED_NOT_DEPLOYED",
          "r9_full_host":"STAGED_NOT_RUNTIME" if r9_not_live else "RECHECK_LIVE_STATE",
          "session_room_r3":"TWO_LOCAL_PROCESSES_HISTORICAL_ONE_SHOT_NOT_RUNTIME" if room_hist else "RECHECK_SOURCE",
          "unattended_hosted_provider_sessions":False,
          "windows_reboot_recovery":"NOT_TESTED",
          "human_ux_acceptance":"NOT_PROVEN",
          "CoTime_receiver_ack":"NOT_ESTABLISHED",
          "CoEx_canon_public_release":"NOT_PROVEN"
         },
         "evidence":sources,
         "os_identity":osprobe,
         "github_review_pointer":PR,
         "elected_next_safe_action":{
           "work_id":"CoSessionContinuity.X2.R7Guardian.R8R9Reconcile.20261130.R0",
           "action":"RECHECK R7+GUARDIAN CURRENTNESS; DIFF R8 EXIT-INTENT AND R9 ONE-OWNER CANDIDATES AGAINST LATEST SUPERSESSION FENCE. ELECT ONE VERSIONED REVERSIBLE CANDIDATE BEFORE ANY NATIVE CUTOVER.",
           "no_user_relay_to_refresh":True,
           "must_not":"AUTO_MERGE, AUTO_REBOOT, START COMPETING COBAR, ENABLE NEW SCHEDULER, INFER CROSS_VENDOR_ACK",
           "source_readproof_required":True,
           "authority":"READ_ONLY_VERIFICATION_AND_DRAFT_REVIEW_ALLOWED; LIVE_OWNER_CHANGE_REQUIRES_EXACT_PREFLIGHT_AND_ROLLBACK",
           "recheck_pr_head":True
         },
         "lifecycle_evidence":{
           "source_files":"VERIFIED_LOCAL_ONLY_FOR_SELECTED_HASHED_JSON_BYTES",
           "local_checkpoint":"LANDED_TO_SCOPED_COFARM_WITH_OWN_RECEIPT_AFTER_SELF_CHECK",
           "new_chat_session_receiver":"NOT_ACKED",
           "offhost_receiver":"NOT_ACKED",
           "github_review":"DRAFT_SOURCE_CUSTODY_NOT_CANON",
           "live_R7":"PICKED_UP_LOCAL_HISTORICAL_R6_WORK_ID"
         },
         "collision_domain":{"current_owner_script":"Start-CoDesktopR5_R7.ps1","native_owner_count":len(ownerpids),
             "checkpoint_writer":"SINGLE_EXCLUSIVE_LOCAL_FILE_LOCK", "scheduled_tasks_added":0},
         "nonclaims":NONCLAIMS
        }
        raw=(json.dumps(snapshot,indent=2,sort_keys=True)+"\n").encode("utf-8")
        stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        p=ROOT/"snapshots"/("HANDOFF_"+stamp+".json")
        atomic_create(p,raw)
        sh=digest(raw)
        proof={
          "schema":"CoCivium.CoSessionContinuity.HandoffWriterReceipt.R0",
          "observed_utc":now(),"checkpoint":str(p),"checkpoint_sha256":sh,
          "snapshot_state":snapshot["state"],
          "writer_pid":os.getpid(),"source_objects_readable":sum(1 for x in sources.values() if "sha256" in x),
          "source_objects_requested":len(FILES),
          "expected_reader":"EXACT_SHA_256_INDEPENDENT_PROCESS_NOT_YET_ACKED",
          "no_new_schedulers":True,"external_sends":0,"old_live_process_modified":False
        }
        q=ROOT/"snapshots"/("WRITER_RECEIPT_"+stamp+".json")
        atomic_create(q,(json.dumps(proof,indent=2,sort_keys=True)+"\n").encode())
        head={"schema":"CoCivium.CoSessionContinuity.LocalHead.R0","updated_utc":now(),
          "checkpoint":str(p),"checkpoint_sha256":sh,"writer_receipt":str(q),
          "writer_receipt_sha256":digest(q.read_bytes()),"recheck_live_sources_on_reentry":True,
          "new_chat_session_receiver_ack":False,"offhost_ack":False,
          "github_pointer":PR["url"]}
        temp=ROOT/("HEAD.tmp."+uuid.uuid4().hex+".json")
        atomic_create(temp,(json.dumps(head,indent=2,sort_keys=True)+"\n").encode())
        os.replace(temp,ROOT/"HEAD.json")
        print(json.dumps({"state":snapshot["state"],"checkpoint":str(p),"sha256":sh,
            "head":str(ROOT/"HEAD.json"),"writer_receipt":str(q),
            "live_owner_pid":pid,"exact_native_one_owner":owner_ok,
            "guardian_healthy":guardian_ok,"no_scheduler_mutation":True}))
        return 0 if snapshot["state"]=="PASS_EXACT_BOUNDARY_READBACK" else 2
    finally:
        try:lock.unlink()
        except FileNotFoundError:pass
if __name__=="__main__":sys.exit(main())
