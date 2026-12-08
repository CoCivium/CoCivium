#!/usr/bin/env python3
"""Freeze a bounded immutable observation of rolling status in CoTray candidate custody.
No writes into source folders; create-new only. Rolling latest file != historical snapshot.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,os,hashlib,uuid,sys
ROOT=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoSingleTray_StatusTruth_R1_20261130")
INPUTS={
"r7_status":Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\renderer_status.json"),
"guardian_recovery":Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\guardian_r7_task_status.json"),
"guardian_tasks":Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianTray_R0_20261114\status_snapshot_R0.json"),
"session_head":Path(r"D:\CoCivium\CoFarm\CoDesktop\CoSessionContinuity_20261130_R0\HEAD.json")}
NONCLAIMS=["ROLLING_SOURCE_HASH_NE_FUTURE_SOURCE_HASH","SNAPSHOT_LOCAL_SAME_HOST_NE_OFFHOST",
"LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
"NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF","NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
"HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY"]
def dig(b):return hashlib.sha256(b).hexdigest()
def write_new(p,b):
 with p.open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
dest=ROOT/"samples"/(stamp+"_"+uuid.uuid4().hex[:8])
dest.mkdir(parents=True)
records={};parsed={};errs=[]
for k,p in INPUTS.items():
 try:
  b=p.read_bytes();parsed[k]=json.loads(b)
  f=dest/(k+".json")
  write_new(f,b)
  records[k]={"source":str(p),"frozen_file":str(f),"sha256":dig(b),"bytes":len(b),
              "lifecycle":"VERIFIED_LOCAL_COPY_AT_SAMPLE_TIME","rolling_origin":True}
 except Exception as e:errs.append(k+"_"+type(e).__name__)
x=parsed.get("r7_status",{});g=parsed.get("guardian_recovery",{});t=parsed.get("guardian_tasks",{})
if x.get("schema")!="CoCivium.CoDesktop.RendererObservation.v1" or x.get("pid")!=59440:errs.append("R7_IDENTITY")
if g.get("state")!="PASS_COMBINED_EXISTING_GUARDIAN_AND_R7":errs.append("GUARDIAN_NOT_PASS")
if t.get("schema")!="CoGuardianStatusR0":errs.append("TASK_SOURCE_SCHEMA")
r={"schema":"CoCivium.CoSingleTray.RollingSourceFrozenSample.R1",
   "created_utc":datetime.now(timezone.utc).isoformat(),
   "state":"PASS_IMMUTABLE_SAMPLE_OF_FOUR_ROLLING_OBJECTS" if not errs else "HOLD_FROZEN_SAMPLE",
   "record_count":len(records),"records":records,"errors":errs,
   "captured_native_pid":x.get("pid"),"guardian_state":g.get("state"),
   "current_cotime_ack":x.get("receiver_ack"),
   "prior_custody_receipt":"TRAY_OWNER_CUSTODY_20261130T161615989305Z.json",
   "readproof_expected":"SEPARATE_LOCAL_PROCESS_NOT_YET_ACKED",
   "native_process_mutated":False,"scheduled_task_mutated":False,
   "new_notify_icon":False,"external_sends":0,"nonclaims":NONCLAIMS}
content=(json.dumps(r,sort_keys=True,indent=2)+"\n").encode()
write_new(dest/"CAPTURE_RECEIPT.json",content)
print(json.dumps({"state":r["state"],"sample_root":str(dest),"sha256":dig(content),
   "source_count":len(records),"errors":errs}))
if errs:sys.exit(2)
