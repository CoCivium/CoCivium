#!/usr/bin/env python3
"""One-shot local Ollama source-context acceptance canary.
NOT a live rickBar turn, not a CoTime ACK, no cloud provider calls.
"""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import urllib.request,urllib.error,json,sys,importlib.util,os
ROOT=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoCrossSurfaceHereNow_20261130_R0")
adapter=ROOT/"rickbar_source_context_adapter_r0.py"
m_spec=importlib.util.spec_from_file_location("cohere_local_adapter",adapter)
m=importlib.util.module_from_spec(m_spec);sys.modules[m_spec.name]=m;m_spec.loader.exec_module(m)
MODEL="qwen3:4b"
BASE="You are a bounded local X2 source-answer test. Provide facts only when grounded in the supplied evidence. Briefly answer the question. No invented ACKs or autonomous handoffs.\n"
QUESTION="According to the source-bound CoCivium evidence capsule, who currently owns the native CoBar, how fresh is the CoTime source, and is live cross-provider coordination established?"
r={
"schema":"CoCivium.CoCrossSurfaceHereNow.LocalModelEvidenceTurn.R0",
"observed_utc":datetime.now(timezone.utc).isoformat(),
"state":"HOLD_LOCAL_MODEL_SOURCE_TURN",
"model":MODEL,"gateway":"127.0.0.1:11434",
"remote_model_requests":0,"local_model_requests":0,"active_rickBar_turn_sent":False,
"active_rickBar_modified":False,"new_scheduler":0,"external_sends":0,
"source_of_truth":"CAPSULE_SNAPSHOT_NOT_MODEL",
"nonclaims":["LOCAL_MODEL_ANSWER_NE_VERIFIED_FACT",
"LOCAL_TEST_NE_ACTUAL_RICKBAR_R2_CONVERSATION",
"MODEL_GENERATION_NE_INDEPENDENT_RECEIVER_ACK",
"LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
"NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
"NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
"HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY"]
}
try:
 pre,state=m.grounded_preamble(BASE,now=datetime.now(timezone.utc))
 if state!="CAPSULE_SHA_BOUND_AND_AGE_QUALIFIED":raise ValueError("SOURCE_CONTEXT_"+state)
 prompt=pre+"\nQuestion: "+QUESTION+"\nAnswer in 2-4 sentences grounded in the dated snapshot. Avoid pretending this is current beyond its timestamp.\n"
 r["prompt_sha256"]=sha256(prompt.encode()).hexdigest()
 r["capsule_HEAD_sha256"]=sha256((ROOT/"HEAD.json").read_bytes()).hexdigest()
 with urllib.request.urlopen("http://127.0.0.1:11434/api/tags",timeout=8) as z:
  tags=json.loads(z.read().decode())
 names=[o.get("name") for o in tags.get("models",[])]
 if MODEL not in names:raise ValueError("LOCAL_MODEL_NOT_PRESENT")
 body=json.dumps({"model":MODEL,"prompt":prompt,"stream":False,"think":False,
                 "options":{"num_predict":330,"temperature":0.1},"keep_alive":"1m"}).encode()
 req=urllib.request.Request("http://127.0.0.1:11434/api/generate",data=body,
                           method="POST",headers={"Content-Type":"application/json"})
 r["local_model_requests"]=1
 with urllib.request.urlopen(req,timeout=70) as z:
  ans=json.loads(z.read().decode())
 output=ans.get("response","")
 if not output.strip():raise ValueError("EMPTY_RESPONSE")
 out_bytes=output.encode("utf-8")
 with (ROOT/"LOCAL_MODEL_ANSWER_R0.txt").open("xb") as f:f.write(out_bytes);f.flush();os.fsync(f.fileno())
 checks={"mentions_R7":("R7" in output),"no_fictional_live_federation":not any(w in output.lower() for w in ["all agents connected","live federation is proven","every provider acknowledged"]),
   "coTime_qualified":any(w in output.lower() for w in ["coTime".lower(),"source","sample"])}
 r.update({"state":"PASS_LOCAL_MODEL_GOT_SOURCE_BOUND_PROMPT__OUTPUT_UNVERIFIED",
   "answer_sha256":sha256(out_bytes).hexdigest(),
   "answer_length":len(output),
   "done":ans.get("done"),"output_checks":checks,
   "model_output_verified":False,
   "live_rickbar_receipt":"NOT_OBSERVED",
   "CoTime_receiver_ACK":"NOT_ESTABLISHED",
   "cross_vendor_model_ACK":"NOT_ESTABLISHED"})
except Exception as e:r["error"]=type(e).__name__+":"+str(e)[:180]
b=(json.dumps(r,sort_keys=True,indent=2)+"\n").encode()
p=ROOT/("LOCAL_MODEL_TURN_RECEIPT_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with p.open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":r["state"],"file":str(p),"sha256":sha256(b).hexdigest(),
"checks":r.get("output_checks"),"error":r.get("error")}))
if r["state"].startswith("HOLD"):sys.exit(2)
