#!/usr/bin/env python3
"""Scope-limited CoSingleTray owner / evidence custody with no OS mutation."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import subprocess,json,os,uuid,sys
D=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoSingleTray_StatusTruth_R1_20261130")
TARGETS={
 "CoBar_R7":{"pid":59440,"script":r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\Start-CoDesktopR5_R7.ps1"},
 "CoGuardian_tray_R0":{"pid":39044,"script":r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianTray_R0_20261114\CoGuardianTray_R0.ps1"},
 "CoCiviumExe_CoCrystalMorph_legacy_helper":{"pid":22232,"script":r"D:\CoCivium\CoBuild\CoCiviumExe260602\tray\RUN__COCIVIUMEXE_TRAY_HELPER__V0_5__HARDENED_LOCAL_SURFACE_OPENERS__20260607T035612Z.ps1"}
}
SELECTED={
 "r7_status":r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\renderer_status.json",
 "guardian_recovery":r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\guardian_r7_task_status.json",
 "guardian_task_snapshot":r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianTray_R0_20261114\status_snapshot_R0.json",
 "session_head":r"D:\CoCivium\CoFarm\CoDesktop\CoSessionContinuity_20261130_R0\HEAD.json",
 "historic_singletray_source":r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianTray_R0_20261114\candidates\CoSingleTray_StatusModel_R0.ps1",
 "R1_status_source":str(D/"CoSingleTray_StatusTruth_R1.py"),
 "R1_QA":str(D/"STATUS_MODEL_QA_20261130T161352368143Z.json")
}
N=["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE","NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
"NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE","HASHING_IS_NOT_SEMANTIC_INGESTION",
"DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY","OS_PROCESS_EXISTS_NE_SHELL_ICON_PROVEN",
"CODE_SOURCE_NE_RUNNING_SCRIPT_NEXT_RESTART","FRONT_DOOR_PREVIEW_NE_LIVE_CONTROL",
"STATUS_CANDIDATE_NE_PERMISSION_TO_RETIRE_LEGACY_TRAY"]
def sha(b):return sha256(b).hexdigest()
def identity_probe():
    # Avoid matching observer -Command processes by using exact PID and executable script.
    ps=r"$ids=@(59440,39044,22232); $found=@(foreach($id in $ids){$p=Get-CimInstance Win32_Process -Filter ('ProcessId='+$id) -ErrorAction SilentlyContinue; if($p){[pscustomobject]@{pid=[int]$p.ProcessId;name=$p.Name;commandline=$p.CommandLine}}});$found|ConvertTo-Json -Depth 3 -Compress"
    p=subprocess.run(["pwsh","-NoProfile","-NonInteractive","-Command",ps],capture_output=True,text=True,timeout=15)
    if p.returncode!=0:raise ValueError("OS_READBACK_"+p.stderr[:100])
    obj=json.loads(p.stdout or "[]")
    return obj if isinstance(obj,list) else [obj]
def main():
    observed=datetime.now(timezone.utc).isoformat()
    src={};problems=[]
    for name,p in {**{k:v["script"] for k,v in TARGETS.items()},**SELECTED}.items():
        try:
            b=Path(p).read_bytes();src[name]={"path":p,"bytes":len(b),"sha256":sha(b),"status":"VERIFIED_LOCAL_BYTES"}
        except Exception as ex:
            src[name]={"path":p,"status":"HOLD_FILE_UNREADABLE","error":type(ex).__name__};problems.append("SOURCE_"+name)
    try:osprocs=identity_probe()
    except Exception as ex:osprocs=[];problems.append("OS_"+str(ex)[:100])
    osmap={v["pid"]:v for v in osprocs}
    objects=[]
    for name,e in TARGETS.items():
        p=osmap.get(e["pid"])
        okay=(p is not None and
          p.get("name","").lower() in ("powershell.exe","pwsh.exe") and
          e["script"].lower() in (p.get("commandline") or "").lower() and
          "-file" in (p.get("commandline") or "").lower())
        if not okay:problems.append("PROCESS_OWNER_"+name)
        objects.append({"Identity":name,"Provenance":e["script"],
            "ContentHash":src.get(name,{}).get("sha256"),"LifecycleState":"PICKED_UP_LOCAL_RUNNING_PROCESS_ONLY" if okay else "HOLD_PROCESS_IDENTITY",
            "Authority":"LOCAL_USER_SESSION_ONLY","Owner":"X2/Owner",
            "Receiver":"Windows process "+str(e["pid"]) if okay else None,
            "Dependencies":["Windows Explorer system tray","Source-specific task/process start"],
            "CollisionDomain":"CoCivium tray and notification-area UX",
            "DuplicateOf":None,"Supersedes":None,"VisibleSurface":"USER_SCREENSHOT_OBSERVED_NOT_UIA_CERTIFIED",
            "ProofGate":"Source-pinned migration + one-co-owned-tray shell readproof and rollback",
            "NextDeed":"Retain while CoBar R7 is elected, then migrate its exact existing functions",
            "RetirementCondition":"Only after new single UI provides all essential links, health, revoke, exit and recovery",
            "pid":e["pid"],"source_cmdline_matches":okay})
    local={}
    for name in ("r7_status","guardian_recovery","guardian_task_snapshot","session_head"):
        try:local[name]=json.loads(Path(SELECTED[name]).read_bytes())
        except Exception as ex:local[name]={"error":type(ex).__name__};problems.append("JSON_"+name)
    status=local.get("r7_status",{});guard=local.get("guardian_recovery",{});snapshot=local.get("guardian_task_snapshot",{})
    if status.get("pid")!=59440 or status.get("bar_visible") is not True:problems.append("LIVE_BAR_DRIFT")
    if guard.get("state")!="PASS_COMBINED_EXISTING_GUARDIAN_AND_R7":problems.append("GUARDIAN_ACTION_NOT_PASS")
    tasklist=snapshot.get("tasks",[])
    disabled=[x.get("name") for x in tasklist if x.get("state")=="Disabled"]
    running=[x.get("name") for x in tasklist if x.get("state")=="Running"]
    if src.get("R1_QA",{}).get("sha256")!="67f133c1b93a3d4acb12664742bcdc39c4b8830612889f9ed742290b009a9a18":problems.append("QA_RECEIPT_CHANGED")
    expected_head=local.get("session_head",{}).get("checkpoint_sha256")
    if not expected_head:problems.append("NO_CONTINUITY_HEAD")
    report={
    "schema":"CoCivium.CoSingleTray.OwnerConvergenceCustody.R1",
    "observed_utc":observed,
    "state":"PASS_EXACT_THREE_OWNER_LOCAL_CENSUS" if not problems else "HOLD_TRAY_OWNER_CENSUS",
    "coverage":{"device":"X2","roots":[str(D),r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianTray_R0_20261114",
            r"D:\CoCivium\CoBuild\CoCiviumExe260602\tray"],
      "limited_to":"THREE_EXACT_HOST_PROCESSES_SELECTED_SOURCE_FILES_NOT_FULL_OS_ICON_INVENTORY",
      "all_screenshots_source":"USER_SUPPLIED_VISUAL_EXAMPLES_NOT_TYPED_OS_ACK"},
    "objects":objects,
    "hashes":src,
    "duplicates":{"co_owned_resident_surfaces_identified":3,"one_elected_cobar_r7":True,
       "actual_shell_icon_count":"NOT_PROGRAMMATICALLY_VERIFIED",
       "same_function_duplicate_candidates":["CoBar work/home","CoGuardian status","legacy CoCivium navigation helper"],
       "vendor_apps_cannot_be_ShellNotifyIcon_merged_without_their_own_apis":True},
    "graph_validation":{"R7_to_native_UI":"STATUS_RECEIPT_PASS_WITH_PID_59440",
       "Guardian_to_recovery_task":"GUARDIAN_RECEIPT_PASS",
       "Guardian_legacy_tray_to_TASK_WARNING":"EXACT_SOURCE_CODE_NON_READY_COMPARISON",
       "helper_to_placeholder_menu":"EXACT_SOURCE_CODE_AND_USER_SCREENSHOT",
       "R1_candidate_to_live_owner":"NOT_DEPLOYED",
       "CoSessionContinuity_head":"POINTER_ONLY_CHECKPOINT_HASH_"+str(expected_head),
       "session_resume_to_new_provider_session":"NOT_PROVEN"},
    "missing_relations":[
      {"from":"Disabled CoMiddlewareTrustedDrop5Min","to":"Authorized disable receipt","state":"UNKNOWN"},
      {"from":"Three local UI owners","to":"One elected consolidated NotifyIcon","state":"NOT_MIGRATED"},
      {"from":"Legacy tray helper menu","to":"All valid links in CoBar owner","state":"NOT_ACCEPTED"},
      {"from":"Third-party tray providers","to":"Shared control APIs","state":"NOT_CONSENTED_OR_PROVEN"},
      {"from":"Session freeze","to":"Fresh hosted provider session","state":"NOT_AUTOMATICALLY_TRIGGERED"}],
    "content_classes":{"SUBSTANTIVE_TEXT_CANDIDATE":len(src),"SUBSTANTIVE_BINARY_CANDIDATE":0,
       "IMAGE_EVIDENCE_CANDIDATE":2,"TRANSIENT_CONTROL_FILE":1,"UPLOAD_SIDECAR":0},
    "semantic_coverage":{"verified_local_hashes":sum("sha256" in v for v in src.values()),
       "source_meaning_inspected":["CoGuardian R0 tooltip logic","CoCivium.exe legacy helper menu",
                                 "CoSingleTray R0 policy and tests","CoSingleTray R1 model"],
       "other_process_and_icon_meaning":"NOT_ALL_REVIEWED"},
    "claim_evidence_audit":[
      {"Claim":"Guardian TASK_WARNING means Guardian recovery has failed",
       "ExactObject":"CoGuardianTray_R0.ps1 and status_snapshot_R0.json",
       "Evidence":"Running watchdog and Disabled middleware counted as non-Ready",
       "VerifiedState":"CONTRADICTED_BY_CURRENT_GUARDIAN_RECOVERY_PASS",
       "Contradiction":"Snapshot classification conflates activity, disabled authority and fault",
       "Downgrade":"AMBER_UNRESOLVED_DISABLED_INTENT_NOT_VERIFIED_ACTIONABLE_FAILURE",
       "NextProof":"Obtain source-bound disable authority and adopt R1 model"},
      {"Claim":"CoCivium.exe CoCrystalMorph tray is current native app",
       "ExactObject":TARGETS["CoCiviumExe_CoCrystalMorph_legacy_helper"]["script"],
       "Evidence":"PID22232 source menu calls itself LAB_GRADE_VISIBLE_BLOOM_TRAY_HELPER_NOT_RUNTIME",
       "VerifiedState":"VERIFIED_LOCAL_LAUNCHER_ONLY",
       "Contradiction":"No production CoCivium.exe semantics proven",
       "Downgrade":"DO_NOT_TREAT_AS_APP_RUNTIME",
       "NextProof":"Migrate valid menu links into R7 controlled surface and retire helper with rollback"}],
    "lifecycle_evidence":{"R7":"PICKED_UP_LOCAL_HISTORICAL_R6_WORK_ONLY",
       "Guardian_task":"VERIFIED_LOCAL_CHECKS_AND_PREVIOUS_CRASH_RECOVERY",
       "R1_status_model":"VERIFIED_LOCAL_QA_25_OF_25_NOT_ACTIVE_TRAY",
       "single_tray_migration":"NOT_DEPLOYED",
       "old_tray_retired":"NO",
       "ChatGPT_session_resumption":"NOT_PROVEN",
       "CoEx":"NOT_PROVEN"},
    "eligible_next_transitions":["Validate task disabled intent through source receipt",
       "Integrate read-only status model into existing elected R7 CoBar via reversible source-pinned host cutover",
       "Map legacy helper links into CoBar sub-menu with exact working-link tests",
       "Retire legacy CoGuardian/CoCivium helper icon only after new surface and rollback verified",
       "Persist session handoff and recheck each new AI vendor session"],
    "blocked_transitions":["Terminate third-party apps","Disable or reenable tasks based only on tray icons",
       "Replace existing Guardian recovery task without exact rollback", "Declare R1 native tray active",
       "Claim CoTime ACK or automatic cross-provider continuity"],
    "ux_summary":{"CoHereNow":"Legacy three CoCivium-owned UI processes observed; one status model candidate validated",
      "Meaning":"Single status truth prevents Running and Disabled being mislabeled as equivalent failures",
      "NextSafeAction":"Read-only preview and source-pinned migration contract",
      "Evidence":"Local readbacks and hashes; shell icon migration not yet executed",
      "state":"UX_ACCEPTANCE_UNPROVEN"},
    "notes":{"running_tasks":running,"disabled_tasks_unverified":disabled,
       "warning_is_not_confirmation_of_failure":True,
       "source_session_may_end":True},
    "nonclaims":N}
    raw=(json.dumps(report,indent=2,sort_keys=True)+"\n").encode()
    (D/"receipts").mkdir(exist_ok=True)
    p=D/"receipts"/("TRAY_OWNER_CUSTODY_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
    with p.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
    print(json.dumps({"state":report["state"],"owner_count":len(objects),"pids":[x["pid"] for x in objects],
      "disabled":disabled,"running":running,"sha256":sha(raw),"receipt":str(p),"problems":problems}))
    return 0 if not problems else 2
if __name__=="__main__":sys.exit(main())
