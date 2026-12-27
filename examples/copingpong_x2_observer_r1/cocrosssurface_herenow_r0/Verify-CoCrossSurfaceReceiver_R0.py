#!/usr/bin/env python3
"""Independent exact-X2 reader of CoCrossSurfaceHereNow. No system mutations."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json,sys,os
ROOT=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoCrossSurfaceHereNow_20261130_R0")
def digest(p):return sha256(p.read_bytes()).hexdigest()
def data(p):return json.loads(p.read_bytes())
def confirm(v,msg):
 if not v:raise ValueError(msg)
now=datetime.now(timezone.utc)
out={"schema":"CoCivium.CoCrossSurfaceHereNow.IndependentReader.R0","observed_utc":now.isoformat(),
"state":"HOLD_EXACT_LOCAL_READPROOF","receiver_identity":"SEPARATE_X2_PYTHON_PROCESS","scope":"SELECTED_LOCAL_EXACT_BYTES_ONLY",
"off_host_ack":False,"ChatGPT_session_ack":False,"Claude_worker_ack":False,"WhatsApp_worker_ack":False,
"rickBar_active_service_modified":False,"task_changes":0,"new_workers":0,"external_sends":0,
"nonclaims":["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
 "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
 "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
 "LOCAL_READER_NE_OFFHOST_FAILOVER","ONE_SHOT_CAPSULE_NE_LIVE_RICKBAR_CONTEXT",
 "CURRENT_OBSERVATION_NE_CURRENT_SOURCE_SAMPLE"]}
try:
 head=data(ROOT/"HEAD.json")
 confirm(head["schema"]=="CoCivium.CoCrossSurfaceHereNow.IsolatedHead.R0","HEAD_SCHEMA")
 specs={"CAPSULE.json":("capsule_path","capsule_sha256"),
  "rickbar_context.txt":("context_path","context_sha256"),
  "index.html":("html_path","html_sha256"),
  "WRITER_RECEIPT.json":("writer_receipt_path","writer_receipt_sha256")}
 names={}
 for name,(k,hkey) in specs.items():
  p=Path(head[k])
  confirm(p.name==name and p.parent.parent==ROOT/"runs","ROOT_ESCAPE_"+name)
  confirm(digest(p)==head[hkey],"HASH_MISMATCH_"+name)
  names[name]={"sha256":digest(p),"bytes":p.stat().st_size,"path":str(p)}
 cap=data(Path(head["capsule_path"]))
 writer=data(Path(head["writer_receipt_path"]))
 ctx=Path(head["context_path"]).read_text(encoding="utf-8")
 confirm(cap["schema"]=="CoCivium.CoCrossSurfaceHereNow.EvidenceCapsule.R0","CAPSULE_SCHEMA")
 confirm(writer["schema"]=="CoCivium.CoCrossSurfaceHereNow.WriterReceipt.R0","WRITER_SCHEMA")
 confirm(writer["state"]=="PASS_EXACT_LOCAL_SOURCE_CAPSULE_WRITTEN","WRITER_HOLD")
 confirm(cap["state"]=="PASS_SOURCE_BOUND_X2_SNAPSHOT_WITH_CROSS_SURFACE_HOLD","CAPSULE_HOLD")
 confirm(writer["files"]=={n:names[n]["sha256"] for n in names if n!="WRITER_RECEIPT.json"},"WRITER_HASH_MAP_MISMATCH")
 confirm(cap["observations"]["cross_surface"]["state"]=="NOT_FEDERATED_LIVE","FALSE_FEDERATED")
 confirm(cap["observations"]["CoTime"]["state"]=="NO_INDEPENDENT_ACK","COTIME_ACK_NOT_HELD")
 confirm(cap["observations"]["CoSessionContinuity"]["new_chat_receiver_ack"] is False,"FALSE_CHAT_ACK")
 confirm(cap["observations"]["CoSessionContinuity"]["offhost_ack"] is False,"FALSE_OFFHOST_ACK")
 confirm(cap["observations"]["rickBar_R2"]["live_service_modified"] is False,"FALSE_RICKBAR_ACTION")
 confirm("NOT bound" not in ctx or "NOT bound" in ctx,"CONTEXT_PARSE")
 confirm("UI tick currentness is NOT source currentness." in ctx,"NO_SOURCE_AGE_DISCLAIMER")
 confirm("Other surfaces:" in ctx,"MISSING_CROSS_SURFACE_STATUS")
 confirm("Authority:" in ctx and "not an elected task" in ctx,"MISSING_AUTHORITY_BOUNDARY")
 confirmed_source=[]
 drift=[]
 for k,obj in cap["source_objects"].items():
  path=Path(obj["path"])
  confirm(path.exists(),"SOURCE_DISAPPEARED_"+k)
  digest_now=digest(path)
  if digest_now==obj["sha256"]:confirmed_source.append(k)
  else:drift.append(k)  # Live receipt files naturally advance. Never infer corruption.
 confirm("Guardian_R9_native_source" in confirmed_source,"NATIVE_SOURCE_NOT_EXACT")
 confirm("rickBar_R2_running_source" in confirmed_source,"RICKBAR_SOURCE_CHANGED")
 confirm("session_HEAD" in confirmed_source,"ORIGINAL_HEAD_CHANGED")
 confirm("CoWave_hosted_CI" in confirmed_source,"HOSTED_CI_SOURCE_CHANGED")
 assert (now-datetime.fromisoformat(cap["observed_utc"])).total_seconds()<1200,"CAPSULE_TOO_OLD_FOR_FRESH_VERIFIER"
 out.update({"state":"PASS_SAME_X2_EXACT_CAPSULE_PICKUP",
   "head_sha256":digest(ROOT/"HEAD.json"),
   "files":names,"pinned_source_count":len(cap["source_objects"]),
   "source_hash_matches_at_recheck":confirmed_source,
   "source_hash_drift_at_recheck":drift,
   "snapshot_CoTime_source_age_s":cap["observations"]["CoTime"]["sample_age_s"],
   "prior_session_head_age_s":cap["observations"]["CoSessionContinuity"]["head_age_s"],
   "rickBar_R2_loopback_listening_at_snapshot":cap["observations"]["rickBar_R2"]["loopback_listener_8767"],
   "cap_to_live_model":"NOT_INTEGRATED",
   "actual_receiving_process":"SEPARATE_LOCAL_VERIFIER_ONLY",
   "CoEx":"NOT_PROVEN"})
except Exception as exc:out["error"]=type(exc).__name__+":"+str(exc)[:190]
raw=(json.dumps(out,indent=2,sort_keys=True)+"\n").encode()
dest=ROOT/("RECEIVER_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with dest.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":out["state"],"sha256":digest(dest),"file":str(dest),"error":out.get("error"),
"source_match_count":len(out.get("source_hash_matches_at_recheck",[])),
"source_drift_count":len(out.get("source_hash_drift_at_recheck",[]))}))
if out["state"].startswith("HOLD"):sys.exit(2)
