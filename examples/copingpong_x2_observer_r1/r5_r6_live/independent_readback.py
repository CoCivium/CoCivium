from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import os,subprocess,json,sys
ROOT=Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_ObserveR6_R4")
OLD=Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_WorkPad_Candidate_R0")
R6=Path(r"D:\CoCivium\CoFarm\CoObserve_IsolatedReceiver_20261130_R6")
def load(p):return json.loads(p.read_bytes())
def digest(p):return sha256(p.read_bytes()).hexdigest()
def must(cond,name):
 if not cond:raise ValueError(name)
try:
 status=load(ROOT/"renderer_status.json")
 receipt=load(ROOT/"cutover_receipt_20261130T133101862Z.json")
 uia=load(ROOT/"live_r5_r6_uia_receipt_r1.json")
 pid=int(status["pid"])
 proof=load(ROOT/("r5_r6_receiver_ack_"+str(pid)+".json"))
 old=load(OLD/"last_exit.json")
 p=subprocess.run(["pwsh","-NoProfile","-NonInteractive","-Command",
   "(Get-CimInstance Win32_Process -Filter 'ProcessId="+str(pid)+"').CommandLine"],
   capture_output=True,text=True,timeout=12)
 must(p.returncode==0 and "Start-CoDesktopR5_R6.ps1" in p.stdout,"OWNER_NOT_LIVE")
 must(status["bar_visible"] and status["orb_visible"] and status["appbar_registered"],"NATIVE_BAR_NOT_VISIBLE")
 must(status["receiver_ack"]=="NOT_ESTABLISHED","COTIME_ACK_UNEXPECTED_PROMOTION")
 must(pid==uia["pid"]==proof["receiver_pid"]==receipt["new_pid"],"RECEIVER_PROCESS_DISAGREEMENT")
 must(receipt["state"]=="PASS_LIVE_R5_SOURCE_READPROOF_FROM_NATIVE_PROCESS","CUTOVER_RESULT")
 must(receipt["rollback_state"]=="NOT_NEEDED","ROLLBACK_STATE")
 must(uia["passed"]==uia["total"]==13 and all(uia["checks"].values()),"NATIVE_UIA_CHECKS")
 must(proof["local_pickup_state"]=="R5_NATIVE_WORKPAD_EXACT_SOURCE_READPROOF","PROOF_STATE")
 must(proof["work_id"]=="CoObserve.IsolatedReceiver.20261130.R6","WORK_ID")
 must(proof["source_ack_sha256"]==digest(R6/"RECEIVER_ACK_R6.json"),"R6_SOURCE_SHA_CHANGED")
 must(proof["receiver_is_live_process"] and not proof["user_acceptance"],"RECEIVER_NONCLAIM")
 must(old["pid"]==receipt["old_pid"] and old["state"]=="STOPPED","PREDECESSOR_EXIT_PROOF")
 must(receipt["new_schedulers"]==0 and receipt["external_sends"]==0 and receipt["autostart_changed"] is False,"UNSUPPORTED_EFFECT")
 age=(datetime.now(timezone.utc)-datetime.fromisoformat(status["observed_at"])).total_seconds()
 must(0<=age<100,"LIVE_STATUS_STALE")
 result={"schema":"CoCivium.CoBarR5.CoObserveR6.IndependentLiveReadback.R0",
   "observed_utc":datetime.now(timezone.utc).isoformat(),
   "state":"PASS_INDEPENDENT_LIVE_R5_SOURCE_READPROOF",
   "receiver_pid":pid,"previous_pid":receipt["old_pid"],
   "live_status_age_seconds":round(age,2),
   "live_r5_ack_only":"PICKED_UP_HISTORIC_R6_WITH_SCOPED_LOCAL_READPROOF",
   "legacy_cotime_ack":status["receiver_ack"],
   "human_ux_acceptance":False,"cross_vendor_autonomous_cycle":False,
   "source_sha256":{name:digest(ROOT/name) for name in ["Start-CoDesktopR5_R6.ps1","CoBarWorkPadR6.ps1",
    "Stop-CoDesktopR5_R6.ps1","Test-R5LiveObserveR6_R1.ps1","Cutover-R5R6-R1.ps1",
    "live_r5_r6_uia_receipt_r1.json","cutover_receipt_20261130T133101862Z.json",
    "r5_r6_receiver_ack_"+str(pid)+".json"]},
   "effect_boundary":{"new_schedulers":0,"external_sends":0,"autostart_changed":False},
   "lifecycle_evidence":{"r6_source_to_live_r5":"PICKED_UP__EXACT_RECEIVER_READPROOF",
     "full_ecosystem_integration":"NOT_PROVEN",
     "coex":"NOT_PROVEN"},
   "ux_summary":"Native UI automation 13/13; human-use acceptance unproven.",
   "nonclaims":["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
      "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
      "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
      "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
      "HISTORICAL_R6_NE_CURRENT_WORK","ONE_HOST_NE_CROSS_VENDOR_AUTOCYCLE"]}
except Exception as e:
 result={"state":"HOLD_INDEPENDENT_LIVE_READBACK","error":type(e).__name__+":"+str(e)[:180]}
raw=(json.dumps(result,indent=2)+"\n").encode()
dest=ROOT/("PostCutoverIndependent_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with dest.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":result["state"],"error":result.get("error"),"owner":result.get("receiver_pid"),
  "sha256":sha256(raw).hexdigest(),"path":str(dest)},sort_keys=True))
if result["state"].startswith("HOLD"):sys.exit(2)
