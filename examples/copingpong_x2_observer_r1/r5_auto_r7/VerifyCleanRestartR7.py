#!/usr/bin/env python3
"""Independent same-host R7 restart readback. Only reads live receipts and observes a timer."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import time,json,os,subprocess,sys
D=Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7")
R6=Path(r"D:\CoCivium\CoFarm\CoObserve_IsolatedReceiver_20261130_R6")
OLD_PIN="5342976e728b90384dff144d486542d6e20daf2a609ba46dbd5c4d245c0ee4b6"
SOURCE_PIN="84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a"
def h(p):return sha256(p.read_bytes()).hexdigest()
def j(p):return json.loads(p.read_bytes())
def must(x,msg):
 if not x:raise ValueError(msg)
def utc(s):return datetime.fromisoformat(str(s).replace("Z","+00:00")).astimezone(timezone.utc)
def current():
 s=j(D/"renderer_status.json")
 must(s["pid"]==60000,"NOT_RESTARTED_OWNER")
 must(s["bar_visible"] and s["orb_visible"] and s["appbar_registered"],"NATIVE_UI_NOT_VISIBLE")
 must(s["coobserve_r6_state"]=="PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER","NO_AUTONOMOUS_READ")
 must(s["receiver_ack"]=="NOT_ESTABLISHED","COTIME_ACK_INCORRECT")
 must(s["coobserve_r6_human_input"]==0 and s["coobserve_r6_new_schedulers"]==0,"BOUNDARY")
 must((datetime.now(timezone.utc)-utc(s["observed_at"])).total_seconds()<100,"STALE")
 return s
out={"schema":"CoCivium.CoBarR5.AutoObserveR7.IndependentCleanRestartQA.R0",
 "observed_utc":datetime.now(timezone.utc).isoformat(),
 "state":"HOLD_RESTART_INDEPENDENT",
 "new_schedulers":0,"external_sends":0,
 "verified_state_ceiling":"CLEAN_PROCESS_RESTART_ONLY",
 "ux_state":"UX_ACCEPTANCE_UNPROVEN",
 "nonclaims":["CLEAN_RESTART_NE_CRASH_REBOOT_RECOVERY","ONE_HOST_NE_TWO_VENDOR_SESSIONS",
 "PICKUP_ACK_NE_CURRENT_SOURCE","LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
 "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
 "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY"]}
try:
 c=current()
 receipts=sorted(D.glob("r7_clean_restart_*.json"))
 must(len(receipts)==1,"RESTART_RECEIPT_COUNT")
 rr=j(receipts[0])
 must(rr["state"]=="PASS_CLEAN_RESTART_R7_WITH_AUTOMATIC_PICKUP","RESTART_RECEIPT_NOT_PASS")
 must(rr["prior_pid"]==19004 and rr["new_pid"]==60000 and rr["previous_owner_exit_verified"],"PID_PROVENANCE")
 must(rr["new_schedulers"]==rr["external_sends"]==rr["human_relay_during_test"]==0,"RESTART_BOUNDARY")
 must(rr["reboot_or_crash_recovery"]=="NOT_TESTED","UNSUPPORTED_REBOOT_CLAIM")
 must(h(R6/"RECEIVER_ACK_R6.json")==SOURCE_PIN,"UPSTREAM_CHANGED")
 oldack=D/"r5_r6_receiver_ack_19004.json"
 newack=D/"r5_r6_receiver_ack_60000.json"
 must(h(oldack)==OLD_PIN,"PRIOR_ACK_CHANGED")
 must(h(newack)==c["coobserve_r6_ack_sha256"],"NEW_ACK_DIGEST")
 ack=j(newack)
 must(ack["receiver_pid"]==60000 and ack["source_ack_sha256"]==SOURCE_PIN and
      ack["work_id"]=="CoObserve.IsolatedReceiver.20261130.R6","NEW_ACK_ORIGIN")
 exit=j(D/"last_exit.json")
 must(exit["pid"]==19004 and exit["state"]=="STOPPED","PREDECESSOR_EXIT")
 proc=subprocess.run(["pwsh","-NoProfile","-NonInteractive","-Command",
   "(Get-CimInstance Win32_Process -Filter 'ProcessId=60000').CommandLine"],capture_output=True,text=True,timeout=14)
 must(proc.returncode==0 and "Start-CoDesktopR5_R7.ps1" in proc.stdout,"LIVE_OWNER_CHANGED")
 second=None
 for _ in range(120):
  time.sleep(.2)
  second=current()
  if second["coobserve_r6_check_utc"]!=c["coobserve_r6_check_utc"]:break
 must(second is not None and second["coobserve_r6_check_utc"]!=c["coobserve_r6_check_utc"],"NO_NEW_TICK")
 delta=(utc(second["coobserve_r6_check_utc"])-utc(c["coobserve_r6_check_utc"])).total_seconds()
 must(10<=delta<=35,"TIMER_OUT_OF_BOUNDS")
 must(h(newack)==second["coobserve_r6_ack_sha256"],"DUPLICATE_RECEIPT_CHANGED")
 out["state"]="PASS_INDEPENDENT_CLEAN_RESTART_AND_LIVE_TIMER"
 out["new_owner_pid"]=60000
 out["previous_owner_pid"]=19004
 out["live_heartbeat_delta_s"]=round(delta,2)
 out["first_check_utc"]=utc(c["coobserve_r6_check_utc"]).isoformat()
 out["second_check_utc"]=utc(second["coobserve_r6_check_utc"]).isoformat()
 out["source_age_seconds_at_check"]=second["coobserve_r6_source_age_seconds"]
 out["evidence_sha256"]={"restart_receipt":h(receipts[0]),"previous_ack":h(oldack),
     "new_receiver_ack":h(newack),"R6_upstream":h(R6/"RECEIVER_ACK_R6.json"),
     "Start_R7":h(D/"Start-CoDesktopR5_R7.ps1"),
     "AutoWake_helper":h(D/"CoAutoObserveR7.ps1")}
 out["lifecycle_evidence"]={"clean_restarted_receiver":"PICKED_UP__LIVE_NATIVE_R7",
   "offhost_failover":"NOT_TESTED","cold_reboot_recovery":"NOT_TESTED"}
 out["ux_summary"]="One native local R7 front observed; user comprehension and satisfaction not tested."
except Exception as ex:
 out["error"]=type(ex).__name__+":"+str(ex)[:200]
raw=(json.dumps(out,indent=2,sort_keys=True)+"\n").encode()
path=D/("IndependentRestartQA_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with path.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":out["state"],"new_pid":out.get("new_owner_pid"),
 "heartbeat_s":out.get("live_heartbeat_delta_s"),"receipt":str(path),
 "sha256":sha256(raw).hexdigest(),"error":out.get("error")}))
if out["state"].startswith("HOLD"):sys.exit(2)
