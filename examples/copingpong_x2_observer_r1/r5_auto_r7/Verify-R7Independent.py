#!/usr/bin/env python3
"""Independent R7 live timer/receiver readback. No active-window interaction or OS mutation."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json,os,subprocess,time,sys
D=Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7")
O=Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_ObserveR6_R4")
R6=Path(r"D:\CoCivium\CoFarm\CoObserve_IsolatedReceiver_20261130_R6")
PIN="84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a"
def digest(p):return sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_bytes())
def must(c,reason):
 if not c:raise ValueError(reason)
def utc(s):return datetime.fromisoformat(s.replace("Z","+00:00")).astimezone(timezone.utc)
def status():
 s=load(D/"renderer_status.json")
 must(s["schema"]=="CoCivium.CoDesktop.RendererObservation.v1","SCHEMA")
 must(s["pid"]==19004,"PID")
 must(s["bar_visible"] and s["orb_visible"] and s["appbar_registered"],"FRONT")
 must(s["receiver_ack"]=="NOT_ESTABLISHED","COTIME_ACK")
 must(s["coobserve_r6_state"]=="PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER","R7_AUTO_STATE")
 must(s["coobserve_r6_human_input"]==0 and s["coobserve_r6_new_schedulers"]==0,"EFFECTS")
 must((datetime.now(timezone.utc)-utc(s["observed_at"])).total_seconds()<100,"STALE_RENDERER_STATUS")
 return s
receipt_path=D/"r7_cutover_receipt_20261130T134045897Z.json"
out={"schema":"CoCivium.CoBarR5.AutoObserveR7.IndependentReadback.R0",
 "observed_utc":datetime.now(timezone.utc).isoformat(),
 "state":"HOLD_INDEPENDENT_R7",
 "receiver":"X2 independent Python verifier (same machine)",
 "effects":{"new_schedulers":0,"external_sends":0,"foreground_UI_interaction":0},
 "nonclaims":["R7_LIVE_TIMER_NE_REBOOT_RECOVERY","ONE_HOST_NE_CROSS_PROVIDER_INDEPENDENCE",
   "UIA_PASS_NE_HUMAN_UX_ACCEPTANCE","SOURCE_HASH_NE_SEMANTIC_INGESTION",
   "NO_COEX_CANON_PUBLIC_RELEASE","LOCAL_IS_NOT_LANDED",
   "VALIDATION_IS_NOT_ACCEPTANCE","NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
   "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
   "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY"]}
try:
 first=status()
 pid=first["pid"]
 ack=D/("r5_r6_receiver_ack_"+str(pid)+".json")
 must(digest(R6/"RECEIVER_ACK_R6.json")==PIN,"R6_SOURCE_DRIFT")
 must(digest(ack)==first["coobserve_r6_ack_sha256"],"ACK_STATUS_DIGEST")
 a=load(ack)
 must(a["receiver_pid"]==pid and a["source_ack_sha256"]==PIN and
      a["local_pickup_state"]=="R5_NATIVE_WORKPAD_EXACT_SOURCE_READPROOF","ACK_ORIGIN")
 cut=load(receipt_path)
 must(cut["state"]=="PASS_LIVE_R7_TWO_MACHINE_TIMER_TICKS_AND_AUTO_R6_ACK" and cut["old_pid"]==54816 and cut["new_pid"]==pid,"CUTOVER")
 must(cut["auto_pickup_before_UIA"] and cut["auto_wake_tick_count"]==2,"NO_AUTOWAKE_PROOF")
 u=load(D/"live_r5_r7_uia_receipt_r1.json")
 must(u["pid"]==pid and u["passed"]==u["total"]==13 and all(u["checks"].values()),"UIA")
 old_exit=load(O/"last_exit.json")
 must(old_exit["pid"]==54816 and old_exit["state"]=="STOPPED","PREDECESSOR")
 p=subprocess.run(["pwsh","-NoProfile","-NonInteractive","-Command",
    "(Get-CimInstance Win32_Process -Filter 'ProcessId=19004').CommandLine"],capture_output=True,text=True,timeout=15)
 must(p.returncode==0 and "Start-CoDesktopR5_R7.ps1" in p.stdout,"LIVE_PROCESS_NOT_OWNED")
 second=None
 for _ in range(125):
  time.sleep(.2)
  second=status()
  if second["coobserve_r6_check_utc"] != first["coobserve_r6_check_utc"]:
   break
 must(second is not None and second["coobserve_r6_check_utc"]!=first["coobserve_r6_check_utc"],"NO_SUBSEQUENT_TIMER_TICK")
 lag=(utc(second["coobserve_r6_check_utc"])-utc(first["coobserve_r6_check_utc"])).total_seconds()
 must(10<=lag<=35,"TIMER_CADENCE_CHANGED")
 must(second["coobserve_r6_ack_sha256"]==first["coobserve_r6_ack_sha256"]==digest(ack),"ACK_CHANGED_ON_REFRESH")
 must(second["receiver_ack"]=="NOT_ESTABLISHED","COTIME_CLAIM_PROMOTED")
 out["state"]="PASS_EXACT_LIVE_R7_AUTO_PICKUP_WITH_FOLLOWUP_TICK"
 out["owner_pid"]=pid
 out["timer_tick_delta_seconds"]=round(lag,2)
 out["first_check_utc"]=utc(first["coobserve_r6_check_utc"]).isoformat()
 out["second_check_utc"]=utc(second["coobserve_r6_check_utc"]).isoformat()
 out["human_input_during_test"]=0
 out["source_age_seconds_at_latest_check"]=second["coobserve_r6_source_age_seconds"]
 out["source_readproof_sha256"]=digest(ack)
 out["sha256"]={n:digest(D/n) for n in ["Start-CoDesktopR5_R7.ps1","CoAutoObserveR7.ps1",
   "CoBarWorkPadR7.ps1","Stop-CoDesktopR5_R7.ps1","Test-R5LiveObserveR7_R1.ps1",
   "r7_cutover_receipt_20261130T134045897Z.json","live_r5_r7_uia_receipt_r1.json",
   "r5_r6_receiver_ack_"+str(pid)+".json"]}
 out["lifecycle_evidence"]={"historical_R6_to_live_R7":"PICKED_UP_WITH_EXACT_RECEIVER_READPROOF",
   "continuing_native_timer":"TWO_SEPARATE_REFRESH_OBSERVATIONS",
   "reboot_recovery":"UNPROVEN","hosted_cross_vendor":"UNPROVEN"}
 out["ux_summary"]="Native UIA pass for source display; actual human acceptance unproven."
 # Original cutover labels timestamps with _utc but uses locale-formatted strings.
 out["prior_receipt_issue"]="first_auto_check_utc and second_auto_check_utc in R0 cutover receipt are Toronto-locale strings; use ISO timestamps in this readback instead."
except Exception as exc:
 out["error"]=type(exc).__name__+":"+str(exc)[:220]
raw=(json.dumps(out,indent=2,sort_keys=True)+"\n").encode()
target=D/("IndependentR7_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with target.open("xb") as f:
 f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":out["state"],"owner":out.get("owner_pid"),"tick_delta_s":out.get("timer_tick_delta_seconds"),
 "sha256":sha256(raw).hexdigest(),"receipt":str(target),"error":out.get("error")}))
if out["state"].startswith("HOLD"):sys.exit(2)
