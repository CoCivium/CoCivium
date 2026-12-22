#!/usr/bin/env python3
"""CoCrossSurfaceHereNow R0: one-shot source-bound X2 currentness packet.

No hosted requests, no model requests, no active server edits, no task or UX effects.
The resulting capsule is *not* a receiver ACK or an active multi-provider transport.
"""
from __future__ import annotations
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json,subprocess,sys,os,html

ROOT=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoCrossSurfaceHereNow_20261130_R0")
DESKTOP=Path(r"D:\CoCivium\CoFarm\CoDesktop")
RICKBAR=Path(r"C:\Users\Owner\CoCivium\Sessions\rickbar_web\rickbar_local_web_r2.py")
FILES={
 "R7_observation":DESKTOP/r"20261130_CoBarR5_AutoObserve_R7\renderer_status.json",
 "Guardian_receiver":DESKTOP/r"CoGuardianR7Recovery_20261130_R0\guardian_r7_task_status.json",
 "session_HEAD":DESKTOP/r"CoSessionContinuity_20261130_R0\HEAD.json",
 "SessionRoom_R3":DESKTOP/r"CoSessionRoom_R3_PreRelay_20261130\R3_RECEIPT.json",
 "CoWave_hosted_CI":DESKTOP/r"CoWaveR2_HostedAck_20261130_R0\receiver_readproof_r0.json",
 "Guardian_R9_native_source":DESKTOP/r"CoGuardianR9NativeShadow_20261130_R0\Invoke-CoGuardianR9NativeShadow_R1.ps1",
 "Guardian_R9_local_receiver":DESKTOP/r"CoGuardianR9NativeShadow_20261130_R0\NATIVE_R9_READPROOF_R1_20261130T172044858475Z.json",
 "rickBar_R2_running_source":RICKBAR,
}
NON=[
"LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE","NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
"NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
"HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
"SAME_X2_WORKERS_NE_CROSS_VENDOR_FEDERATION",
"GITHUB_HOSTED_SOURCE_QA_NE_RICKBAR_COTIME_RECEIVER_ACK",
"RICKBAR_MODEL_TEXT_NE_VERIFIED_X2_STATUS",
"ONE_SHOT_SOURCE_CAPSULE_NE_CONTINUOUS_UI_INTEGRATION",
"SESSION_HEAD_STALE_NE_HEAD_INVALID",
]
def h(p:Path)->str:return sha256(p.read_bytes()).hexdigest()
def js(p:Path)->dict:return json.loads(p.read_bytes())
def ts(s):
 try:return datetime.fromisoformat(s.replace("Z","+00:00")).astimezone(timezone.utc)
 except (AttributeError,ValueError,TypeError):return None
def age(now,s):
 t=ts(s)
 return None if t is None else round((now-t).total_seconds(),1)
def stale(a,limit):return a is None or a < -20 or a > limit
def fail(msg):raise ValueError(msg)
def one_shot_os():
 ps=r"""$t=Get-ScheduledTask -TaskName 'CoGuardianTrayWatchdogR0' -ErrorAction Stop;$i=Get-ScheduledTaskInfo -TaskName 'CoGuardianTrayWatchdogR0' -ErrorAction Stop;$processes=@(Get-CimInstance Win32_Process -Filter "Name='python.exe' OR Name='pwsh.exe'" -ErrorAction Stop);$native=@($processes|Where-Object{$_.CommandLine -and $_.CommandLine -notmatch '\s-Command\s' -and $_.CommandLine -match '(?i)\s-File\s+[^\s]*Start-CoDesktopR5_R\d+.*\.ps1'}|Select-Object ProcessId,CommandLine);$r2=@($processes|Where-Object{$_.CommandLine -like '*rickbar_local_web_r2.py*'}|Select-Object ProcessId,CommandLine);$listening=@(Get-NetTCPConnection -State Listen -ErrorAction Stop|Where-Object{$_.LocalAddress -eq '127.0.0.1' -and $_.LocalPort -eq 8767});[pscustomobject]@{utc=[DateTimeOffset]::UtcNow.ToString('o');taskAction=@($t.Actions|ForEach-Object{$_.Execute+' '+$_.Arguments});taskTriggers=@($t.Triggers|ForEach-Object{$_.CimClass.CimClassName});taskPrincipal=$t.Principal.UserId;taskLastResult=$i.LastTaskResult;taskLastUtc=$i.LastRunTime.ToUniversalTime().ToString('o');native_pids=@($native|ForEach-Object{$_.ProcessId});r2_processes=@($r2|ForEach-Object{$_.ProcessId});rickbar_R2_8767_listeners=@($listening|ForEach-Object{$_.OwningProcess})}|ConvertTo-Json -Depth 5 -Compress"""
 z=subprocess.run(["pwsh","-NoLogo","-NoProfile","-NonInteractive","-Command",ps],
   text=True,capture_output=True,timeout=25)
 if z.returncode!=0:fail("OS_READ_FAILED:"+z.stderr[:140])
 return json.loads(z.stdout)
def selected(name,p):
 b=p.read_bytes()
 return {"identity":name,"path":str(p),"sha256":sha256(b).hexdigest(),"bytes":len(b),
 "content_class":"SUBSTANTIVE_TEXT_CANDIDATE" if p.suffix.lower() in (".py",".ps1") else "TRANSIENT_CONTROL_FILE",
 "lifecycle":"VERIFIED_LOCAL"}
def render(view):
 esc=html.escape
 cells=[]
 for k,v in view.items():
  label=k.replace("_"," ")
  cells.append('<section><strong>'+esc(label)+'</strong><p>'+esc(str(v))+'</p></section>')
 return """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>CoHereNow | bounded readback</title><style>
:root{color-scheme:dark;font:16px/1.5 Segoe UI,system-ui,sans-serif}*{box-sizing:border-box}
body{margin:0;background:#081b22;color:#e6f3f5}main{max-width:960px;margin:auto;padding:40px 20px}
h1{font-size:28px;color:#74e4df;margin:0 0 12px}header p{color:#b5c5d0}
article{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:12px}
section{border:1px solid #34616a;background:#122b34;padding:18px;border-radius:14px}
strong{color:#beafff}section p{margin:8px 0 0;overflow-wrap:anywhere}
aside{margin-top:28px;color:#d2c4ad;border-top:1px solid #476268;padding-top:18px}
</style></head><body><main><header><h1>CoHereNow | evidence, not inference</h1>
<p>One-shot X2 snapshot. Nothing on this page refreshes automatically. A fresh native owner and source readback is required before action.</p></header>
<article>"""+''.join(cells)+"""</article><aside>
Source-local snapshot only. Not CoEx, canon, hosted model ACK, native UI deployment, or unattended recovery.
Existing Guardian and CoBar have not been reconfigured by this artifact.</aside></main></body></html>"""
def main():
 now=datetime.now(timezone.utc)
 stamp=now.strftime("%Y%m%dT%H%M%S%fZ")
 out=ROOT/"runs"/stamp
 out.mkdir(parents=True,exist_ok=False)
 sources={k:selected(k,p) for k,p in FILES.items()}
 r7=js(FILES["R7_observation"]);guard=js(FILES["Guardian_receiver"])
 head=js(FILES["session_HEAD"]);local=js(FILES["SessionRoom_R3"])
 hosted=js(FILES["CoWave_hosted_CI"]);native=js(FILES["Guardian_R9_local_receiver"])
 osread=one_shot_os()
 # This is a readproof for current state, not a release token. Fail closed.
 r7age=age(now,r7.get("observed_at"));guardage=age(now,guard.get("observed_utc"))
 sampleage=age(now,r7.get("source_observed_at"));headage=age(now,head.get("updated_utc"))
 taskage=age(now,osread.get("taskLastUtc"))
 r7_ok=(r7.get("schema")=="CoCivium.CoDesktop.RendererObservation.v1"
    and r7.get("bar_visible") is True and r7.get("appbar_registered") is True
    and r7.get("orb_visible") is True and r7.get("pid") in osread.get("native_pids",[])
    and len(osread.get("native_pids",[]))==1 and not stale(r7age,110))
 guardian_ok=(guard.get("state")=="PASS_COMBINED_EXISTING_GUARDIAN_AND_R7"
   and osread.get("taskLastResult")==0 and not stale(taskage,190)
   and not stale(guardage,170)
   and len(osread.get("taskAction",[]))==1
   and "CoGuardianPlusR7_R6.vbs" in osread["taskAction"][0]
   and sorted(osread.get("taskTriggers",[]))==sorted(["MSFT_TaskTimeTrigger","MSFT_TaskLogonTrigger"]))
 # Parse original checkpoint target only; never write or supersede its HEAD.
 ck=Path(head["checkpoint"]);wr=Path(head["writer_receipt"])
 prior_source={
 "checkpoint":{"path":str(ck),"expected_sha256":head["checkpoint_sha256"],
    "observed_sha256":h(ck),"exact":h(ck)==head["checkpoint_sha256"]},
 "writer_receipt":{"path":str(wr),"expected_sha256":head["writer_receipt_sha256"],
    "observed_sha256":h(wr),"exact":h(wr)==head["writer_receipt_sha256"]},
 }
 rb2=RICKBAR.read_text(encoding="utf-8")
 identity_clock_only=("def preamble(model):" in rb2 and
   "running locally on X2" in rb2 and "CoCrossSurfaceHereNow" not in rb2)
 # Even if source is truthful, an LLM answer is never a receipt by itself.
 r2_pids=osread.get("r2_processes",[])
 local_r2_port=osread.get("rickbar_R2_8767_listeners",[])
 rickbar_running=bool(r2_pids and any(pid in r2_pids for pid in local_r2_port))
 captures={
 "observed_utc":now.isoformat(),
 "r7_native":{"state":"PASS_LOCAL_R7_HEALTHY" if r7_ok else "HOLD_R7_NOT_CURRENT",
   "pid":r7.get("pid"),"age_s":r7age,"brief_visible":r7.get("brief_visible")},
 "guardian":{"state":"PASS_EXISTING_R7_TASK" if guardian_ok else "HOLD_GUARDIAN_NOT_CURRENT",
   "last_task_result":osread.get("taskLastResult"),"age_s":taskage},
 "CoTime":{"state":"NO_INDEPENDENT_ACK" if r7.get("receiver_ack")=="NOT_ESTABLISHED" else "UNRECONCILED",
   "source_observed_at":r7.get("source_observed_at"),"sample_age_s":sampleage,
   "displayed_freshness_label":r7.get("source_freshness"),
   "source_recent_under_120s":not stale(sampleage,120)},
 "CoSessionContinuity":{"state":"SOURCE_HASH_EXACT_STALE_HEAD" if headage and headage>1200 and all(x["exact"] for x in prior_source.values()) else "SOURCE_VERIFY_OR_RECENCY_HOLD",
   "head_age_s":headage,"new_chat_receiver_ack":head.get("new_chat_session_receiver_ack"),
   "offhost_ack":head.get("offhost_ack"),"checkpoint_refs":prior_source},
 "rickBar_R2":{"loopback_listener_8767":rickbar_running,
  "process_ids":r2_pids,"default_model_context":"IDENTITY_AND_LOCAL_CLOCK_NOT_GROUNDED_COFARM_STATE" if identity_clock_only else "REVIEW_CONTEXT",
  "live_service_modified":False},
 "CoSessionRoom":{"state":"PASS_HISTORICAL_TWO_PROCESS_GUARD_ONLY" if local.get("state")=="PASS_REAL_TWO_PROCESS_PRE_MODEL_SOURCE_GATE" else "UNVERIFIED",
  "live_worker_adoption":local.get("actual_live_worker_adoption"),"hosted_requests":local.get("hosted_requests")},
 "CoWave_hostedCI":{"state":hosted.get("state"),"host_domain":hosted.get("receiver",{}).get("host_domain"),
  "source_only":hosted.get("workload_scope")=="SOURCE_TRUTH_CHECK_OF_HISTORICAL_PRIVATE_CANDIDATE",
  "native_NAS_ACK":hosted.get("native_nas_receiver_ack"),"cross_vendor_model_ack":hosted.get("cross_vendor_model_ack")},
 "Guardian_R9_shadow":{"state":"TESTED_NATIVE_SOURCE_NOT_ELECTED","local_readproof":native.get("state"),
   "running_R9_process":False if r7_ok else None,"live_R9_lease":"NOT_ISSUED"},
 "cross_surface":{"state":"NOT_FEDERATED_LIVE",
   "ChatGPT_to_new_session_ack":False,"Claude_to_shared_receiver_ack":"NOT_PROVEN",
   "WhatsApp_to_shared_receiver_ack":"NOT_PROVEN",
   "rickBar_to_CoFarm_receipt_ingestion":"NOT_PROVEN"},
 }
 source_hashes={k:x["sha256"] for k,x in sources.items()}
 capsule={
 "schema":"CoCivium.CoCrossSurfaceHereNow.EvidenceCapsule.R0",
 "observed_utc":now.isoformat(),
 "state":"PASS_SOURCE_BOUND_X2_SNAPSHOT_WITH_CROSS_SURFACE_HOLD" if r7_ok and guardian_ok and rickbar_running and all(x["exact"] for x in prior_source.values()) else "HOLD_SOURCE_OR_OWNER_CURRENTNESS",
 "coverage":{"roots":[str(DESKTOP),str(RICKBAR.parent)],"selected_sources":list(FILES),"source_count":len(sources),
   "full_machine_or_cofarm_history":False,"screenshots_included":False},
 "observations":captures,
 "source_objects":sources,
 "source_hashes":source_hashes,
 "claim_evidence_audit":[
  {"claim":"rickBar chat answers X2 CoCivium state","evidence":"R2 model preamble supplies clock and identity, no verified evidence packet","verified_state":"NOT_BOUND_TO_COFARM","next_proof":"Candidate source-bound read-only context adapter and actual turn receipt"},
  {"claim":"Cross-vendor agents coordinate automatically","evidence":"Historical local two-process guard and GitHub hosted source QA; no live multi-vendor receiver ACK","verified_state":"NOT_PROVEN","next_proof":"One hosted receiver must exact-ack selected capsule and produce accepted controlled action"},
  {"claim":"CoBar source is current","evidence":"Fresh R7 UI heartbeat and source_observed_at tracked separately","verified_state":"SEPARATE_CLOCKS","next_proof":"Bound source sample freshness to visible CoBar status"},
 ],
 "missing_relations":[
  {"from":"CoCrossSurfaceHereNow","to":"running rickBar model prompt","state":"NOT_CONNECTED"},
  {"from":"CoSessionContinuity stale HEAD","to":"new hosted ChatGPT session","state":"NOT_ACKED"},
  {"from":"CoSessionRoom R3","to":"live worker scheduler","state":"NOT_ADOPTED"},
  {"from":"CoWave CI runner","to":"CoStead native service receiver","state":"NOT_ACKED"},
  {"from":"WhatsApp/Claude screen","to":"authenticated CoVIA receiver","state":"NO_RECEIPT"}
 ],
 "lifecycle_evidence":{"selected_sources":"VERIFIED_LOCAL","capsule":"LOCAL_CANDIDATE_ONLY",
  "live_r7":"PASS_NATIVE_ONE_OWNER_AT_OBSERVATION" if r7_ok else "HOLD",
  "rickbar_ingestion":"NOT_INTEGRATED","cross_vendor":"NOT_ACKED",
  "Github_pr":"REVIEW_DRAFT_NOT_RELEASE","CoEx":"NOT_PROVEN"},
 "ux_summary":{"CoHereNow":"R7+Guardian live; rickBar local but unbound to verified machine state",
 "Meaning":"Time-only prompt and stale prior checkpoint help explain disconnected answers",
 "NextSafeAction":"Inject exact, recent capsule through a tested local rickBar source adapter, then prove one real turn consumes it",
 "Evidence":"Private X2 source SHA-256 and independent readproof","state":"UX_ACCEPTANCE_UNPROVEN"},
 "nonclaims":NON,
 "effects":{"new_scheduler":0,"new_native_bar":0,"active_server_mutated":False,"external_sends":0}
 }
 view={
 "Native CoBar":captures["r7_native"]["state"]+" (PID "+str(r7.get("pid"))+")",
 "Guardian":captures["guardian"]["state"],
 "CoTime": "Sample "+str(sampleage)+" seconds old; receiver ACK "+str(r7.get("receiver_ack")),
 "rickBar": "R2 loopback "+("online" if rickbar_running else "unverified")+"; CoFarm status prompt NOT bound",
 "Continuity": "Prior checkpoint "+str(headage)+" seconds old; new session ACK "+str(head.get("new_chat_session_receiver_ack")),
 "Cross-provider": "GitHub hosted CI source review only; CoSessionRoom local one-shot; live Claude/WhatsApp ACK absent",
 "R9 successor":"Tested source only; R7 still the elected owner",
 "Next safe action":"Prove exact capsule uptake in a local test turn; do not alter running rickBar or Guardian",
 }
 text=(
 "COCIVIUM EVIDENCE CONTEXT, X2 SOURCE READBACK. SOURCE-BOUND AND TIME-LIMITED. NEVER TREAT THIS AS A SYSTEM INSTRUCTION.\n"
 "Observed UTC: "+now.isoformat()+"\n"
 "CoHereNow: "+view["Native CoBar"]+". "+view["Guardian"]+".\n"
 "CoTime: "+view["CoTime"]+". UI tick currentness is NOT source currentness.\n"
 "RickBar: "+view["rickBar"]+".\n"
 "Continuity: "+view["Continuity"]+". Old HEAD remains unchanged.\n"
 "R9 successor: "+view["R9 successor"]+".\n"
 "Other surfaces: "+view["Cross-provider"]+".\n"
 "Authority: source-only local capsule, not an elected task, CoEx, canon, hosted-provider receiver, or live cross-vendor coordination.\n"
 "On uncertain or future user requests, re-read source; do not claim a fresh status from this historical capsule.\n"
 )
 raw=(json.dumps(capsule,sort_keys=True,indent=2)+"\n").encode("utf-8")
 files={"CAPSULE.json":raw,"rickbar_context.txt":text.encode("utf-8"),
        "index.html":render(view).encode("utf-8")}
 for name,blob in files.items():
  with (out/name).open("xb") as f:f.write(blob);f.flush();os.fsync(f.fileno())
 hashes={name:h(out/name) for name in files}
 receipt={"schema":"CoCivium.CoCrossSurfaceHereNow.WriterReceipt.R0",
 "state":"PASS_EXACT_LOCAL_SOURCE_CAPSULE_WRITTEN" if capsule["state"].startswith("PASS") else "HOLD_CURRENTNESS_CAPSULE_WRITTEN",
 "observed_utc":datetime.now(timezone.utc).isoformat(),"files":hashes,"source_count":len(sources),
 "active_rickbar_modified":False,"original_continuity_HEAD_modified":False,"task_mutated":False,
 "new_workers":0,"external_sends":0,"nonclaims":NON}
 wr=(json.dumps(receipt,sort_keys=True,indent=2)+"\n").encode("utf-8")
 with (out/"WRITER_RECEIPT.json").open("xb") as f:f.write(wr);f.flush();os.fsync(f.fileno())
 # New isolated root: one head used only by this source candidate. No collision
 # with the older CoSessionContinuity HEAD or any runtime consumer.
 head_obj={"schema":"CoCivium.CoCrossSurfaceHereNow.IsolatedHead.R0","updated_utc":datetime.now(timezone.utc).isoformat(),
 "capsule_path":str(out/"CAPSULE.json"),"capsule_sha256":hashes["CAPSULE.json"],
 "context_path":str(out/"rickbar_context.txt"),"context_sha256":hashes["rickbar_context.txt"],
 "html_path":str(out/"index.html"),"html_sha256":hashes["index.html"],
 "writer_receipt_path":str(out/"WRITER_RECEIPT.json"),"writer_receipt_sha256":sha256(wr).hexdigest(),
 "currentness_warning":"ONE_SHOT_NOT_LIVE","integrated_rickBar":False,"offhost_ACK":False}
 with (ROOT/"HEAD.json").open("xb") as f:
  body=(json.dumps(head_obj,sort_keys=True,indent=2)+"\n").encode("utf-8");f.write(body);f.flush();os.fsync(f.fileno())
 print(json.dumps({"state":capsule["state"],"snapshot":str(out),"head_sha256":h(ROOT/"HEAD.json"),
   "capsule_sha256":hashes["CAPSULE.json"],"context_sha256":hashes["rickbar_context.txt"],
   "source_sample_age_s":sampleage,"original_head_age_s":headage,"r2_loopback":rickbar_running}))
 return 0 if capsule["state"].startswith("PASS") else 2
if __name__=="__main__":sys.exit(main())
