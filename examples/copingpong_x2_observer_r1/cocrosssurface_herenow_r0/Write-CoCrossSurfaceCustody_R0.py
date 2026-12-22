#!/usr/bin/env python3
"""Selected typed custody for CoCrossSurfaceHereNow R0.
Hashing is not semantic ingestion. No live service, scheduler, or HEAD overwrite.
"""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import collections,json,os
R=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoCrossSurfaceHereNow_20261130_R0")
HEAD=json.loads((R/"HEAD.json").read_bytes())
snapshot=Path(HEAD["capsule_path"]).parent
named={
 "capsule_writer":R/"Build-CoCrossSurfaceHereNow_R0.py",
 "capsule_local_receiver":R/"Verify-CoCrossSurfaceReceiver_R0.py",
 "rickbar_context_adapter":R/"rickbar_source_context_adapter_r0.py",
 "rickbar_adapter_QA":R/"Test-RickBarSourceContext_R0.py",
 "local_model_test":R/"Test-RickBarLocalEvidenceTurn_R0.py",
 "deterministic_formatter":R/"rickbar_verified_status_answer_r0.py",
 "deterministic_QA":R/"Test-CoCrossSurfaceDeterministic_R0.py",
 "new_separate_HEAD":R/"HEAD.json",
 "CAPSULE":snapshot/"CAPSULE.json",
 "context_text":snapshot/"rickbar_context.txt",
 "local_status_HTML":snapshot/"index.html",
 "writer_receipt":snapshot/"WRITER_RECEIPT.json",
 "independent_receiver":R/"RECEIVER_20261130T172823041755Z.json",
 "adapter_QA_receipt":R/"ADAPTER_QA_20261130T172909111311Z.json",
 "local_model_receipt":R/"LOCAL_MODEL_TURN_RECEIPT_20261130T172956407578Z.json",
 "model_visible_text_private":R/"LOCAL_MODEL_ANSWER_R0.txt",
 "status_QA_receipt":R/"STATUS_ANSWER_QA_20261130T173103813700Z.json"}
def h(p):return sha256(p.read_bytes()).hexdigest()
D={k:{"sha256":h(p),"bytes":p.stat().st_size,
 "path":str(p),"content_class":(
 "SUBSTANTIVE_TEXT_CANDIDATE" if p.suffix in (".py",".html",".txt") else "TRANSIENT_CONTROL_FILE"),
 "semantic_reviewed": k in ("CAPSULE","context_text","local_model_receipt","model_visible_text_private","status_QA_receipt")}
 for k,p in named.items()}
def J(k):return json.loads(named[k].read_bytes())
cap=J("CAPSULE");recv=J("independent_receiver");qa=J("adapter_QA_receipt")
turn=J("local_model_receipt");st=J("status_QA_receipt")
assert cap["state"]=="PASS_SOURCE_BOUND_X2_SNAPSHOT_WITH_CROSS_SURFACE_HOLD"
assert recv["state"]=="PASS_SAME_X2_EXACT_CAPSULE_PICKUP"
assert qa["passed"]==qa["total"]==14
assert st["passed"]==st["total"]==17
assert turn["state"]=="PASS_LOCAL_MODEL_GOT_SOURCE_BOUND_PROMPT__OUTPUT_UNVERIFIED"
assert st["model_ux_state"]=="HOLD_ANALYSIS_LEAK_AND_INCOMPLETE_VISIBLE_OUTPUT"
dup=collections.defaultdict(list)
for k,v in D.items():dup[v["sha256"]].append(k)
relnon=["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE","NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE","HASHING_IS_NOT_SEMANTIC_INGESTION",
 "DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY","LOCAL_MODEL_PROMPT_UPTAKE_NE_USER_ACCEPTED_OUTPUT",
 "SAME_X2_RECEIVER_NE_CLAUDE_WHATSAPP_CHATGPT_RECEIVER",
 "ONE_SHOT_STATUS_HTML_NE_NATIVE_COBAR_INTEGRATED",
 "SOURCE_CURRENTNESS_EXPIRES_AFTER_CAPTURE"]
def obj(k,owner,receiver,proof,action):
 v=D[k]
 return {"Identity":k,"Provenance":"Bound X2 source observation on 2026-11-30",
 "ContentHash":v["sha256"],"LifecycleState":"VERIFIED_LOCAL" if k!="independent_receiver" else "VERIFIED_LOCAL_RECEIVER_READPROOF",
 "Authority":"READ_ONLY_SOURCE_ARTIFACT","Owner":owner,"Receiver":receiver,
 "Dependencies":["CoCivium X2 selected evidence","one elected Guardian R7 owner"],
 "CollisionDomain":"RickBar context / CoDesktop owner / Cross-provider receiver",
 "DuplicateOf":None,"Supersedes":None,"VisibleSurface":"LOCAL_STATIC_HTML_ONLY",
 "ProofGate":proof,"NextDeed":action,
 "RetirementCondition":"A versioned integrated receiver supersedes this dated snapshot with exact readproof"}
manifest={
 "schema":"CoCivium.CoCrossSurfaceHereNow.TypedCustody.R0",
 "observed_utc":datetime.now(timezone.utc).isoformat(),
 "state":"PASS_BOUNDED_CUSTODY_WITH_MODEL_UX_AND_CROSS_VENDOR_HOLD",
 "coverage":{"roots":[str(R)],"selected_items":list(D),"count":len(D),
   "original_session_HEAD_overwritten":False,"all_CoFarm_and_CoStead_scanned":False,
   "screenshots_semantically_reviewed_by_author":"YES_VISUAL_ONLY_NOT_DURABLY_COPIED",
   "private_model_answer_not_for_public_review":True},
 "objects":[obj("CAPSULE","X2 CoFarm","separate X2 Python reader",
    "No hosted/vendor ACK","Bind tested adapter to one authorized local rickBar R2 service version"),
 obj("independent_receiver","X2 verification process","same host only",
    "No off-host failure-domain independence","Require actual hosted/sandbox receiver exact bytes and accept receipt"),
 obj("rickbar_context_adapter","X2 candidate","QA process",
    "Not connected to live service","Compose candidate source with current R2 no-clobber and verify one fenced conversation turn"),
 obj("deterministic_formatter","X2 candidate","17-case deterministic QA",
    "Not connected to live rickBar HTTP API","Make source-status route deterministic, without model improvisation")],
 "hashes":D,
 "duplicates":{"same_hash_candidates":[v for v in dup.values() if len(v)>1],
   "new_live_workers":0,"new_windows_tasks":0,"new_tray_icons":0,"original_HEAD_changed":False},
 "graph_validation":{
  "R7_Guardian_native_owner_to_capsule":"PASS_BOUNDED_SOURCE_READ",
  "old_SessionContinuity_HEAD_to_capsule":"EXACT_SHA_OLD_HEAD_AT_1603Z__FRESHNESS_STALE",
  "CoTime_to_current_ui":"SAMPLE_224_9_SECONDS_OLD_AT_SNAPSHOT__RECEIVER_UNACKED",
  "CoSessionRoom_R3_to_cross_vendor":"ONE_SHOT_TWO_LOCAL_WORKERS_NO_LIVE_ADOPTION",
  "GitHub_hosted_CoWave_to_CoStead":"HOSTED_CI_SOURCE_REVIEW_ONLY",
  "CoCrossSurface_capsule_to_independent_local_reader":"PASS_EXACT_BYTE_PICKUP",
  "CoCrossSurface_adapter_to_guarded_QA":"14_OF_14_PASS",
  "CoCrossSurface_to_local_Ollama_prompt":"ONE_LOCAL_QWEN3_4B_TURN_RECEIVED_CONTEXT",
  "Local_Qwen3_answer_to_user_acceptance":"HOLD_ANALYSIS_LEAK_INCOMPLETE",
  "Deterministic_X2_status_format":"17_OF_17_PASS",
  "Deterministic_X2_status_to_running_rickBar":"NOT_CONNECTED",
  "CoTime_source_to_independent_ACK":"NOT_ESTABLISHED",
  "Claude_WhatsApp_to_authenticated_CoVIA_receiver":"NOT_ESTABLISHED"},
 "missing_relations":[
  {"from":"Source-bound evidence capsule","to":"rickBar R2 live turn","state":"NOT_INTEGRATED"},
  {"from":"One-shot CoSession continuity packet","to":"new hosted ChatGPT session","state":"NOT_ACKED"},
  {"from":"Claude Code screen","to":"machine-generated exact-source receiver","state":"NOT_CONFIRMED"},
  {"from":"WhatsApp CoBot screen","to":"authenticated CoVIA work sink","state":"NOT_CONFIRMED"},
  {"from":"CoTime local source","to":"CoTime receiving runtime","state":"NOT_ACKED"},
  {"from":"Local model prompt","to":"acceptable user answer","state":"HOLD_ANALYSIS_LEAK_AND_INCOMPLETE"}],
 "content_classes":{kind:sum(v["content_class"]==kind for v in D.values()) for kind in
   ("SUBSTANTIVE_TEXT_CANDIDATE","SUBSTANTIVE_BINARY_CANDIDATE","IMAGE_EVIDENCE_CANDIDATE",
    "TRANSIENT_CONTROL_FILE","UPLOAD_SIDECAR")},
 "semantic_coverage":{"directly_reviewed":[k for k,v in D.items() if v["semantic_reviewed"]],
 "not_reviewed":"Other local file bytes hashed and programmatic state verified but not full semantic reading",
 "screenshot_detail":"Observed four visible interfaces only; screen pixels are not an authenticated receiver ACK",
 "original_head":"Versioned original 16:03 checkpoint retained; no alias overwrite"},
 "claim_evidence_audit":[
  {"Claim":"rickBar is a current CoCivium state assistant",
   "ExactObject":"C:\\Users\\Owner\\CoCivium\\Sessions\\rickbar_web\\rickbar_local_web_r2.py",
   "Evidence":"Model preamble includes X2 identity and clock, not CoFarm source",
   "VerifiedState":"NOT_BOUND_LIVE","Contradiction":"Source-only adapter newly qualified; running process unchanged",
   "Downgrade":"CURRENTNESS_UNGROUNDED_IN_LIVE_RICKBAR",
   "NextProof":"One authorized live R2 successor turn with exact prompt/receiver receipt"},
  {"Claim":"Qwen gave an acceptable answer to X2 currentness",
   "ExactObject":"LOCAL_MODEL_ANSWER_R0.txt",
   "Evidence":"Model got source-bound prompt and mentioned R7, CoTime, no federation",
   "VerifiedState":"TRANSPORT_PASS",
   "Contradiction":"Visible generation leaked reasoning and ended before final user answer",
   "Downgrade":"MODEL_UX_HOLD_NOT_ACCEPTED",
   "NextProof":"Prefer deterministic source-backed formatter or independent user-visible response QA"},
  {"Claim":"Cross-vendor live federation is running",
   "ExactObject":"CoSessionRoom_R3_PreRelay_20261130/R3_RECEIPT.json",
   "Evidence":"Two separate X2 processes historical one-shot only; GitHub CI reviewed source",
   "VerifiedState":"NOT_PROVEN",
   "Contradiction":"No live Claude, WhatsApp, ChatGPT session pickup ACK",
   "Downgrade":"SOURCE_AND_LOCAL_WORKER_PROOFS_ONLY",
   "NextProof":"Receiver-origin exact ACK via an elected authenticated connector/worker"}],
 "lifecycle_evidence":{"selected_source":"VERIFIED_LOCAL",
  "one_shot_capsule":"LANDED_ISOLATED_COFARM_WITH_WRITER_RECEIPT",
  "reader":"PICKED_UP_BY_SEPARATE_SAME_X2_PROCESS",
  "r2_context":"SOURCE_CANDIDATE_ONLY",
  "local_model":"ONE_LOCAL_TEST_PROMPT_SEEN_OUTPUT_UNACCEPTED",
  "deterministic_status":"SOURCE_TESTED_NOT_LIVE",
  "CoEx":"NOT_PROVEN","public_release":"NOT_PROVEN","human_UX":"UX_ACCEPTANCE_UNPROVEN"},
 "eligible_next_transitions":[
   "Recheck fresh X2 source snapshots at moment of action; never use aged sample as live",
   "Integrate a source-bound status endpoint with one fenced local rickBar R2 successor, versioned and reversible",
   "Prove one real rickBar turn or endpoint readback against exact capsule hash",
   "Seek explicit authenticated cross-provider receiver ACK separately"],
 "blocked_transitions":[
   "Assume this ChatGPT/Claude/WhatsApp app has read CoFarm receipt",
   "Change existing R7 Guardian task, reboot or launch second CoBar",
   "Treat one-shot Qwen text as accepted model answer",
   "Publish raw local model output or private screen contents",
   "Auto-repeat stale source context indefinitely"],
 "ux_summary":{"CoHereNow":"R7 and Guardian local are healthy; all four visible conversation surfaces are not one verified federation",
   "Meaning":"Exact capsule picked up locally, rickBar adapter 14 QA and deterministic source-status formatter 17 QA; Qwen output UX held",
   "NextSafeAction":"Wire the source-bound deterministic status answer into a reversible rickBar R2 successor under one service owner",
   "Evidence":"X2 isolated HEAD, source hashes, separate reader and selected QA receipts",
   "state":"UX_ACCEPTANCE_UNPROVEN"},
 "nonclaims":relnon}
raw=(json.dumps(manifest,indent=2,sort_keys=True)+"\n").encode()
p=R/"CUSTODY_GRAPH_R0.json"
with p.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":manifest["state"],"selected":len(D),"semantic_reviewed":sum(v["semantic_reviewed"] for v in D.values()),"SHA256":h(p),"path":str(p)}))
