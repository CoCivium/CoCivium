#!/usr/bin/env python3
"""Independent X2 CoSessionContinuity receiver. No mutation of original sources."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import json,os,uuid,sys
ROOT=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoSessionContinuity_20261130_R0")
NONCLAIMS=["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
"NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
"NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
"HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
"LOCAL_READPROOF_NE_NEW_CHAT_OR_HOSTED_RECEIVER"]
def digest(p):return sha256(p.read_bytes()).hexdigest()
def check(test,name):
 if not test:raise ValueError(name)
def load(p):return json.loads(p.read_bytes())
def utc():return datetime.now(timezone.utc).isoformat()
proof={"schema":"CoCivium.CoSessionContinuity.LocalIndependentReceiverReadproof.R0",
 "observed_utc":utc(),"receiver_pid":os.getpid(),
 "state":"HOLD_RECEIVER_NOT_QUALIFIED",
 "receiver_identity":"SEPARATE_LOCAL_PYTHON_VERIFIER_ON_X2",
 "external_sends":0,"new_schedulers":0,"hosted_provider_receipt":False,
 "new_chat_session_receipt":False,"nonclaims":NONCLAIMS}
try:
 head=load(ROOT/"HEAD.json")
 check(head["schema"]=="CoCivium.CoSessionContinuity.LocalHead.R0","HEAD_SCHEMA")
 checkpoint=Path(head["checkpoint"])
 writer=Path(head["writer_receipt"])
 check(checkpoint.parent==ROOT/"snapshots" and writer.parent==ROOT/"snapshots","PATH_SCOPE")
 check(digest(checkpoint)==head["checkpoint_sha256"],"CHECKPOINT_DIGEST")
 check(digest(writer)==head["writer_receipt_sha256"],"WRITER_DIGEST")
 snap=load(checkpoint);w=load(writer)
 check(snap["schema"]=="CoCivium.CoSessionContinuity.BoundedX2Handoff.R0","CONTENT_SCHEMA")
 check(snap["state"]=="PASS_EXACT_BOUNDARY_READBACK","STATE_HOLD")
 check(w["checkpoint_sha256"]==head["checkpoint_sha256"] and
       w["checkpoint"]==str(checkpoint),"WRITER_CHECKPOINT_LINK")
 check(snap["proven"]["native_exact_one_owner"] and snap["proven"]["guardian_original_and_recovery_action_healthy"],"UNPROVEN_OWNER")
 check(snap["collision_domain"]["scheduled_tasks_added"]==0,"UNSUPPORTED_SCHEDULER")
 check(snap["proven"]["windows_reboot_recovery"]=="NOT_TESTED","REBOOT_CLAIM")
 check(snap["lifecycle_evidence"]["new_chat_session_receiver"]=="NOT_ACKED","FABRICATED_CHAT_PICKUP")
 check(len(snap["evidence"])==7 and all(v.get("sha256") for v in snap["evidence"].values()),"SOURCE_DIGEST_COVERAGE")
 check(snap["os_identity"]["native_owner_pids"]==[snap["proven"]["r7_owner_pid_at_observation"]],"FALSE_NATIVE_CENSUS")
 check("CoGuardianPlusR7_R6.vbs" in snap["os_identity"]["task_action"],"GUARDIAN_ACTION")
 check(snap["proven"]["r9_full_host"]=="STAGED_NOT_RUNTIME","R9_PREMATURE")
 check(snap["proven"]["session_room_r3"].endswith("NOT_RUNTIME"),"R3_PREMATURE")
 proof["state"]="PASS_INDEPENDENT_SAME_X2_HANDOFF_PICKUP"
 proof["checkpoint"]=str(checkpoint)
 proof["checkpoint_sha256"]=digest(checkpoint)
 proof["writer_receipt"]=str(writer)
 proof["writer_receipt_sha256"]=digest(writer)
 proof["source_objects"]=len(snap["evidence"])
 proof["native_owner_pid_at_checkpoint"]=snap["proven"]["r7_owner_pid_at_observation"]
 proof["lifecycle_evidence"]={"local_reader":"PICKED_UP_EXACT_CHECKPOINT_SHA256",
  "new_chat":"NOT_PROVEN","offhost":"NOT_PROVEN","CoEx":"NOT_PROVEN"}
except Exception as exc:
 proof["error"]=type(exc).__name__+":"+str(exc)[:240]
raw=(json.dumps(proof,sort_keys=True,indent=2)+"\n").encode()
dest=ROOT/"readproofs"
dest.mkdir(exist_ok=True)
p=dest/("LOCAL_READER_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+
    "_"+uuid.uuid4().hex[:8]+".json")
with p.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":proof["state"],"sha256":sha256(raw).hexdigest(),
  "readproof":str(p),"checkpoint_sha256":proof.get("checkpoint_sha256"),
  "error":proof.get("error")}))
if proof["state"].startswith("HOLD"):sys.exit(2)
