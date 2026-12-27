#!/usr/bin/env python3
"""Deterministic source-backed answer + model UX rejection tests."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
from hashlib import sha256
import sys,json,importlib.util,os
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from rickbar_verified_status_answer_r0 import answer_status
from rickbar_source_context_adapter_r0 import DEFAULT_HEAD,EXPECTED_HEAD_SHA256
T=datetime.now(timezone.utc)
checks={}
def chk(name,val):checks[name]=bool(val)
r=answer_status("What is CoCivium status?",now=T)
chk("current_source_bound",r["state"]=="PASS_DETERMINISTIC_SOURCE_BOUND_STATUS")
chk("R7_owner_routed", "R7 PID 59440" in r["response"])
chk("guardian_qualified","Guardian was PASS_EXISTING_R7_TASK" in r["response"])
chk("cotime_ack_not_invented","ACK was not established" in r["response"])
chk("cross_provider_ack_not_invented","no live Claude/WhatsApp federation ACK was proven" in r["response"])
chk("local_rickbar_not_claimed_integrated","not installed in its running conversation service" in r["response"])
chk("one_shot_time_visible","one-shot snapshot" in r["response"])
chk("requires_recheck", "recheck the actual X2 sources" in r["response"])
chk("zero_model_requests",r.get("model_requests")==0 and r.get("hosted_requests")==0)
chk("unsupported_topic_rejected",answer_status("Explain the chemistry of salt",now=T)["state"]=="HOLD_TOPIC_NOT_OWNED")
chk("empty_question_rejected",answer_status("",now=T)["state"]=="HOLD_INVALID_QUESTION")
chk("excess_question_rejected",answer_status("CoBar"+"x"*510,now=T)["state"]=="HOLD_INVALID_QUESTION")
chk("source_hash_tampering_holds",answer_status("CoBar status",head_sha="0"*64,now=T)["state"]=="HOLD_SOURCE_UNTRUSTED_HEAD_SHA")
chk("expired_source_holds",answer_status("CoBar status",now=T+timedelta(seconds=901))["state"]=="HOLD_SOURCE_CAPSULE_EXPIRED")
chk("future_clock_holds",answer_status("CoBar status",now=T-timedelta(days=1))["state"]=="HOLD_SOURCE_CAPSULE_EXPIRED")
chk("no_live_actions",r["live_action"] is False)
raw=ROOT/"LOCAL_MODEL_ANSWER_R0.txt"
model=raw.read_text(encoding="utf-8")
quality={
 "analysis_leak":("We are given a specific verified-local data snapshot" in model or "Let's break down the evidence" in model),
 "unfinished_response":(model.strip().endswith("- State") or model.strip().endswith("Answer structure:") or not model.rstrip().endswith((".","!","?"))),
 "user_facing_concise":len(model)<650 and model.count("\n")<6
}
chk("model_output_review_explicit",quality["analysis_leak"] is True and quality["user_facing_concise"] is False)
count=len(checks);passed=sum(checks.values())
result={"schema":"CoCivium.CoCrossSurfaceHereNow.DeterministicAnswerAndModelQA.R0",
 "observed_utc":T.isoformat(),
 "state":"PASS_DETERMINISTIC_ANSWER_TESTS__MODEL_UX_HELD" if passed==count else "HOLD_DETERMINISTIC_ANSWER_TESTS",
 "passed":passed,"total":count,"checks":checks,
 "model_ux_state":"HOLD_ANALYSIS_LEAK_AND_INCOMPLETE_VISIBLE_OUTPUT",
 "model_qa":quality,
 "model_source_sha256":sha256(raw.read_bytes()).hexdigest(),
 "answer_source_sha256":sha256((ROOT/"rickbar_verified_status_answer_r0.py").read_bytes()).hexdigest(),
 "live_rickbar_mutated":False,"live_rickbar_turns_sent":0,"external_sends":0,"new_tasks":0,
 "nonclaims":["SIMULATED_STATUS_ANSWER_NE_LIVE_RICKBAR_TURN",
 "LOCAL_MODEL_RECEIPT_NE_USER_ACCEPTED_ANSWER",
 "LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
 "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
 "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY"]}
b=(json.dumps(result,indent=2,sort_keys=True)+"\n").encode()
out=ROOT/("STATUS_ANSWER_QA_"+T.strftime("%Y%m%dT%H%M%S%fZ")+".json")
with out.open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":result["state"],"passed":passed,"total":count,"model_ux":result["model_ux_state"],"file":str(out),"sha256":sha256(b).hexdigest()}))
if passed!=count:sys.exit(2)
