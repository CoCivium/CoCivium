#!/usr/bin/env python3
"""Pure source-backed X2 status responder, candidate integration for rickBar R2.

Do NOT send machine status to Ollama when exact X2 evidence can answer directly.
No callbacks, no network, no scheduled jobs, no active R2 code mutation.
"""
from datetime import datetime,timezone
from pathlib import Path
from hashlib import sha256
import json
from rickbar_source_context_adapter_r0 import verified_context,SourceHold,DEFAULT_HEAD,EXPECTED_HEAD_SHA256

TOPICS=("status","cohere","cobar","guardian","time","cotime","rickbar",
        "cross-provider","federat","claude","whatsapp","handoff","continuity",
        "ack","receiver","session")
def _date(s):
 return datetime.fromisoformat(s.replace("Z","+00:00")).astimezone(timezone.utc)
def answer_status(question,head_path=DEFAULT_HEAD,head_sha=EXPECTED_HEAD_SHA256,now=None):
 now=now or datetime.now(timezone.utc)
 if not isinstance(question,str) or not question.strip() or len(question)>500:
  return {"state":"HOLD_INVALID_QUESTION","answered_by":"DETERMINISTIC_SOURCE_BOUND_FORMATTER",
          "response":"Please ask a concise CoCivium machine-status question.","live_action":False}
 if not any(t in question.casefold() for t in TOPICS):
  return {"state":"HOLD_TOPIC_NOT_OWNED","answered_by":"DETERMINISTIC_SOURCE_BOUND_FORMATTER",
          "response":"Not a machine-status question. Route to a separately identified model; do not infer current CoCivium state.","live_action":False}
 try:
  verified_context(head_path,head_sha,now=now)
  head=json.loads(Path(head_path).read_bytes())
  path=Path(head["capsule_path"]);obj=json.loads(path.read_bytes())
  obs=obj["observations"]
  stamp=_date(obj["observed_utc"])
  captured_age=(now-stamp).total_seconds()
  if captured_age>900 or captured_age<-20:raise SourceHold("CAPSULE_EXPIRED")
  r7=obs["r7_native"];g=obs["guardian"];t=obs["CoTime"];c=obs["CoSessionContinuity"];bar=obs["rickBar_R2"]
  content=(
    "As of "+stamp.strftime("%Y-%m-%d %H:%M:%S UTC")+
    " (a one-shot snapshot "+str(round(captured_age))+" seconds old): "+
    "CoBar R7 PID "+str(r7["pid"])+" was the native owner; Guardian was "+g["state"]+". "+
    "The CoTime source sample was "+str(t["sample_age_s"])+" seconds old at capture and its independent receiver ACK was not established. "+
    "Local rickBar R2 was "+("listening" if bar["loopback_listener_8767"] else "not verified as listening")+
    ", but this evidence adapter is not installed in its running conversation service. "+
    "The prior session checkpoint had no new-chat/off-host ACK; no live Claude/WhatsApp federation ACK was proven. "+
    "For any action, recheck the actual X2 sources rather than treating this snapshot as live."
  )
  return {"state":"PASS_DETERMINISTIC_SOURCE_BOUND_STATUS",
          "answered_by":"LOCAL_EVIDENCE_FORMATTER_NOT_MODEL",
          "response":content,
          "snapshot_utc":obj["observed_utc"],
          "capsule_sha256":sha256(path.read_bytes()).hexdigest(),
          "captured_age_seconds":round(captured_age,2),
          "human_ux_acceptance":"UNPROVEN",
          "live_action":False,"model_requests":0,"hosted_requests":0,
          "offhost_receiver_ack":False}
 except SourceHold as e:
  return {"state":"HOLD_SOURCE_"+str(e),"answered_by":"LOCAL_EVIDENCE_FORMATTER_NOT_MODEL",
   "response":"CoCivium currentness evidence has expired or failed verification. No machine status can be claimed until a fresh X2 source readback.",
   "live_action":False,"model_requests":0}
