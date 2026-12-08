#!/usr/bin/env python3
"""Independent exact-object reader, immutable source vs rolling sample distinction."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import importlib.util, json, struct, os,sys
D=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoSingleTray_StatusTruth_R1_20261130")
C=D/"receipts"/"TRAY_OWNER_CUSTODY_20261130T161615989305Z.json"
Q=D/"STATUS_MODEL_QA_20261130T161352368143Z.json"
S=D/"runs"/"snapshot_20261130T161332202560Z.json"
H=D/"runs"/"preview_20261130T161332202560Z.html"
P=D/"runs"/"preview_1440.png"
M=D/"runs"/"preview_390.png"
SAMPLE=D/"samples"/"20261130T161700655947Z_286e4e51"/"CAPTURE_RECEIPT.json"
def sha(p):return sha256(p.read_bytes()).hexdigest()
def j(p):return json.loads(p.read_bytes())
def need(v,n):
 if not v:raise ValueError(n)
proof={"schema":"CoCivium.CoSingleTray.R1.LocalIndependentReceiver.R4",
"observed_utc":datetime.now(timezone.utc).isoformat(),"state":"HOLD_RECEIVER_VERIFICATION",
"new_tasks":0,"new_icons":0,"live_sources_untouched":True,"hosted_ack":False,
"failure_history_retained":"TRAY_R1_INDEPENDENT_20261130T161638069903Z.json",
"nonclaims":["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
 "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE","HASHING_IS_NOT_SEMANTIC_INGESTION",
 "DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY","SAME_HOST_READPROOF_NE_OFFHOST_FAILOVER",
 "RUNNING_TASK_NE_SUCCESS","DISABLED_TASK_NE_VERIFIED_FAILURE",
 "SOURCE_HTML_PREVIEW_NE_NATIVE_TRAY_DEPLOYMENT"]}
try:
 c,q,s,cap=j(C),j(Q),j(S),j(SAMPLE)
 need(c["state"]=="PASS_EXACT_THREE_OWNER_LOCAL_CENSUS","CUSTODY_HOLD")
 need(q["passed"]==q["total"]==25,"MODEL_QA_NOT_PASS")
 need(s["state"]=="PASS_READ_ONLY_CLASSIFICATION" and s["level"]=="AMBER","WRONG_STATUS")
 need(s["scheduler"]["counts"]=={"ready":6,"running":1,"disabled_unverified":1,"unrecognized":0},"COUNTS_NOT_EXPECTED")
 need([v["pid"] for v in c["objects"]]==[59440,39044,22232],"OWNERS_NOT_EXACT")
 need(cap["state"]=="PASS_IMMUTABLE_SAMPLE_OF_FOUR_ROLLING_OBJECTS" and cap["record_count"]==4,"FROZEN_CAPTURE_NOT_PASS")
 for name,row in cap["records"].items():
  p=Path(row["frozen_file"])
  need(sha(p)==row["sha256"] and len(p.read_bytes())==row["bytes"],"FROZEN_BYTES_"+name)
  need(j(p).get("schema"),"FROZEN_SCHEMA_"+name)
 immutable=["CoBar_R7","CoGuardian_tray_R0","CoCiviumExe_CoCrystalMorph_legacy_helper",
            "historic_singletray_source","R1_status_source","R1_QA"]
 for name in immutable:
  item=c["hashes"][name]
  need(sha(Path(item["path"]))==item["sha256"],"IMMUTABLE_SOURCE_DRIFT_"+name)
 guardian=Path(c["hashes"]["CoGuardian_tray_R0"]["path"]).read_text()
 need("_.state -ne 'Ready'" in guardian,"LEGACY_FALLACY_SOURCE")
 legacy=Path(c["hashes"]["CoCiviumExe_CoCrystalMorph_legacy_helper"]["path"]).read_text()
 need("CoCrystalMorph placeholders" in legacy and "LAB_GRADE_VISIBLE_BLOOM_TRAY_HELPER" in legacy,"LEGACY_HELPER_SCOPE")
 need("NOT_ESTABLISHED" in H.read_text() and "no new tray owner" in H.read_text(),"HTML_NONCLAIMS")
 for path,dimensions in [(P,(1440,900)),(M,(1560,3376))]:
  b=path.read_bytes()
  need(b[:8]==b"\x89PNG\r\n\x1a\n" and struct.unpack(">II",b[16:24])==dimensions,"SCREENSHOT_"+path.name)
 frozen=j(Path(cap["records"]["r7_status"]["frozen_file"]))
 need(frozen["pid"]==59440 and frozen["receiver_ack"]=="NOT_ESTABLISHED","R7_CAPTURE_BOUNDARY")
 spec=importlib.util.spec_from_file_location("status_model",D/"CoSingleTray_StatusTruth_R1.py")
 module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 live={k:j(Path(v)) for k,v in module.DEFAULT.items() if k in ("r7","guardian","tasks")}
 current=module.evaluate(live["r7"],live["guardian"],live["tasks"])
 need(current["state"]=="PASS_READ_ONLY_CLASSIFICATION","LIVE_SOURCE_NOT_CURRENT")
 proof.update(state="PASS_FROZEN_ROLLING_SOURCE_AND_IMMUTABLE_READPROOF",
   source_manifest_sha256=sha(C),synthetic_test_sha256=sha(Q),frozen_sample_receipt_sha256=sha(SAMPLE),
   preview_html_sha256=sha(H),desktop_png_sha256=sha(P),probe_png_sha256=sha(M),
   immutable_sources_checked=len(immutable),rolling_samples_verified=4,
   current_native_pid=live["r7"]["pid"],current_guardian="PASS_RECOVERY_CHECK",
   live_level=current["level"],
   receiver_state="PICKED_UP_BY_SEPARATE_LOCAL_X2_PROCESS_ONLY")
except Exception as ex:proof["error"]=type(ex).__name__+":"+str(ex)[:180]
raw=(json.dumps(proof,sort_keys=True,indent=2)+"\n").encode()
p=D/"receipts"/("TRAY_R1_READPROOF_R4_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with p.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":proof["state"],"sha256":sha(p),"file":str(p),
  "immutable_checked":proof.get("immutable_sources_checked"),"rolling_samples":proof.get("rolling_samples_verified"),"error":proof.get("error")}))
if proof["state"].startswith("HOLD"):sys.exit(2)
