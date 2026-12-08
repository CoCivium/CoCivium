from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json,subprocess,os,sys
d=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoSingleTray_R9Composition_20261130_R0")
menu=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoSingleTray_MenuAdapter_R0_20261130\Test-CoTrayMenuAdapter_R1.ps1")
build=d/"BUILD_R9_MENU_R0.json"
host=d/"Start-CoDesktopR5_R9_PlusCoTrayR1.ps1"
def H(p):return sha256(p.read_bytes()).hexdigest()
record={"schema":"CoCivium.CoSingleTray.R9MenuComposition.IndependentQA.R0",
"observed_utc":datetime.now(timezone.utc).isoformat(),
"state":"HOLD_R9_MENU_REBASE_QA","reader":"SEPARATE_X2_PYTHON_PROCESS",
"live_r7_modified":False,"native_r9_started":False,
"guardian_modified":False,"new_schedulers":0,"external_sends":0,
"human_consent":"NOT_VERIFIED","R8_exit_intent":"NOT_COMPOSED",
"nonclaims":["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
"NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
"NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
"HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
"TESTED_SOURCE_NE_ELECTED_R9_NATIVE_HOST","R9_WORKPAD_QA_NE_REAL_CONSENT"]}
try:
 m=json.loads(build.read_bytes())
 assert m["state"]=="PASS_PINNED_R9_MENU_COMPOSITION_NOT_ELECTED"
 assert H(host)==m["derived_menu_R9_sha256"]
 assert H(d/"CoTrayToolsAdapter_R1.ps1")==m["adapter_sha256"]
 def run(args):
  x=subprocess.run(["pwsh","-NoLogo","-NoProfile","-STA","-NonInteractive","-File"]+args,
   text=True,capture_output=True,timeout=25)
  if x.returncode!=0:raise RuntimeError("CHILD_FAILED_"+str(x.returncode)+":"+x.stderr[:160])
  return x.stdout
 val=run([str(host),"-ValidateOnly"])
 assert "SOURCE_LOAD_OK" in val
 native=json.loads(run([str(host),"-WorkPadTestOnly"]))
 assert native["passed"]==native["count"]==15 and native["live_bar_mutated"] is False
 menu_output=json.loads(run([str(menu)]))
 assert menu_output["state"]=="PASS_R1_MENU_ADAPTER_NATIVE_ISOLATED"
 assert menu_output["passed"]==menu_output["total"]==19
 r7=json.loads(Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\renderer_status.json").read_bytes())
 guardian=json.loads(Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\guardian_r7_task_status.json").read_bytes())
 assert r7["pid"]==59440 and r7["bar_visible"] and r7["receiver_ack"]=="NOT_ESTABLISHED"
 assert guardian["state"]=="PASS_COMBINED_EXISTING_GUARDIAN_AND_R7"
 assert (datetime.now(timezone.utc)-datetime.fromisoformat(r7["observed_at"])).total_seconds()<95
 fence=json.loads(Path(r"D:\CoCivium\CoFarm\CoDesktop\CoBarR9_OneOwnerHostCandidate_20261130_R0\R2_FinalCommitFence_20261130\RELEASE_FENCE_R2.json").read_bytes())
 assert fence["state"]=="HOLD_NO_LIVE_CUTOVER"
 assert fence["checks"]["guardian_version_lease_for_r9"] is False
 assert fence["checks"]["rollback_transaction_prepared"] is False
 assert fence["checks"]["user_explicit_cutover_permission"] is False
 record.update({"state":"PASS_R9_MENU_SOURCE_COMPOSED_WITH_CUTOVER_HELD",
 "composed_host_sha256":H(host),"build_receipt_sha256":H(build),
 "source_load":"SOURCE_LOAD_OK","native_workpad":{"passed":15,"total":15},
 "menu_adapter":{"passed":19,"total":19},
 "live_R7_pid":59440,"R9_release_fence":"HOLD_NO_LIVE_CUTOVER",
 "R9_unresolved":["GUARDIAN_R9_LEASE","TRANSACTIONAL_ROLLBACK",
 "EXPLICIT_CUTOVER_PERMISSION","BRIEF_IDLE"],"user_intent_not_substituted":True,
 "CoTime_ack":"NOT_ESTABLISHED","CoEx":"NOT_PROVEN"})
except Exception as e:record["error"]=type(e).__name__+":"+str(e)[:250]
rb=(json.dumps(record,indent=2,sort_keys=True)+"\n").encode()
path=d/("R9_MENU_READPROOF_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with path.open("xb") as f:f.write(rb);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":record["state"],"sha256":H(path),"file":str(path),
"error":record.get("error")}))
if record["state"].startswith("HOLD"):sys.exit(2)
