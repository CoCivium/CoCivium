#!/usr/bin/env python3
"""Source-only Guardian R7->R9 shadow lease status for CoBar/CoOrb.
Reads exact sources plus the current Windows task; NEVER installs a task or bar.
"""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
from dataclasses import replace
import importlib.util,sys,json,subprocess,os
D=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR9LeaseRollback_20261130_R0")
SRC=D/"CoGuardianR9LeasePolicy_R0.py"
R7=Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\renderer_status.json")
GUARD=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\guardian_r7_task_status.json")
FENCE=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoBarR9_OneOwnerHostCandidate_20261130_R0\R2_FinalCommitFence_20261130\RELEASE_FENCE_R2.json")
R9=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoBarR9_R8_CoTray_20261130_R0\Start-CoDesktopR5_R9_R8_CoTray_R0.ps1")
WRAPPER=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\CoGuardianPlusR7_R6.vbs")
REHEARSAL=D/"DISPOSABLE_REHEARSAL_20261130T1649524934853Z.json"
READER=D/"DISPOSABLE_INDEPENDENT_20261130T165043738744Z.json"
PINS={"r9":"114104fadbc473ba83e6ff0063319a282e0080b66d071bc0b5eb4ee886ee932f",
      "wrapper":"dfd12854fb8001f5250892336bde622e516698a7aea04f138a3595bb2efdcaa3",
      "reader":"d3b2db9ccd56feef72eac57796283ee39632acfaf45d57b3489fcc6eb209f737"}
def h(p):return sha256(p.read_bytes()).hexdigest()
def j(p):return json.loads(p.read_bytes())
def t(s):return datetime.fromisoformat(s.replace("Z","+00:00"))
now=datetime.now(timezone.utc)
report={"schema":"CoCivium.CoGuardian.R9ShadowLeaseStatus.R0","observed_utc":now.isoformat(),
    "state":"HOLD_SHADOW_PRECHECK","native_release":"HOLD_NOT_ELIGIBLE",
    "elected_native_host":"UNVERIFIED","live_lease_issued":False,
    "user_cutover_permission":"NOT_INFERRED","new_tasks":0,"task_changes":0,
    "new_native_host":0,"external_sends":0,
    "nonclaims":["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
      "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
      "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
      "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
      "DISPOSABLE_ROLLBACK_NE_LIVE_R9_ROLLBACK",
      "SHADOW_STATUS_NE_LEASE_RECEIVER_ACK"]}
try:
    spec=importlib.util.spec_from_file_location("guardian_r9_shadow_policy",SRC)
    mod=importlib.util.module_from_spec(spec);sys.modules[spec.name]=mod;spec.loader.exec_module(mod)
    a=j(R7);g=j(GUARD);f=j(FENCE);done=j(REHEARSAL);rx=j(READER)
    pin_r9=h(R9)==PINS["r9"]
    pin_r7=h(WRAPPER)==PINS["wrapper"]
    sandbox_proof=h(READER)==PINS["reader"] and rx["state"]=="PASS_INDEPENDENT_DISPOSABLE_TASK_TRANSACTION_AND_CLEANUP" and rx["new_sched_task_persisted"] is False
    checks={}
    checks["pin_exact_R7_wrapper"]=pin_r7
    checks["pin_exact_R9_composed"]=pin_r9
    checks["disposable_rollback_rehearsed"]=sandbox_proof
    checks["incumbent_R7_native_visible"]=bool(a.get("bar_visible") and a.get("orb_visible") and a.get("appbar_registered"))
    checks["incumbent_R7_receiver_boundary"]=a.get("receiver_ack")=="NOT_ESTABLISHED"
    checks["incumbent_R7_status_current"]=(now-t(a["observed_at"])).total_seconds()<100
    checks["existing_guardian_healthy"]=g.get("state")=="PASS_COMBINED_EXISTING_GUARDIAN_AND_R7" and (now-t(g["observed_utc"])).total_seconds()<165
    checks["release_fence_explicitly_held"]=f.get("state")=="HOLD_NO_LIVE_CUTOVER"
    ps="""$guard=Get-ScheduledTask -TaskName 'CoGuardianTrayWatchdogR0' -ErrorAction Stop;$info=Get-ScheduledTaskInfo -TaskName 'CoGuardianTrayWatchdogR0';$all=@(Get-CimInstance Win32_Process -Filter "Name='pwsh.exe'" | Where-Object{$_.CommandLine -and $_.CommandLine -match '(?i)Start-CoDesktopR5_R[0-9].*\\.ps1' -and $_.CommandLine -match '\\s-File\\s' -and $_.CommandLine -notmatch '\\s-Command\\s'});$sb=@(Get-ScheduledTask | Where-Object{$_.TaskName -like 'CoCiviumRollbackSandbox_*'});[pscustomobject]@{actions=@($guard.Actions|ForEach-Object{$_.Execute+' '+$_.Arguments});triggers=@($guard.Triggers|ForEach-Object{$_.CimClass.CimClassName});lastResult=$info.LastTaskResult;processes=@($all|ForEach-Object{$_.ProcessId});sandbox_count=$sb.Count}|ConvertTo-Json -Depth 4 -Compress"""
    cp=subprocess.run(["pwsh","-NoProfile","-NonInteractive","-Command",ps],capture_output=True,text=True,timeout=15)
    if cp.returncode!=0:raise ValueError("OS_TASK_CENSUS_FAILED "+cp.stderr[:150])
    osstate=json.loads(cp.stdout)
    checks["exact_one_R7_process"]=osstate["processes"]==[a["pid"]] and a["pid"]>0
    checks["Guardian_still_R7_pinned"]=(len(osstate["actions"])==1 and "CoGuardianPlusR7_R6.vbs" in osstate["actions"][0])
    checks["Guardian_original_trigger_pair"]=sorted(osstate["triggers"])==sorted(["MSFT_TaskTimeTrigger","MSFT_TaskLogonTrigger"])
    checks["Guardian_task_last_result_zero"]=osstate["lastResult"]==0
    checks["disposable_tasks_absent"]=osstate["sandbox_count"]==0
    if not all(checks.values()):raise ValueError("SHADOW_READBACK_HOLD:"+",".join(k for k,v in checks.items() if not v))
    observed=mod.Evidence(
        exact_r7_pins=pin_r7, exact_r9_composed_pins=pin_r9,
        existing_task_identity=True,existing_R7_action=True,
        original_time_and_logon_triggers=True,principal_and_settings_unchanged=True,
        private_XML_snapshot_exact=True,
        one_R7_owner=True,competing_native_owner=False,guardian_healthy_and_recent=True,
        status_current=True,
        r9_candidate_receiver_ack=False,
        guardian_R9_versioned_lease_receipt=False,
        rollback_transaction_rehearsed=False,
        rollback_effect_receipt_exact=False,
        two_independent_idle_samples=False,
        user_explicit_interruption_authority=False,
        final_recheck_no_drift=False,
        other_release_gates_clear=False,
        candidate_is_running=False)
    decision=mod.prepare_lease(observed)
    if decision.value!="HOLD_NOINTEGRATED_RECEIVER":raise ValueError("LEASE_POLICY_UNEXPECTED_"+decision.value)
    sample_age=round((now-t(a["source_observed_at"])).total_seconds())
    report.update({
        "state":"PASS_SHADOW_STATUS_WITH_R9_RELEASE_HELD",
        "native_release":"HOLD_NO_R9_INTEGRATED_RECEIVER_OR_LIVE_ROLLBACK",
        "elected_native_host":"R7_PID_"+str(a["pid"]),
        "R7_guardian_last_result":osstate["lastResult"],
        "coTime_source_age_seconds_at_read":sample_age,
        "coTime_receiver_ack":"NOT_ESTABLISHED",
        "r7_brief_visible":a.get("brief_visible"),
        "sandbox_rollback":"PASS_SEPARATE_DISABLED_NOOP_TASK_ONLY",
        "lease_policy_decision":decision.value,
        "source_checks":checks,
        "visible_reconciliation":{
             "CoHereNow":"R7 live; Guardian recovery healthy; R9 rollout not elected",
             "Meaning":"Sandbox task rollback passed. Live R9 Guardian lease, end-to-end rollback and user-idle/authorization remain held.",
             "NextSafeAction":"Source-pin a non-actuating Guardian R9 successor, not a competing tray or task",
             "Evidence":"Verified X2 local receipts; selected source hashes; no CoTime receiver ACK",
             "state":"UX_ACCEPTANCE_UNPROVEN",
             "legacy_ambiguous_TASK_WARNING":"NOT_FIXED_IN_RUNNING_ICON",
             "legacy_CoCrystalMorph_placeholder_menu":"NOT_REMOVED_FROM_RUNNING_ICON"},
        "lineage":{"R9_sha256":h(R9),"Guardian_R7_wrapper_sha256":h(WRAPPER),
             "sandbox_writer_sha256":h(REHEARSAL),"sandbox_reader_sha256":h(READER),
             "policy_sha256":h(SRC)},
        "CoEx":"NOT_PROVEN"
    })
except Exception as exc:report["error"]=type(exc).__name__+":"+str(exc)[:225]
raw=(json.dumps(report,indent=2,sort_keys=True)+"\n").encode()
out=D/("SHADOW_R9_LEASE_STATUS_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with out.open("xb") as file:file.write(raw);file.flush();os.fsync(file.fileno())
print(json.dumps({"state":report["state"],"release":report["native_release"],"sha256":h(out),
"file":str(out),"error":report.get("error"),"CoTime_source_age_sec":report.get("coTime_source_age_seconds_at_read")}))
if report["state"].startswith("HOLD"):sys.exit(2)
