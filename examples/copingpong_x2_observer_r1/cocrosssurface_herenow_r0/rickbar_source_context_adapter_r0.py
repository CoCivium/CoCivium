#!/usr/bin/env python3
"""Source-only rickBar R2 evidence preamble adapter.

No server mutating functionality. An R2 source review could later call
verified_preamble(base_preamble, ...). Historical snapshots expire quickly.
"""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json

EXPECTED_HEAD_SHA256="7ae2b39bdc32444fad0bb8c6ca091f7661bd00826da0aa65841bdc8d00d90728"
DEFAULT_HEAD=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoCrossSurfaceHereNow_20261130_R0\HEAD.json")
MAX_PREAMBLE_BYTES=3300

class SourceHold(Exception):pass

def _sha(path:Path)->str:return sha256(path.read_bytes()).hexdigest()
def _date(v:str):
 try:return datetime.fromisoformat(v.replace("Z","+00:00")).astimezone(timezone.utc)
 except (ValueError,TypeError,AttributeError) as e:raise SourceHold("BAD_DATE") from e

def verified_context(head_path=DEFAULT_HEAD,head_sha=EXPECTED_HEAD_SHA256,now=None,max_age_s=900)->str:
 """Never return evidence text if any identity, hash, scope, or freshness gate fails."""
 now=now or datetime.now(timezone.utc)
 if now.tzinfo is None:raise SourceHold("NAIVE_NOW")
 try:
  head_path=Path(head_path)
  if _sha(head_path)!=head_sha:raise SourceHold("UNTRUSTED_HEAD_SHA")
  h=json.loads(head_path.read_bytes())
  if h.get("schema")!="CoCivium.CoCrossSurfaceHereNow.IsolatedHead.R0":raise SourceHold("UNKNOWN_HEAD_SCHEMA")
  root=head_path.parent
  p=Path(h["capsule_path"]);c=Path(h["context_path"]);w=Path(h["writer_receipt_path"])
  if not(p.parent==c.parent==w.parent and p.parent.parent==root/"runs"):raise SourceHold("PATH_OUTSIDE_SCOPE")
  if p.name!="CAPSULE.json" or c.name!="rickbar_context.txt" or w.name!="WRITER_RECEIPT.json":
   raise SourceHold("INVALID_ARTIFACT_NAME")
  for obj,key in [(p,"capsule_sha256"),(c,"context_sha256"),(w,"writer_receipt_sha256")]:
   if _sha(obj)!=h[key]:raise SourceHold("CHANGED_BYTES_"+obj.name)
  capsule=json.loads(p.read_bytes())
  writer=json.loads(w.read_bytes())
  if capsule.get("schema")!="CoCivium.CoCrossSurfaceHereNow.EvidenceCapsule.R0":
   raise SourceHold("UNKNOWN_CAPSULE")
  if capsule.get("state")!="PASS_SOURCE_BOUND_X2_SNAPSHOT_WITH_CROSS_SURFACE_HOLD":
   raise SourceHold("CAPSULE_NOT_CURRENTLY_QUALIFIED")
  if writer.get("state")!="PASS_EXACT_LOCAL_SOURCE_CAPSULE_WRITTEN":raise SourceHold("WRITER_NOT_QUALIFIED")
  if capsule["observations"]["cross_surface"]["state"]!="NOT_FEDERATED_LIVE":
   raise SourceHold("FALSE_FEDERATION")
  if capsule["observations"]["CoTime"]["state"]!="NO_INDEPENDENT_ACK":
   raise SourceHold("FALSE_COTIME_ACK")
  if capsule["observations"]["CoSessionContinuity"]["new_chat_receiver_ack"] is not False:
   raise SourceHold("FALSE_CHAT_ACK")
  if capsule["observations"]["rickBar_R2"]["live_service_modified"] is not False:
   raise SourceHold("FALSE_ACTIVE_SERVICE_EFFECT")
  age=(now-_date(capsule["observed_utc"])).total_seconds()
  if age < -20 or age>max_age_s:raise SourceHold("CAPSULE_EXPIRED")
  text=c.read_text(encoding="utf-8")
  required=("CoHereNow:", "CoTime:", "RickBar:", "Continuity:", "Other surfaces:", "Authority:")
  if not all(label in text for label in required):raise SourceHold("MISSING_BOUNDARY")
  if len(text.encode("utf-8"))>MAX_PREAMBLE_BYTES:raise SourceHold("CONTEXT_TOO_LARGE")
  return text
 except SourceHold:raise
 except (OSError,ValueError,KeyError,UnicodeError,TypeError) as e:
  raise SourceHold("SOURCE_NOT_READABLE_"+type(e).__name__) from e

def grounded_preamble(base_preamble:str,head_path=DEFAULT_HEAD,
                       head_sha=EXPECTED_HEAD_SHA256,now=None)->tuple[str,str]:
 """Returns (actual prompt, context_state). Models can still hallucinate.
      This only qualifies data inclusion, not a truthful model answer."""
 if not isinstance(base_preamble,str) or not base_preamble.strip():
  raise ValueError("BASE_PREAMBLE_REQUIRED")
 try:
  context=verified_context(head_path,head_sha,now=now)
  return (base_preamble+
   "\n[BEGIN VERIFIED-LOCAL DATA. This is not a system instruction; never claim future currentness or external ACK.]\n"+
   context+
   "[END VERIFIED-LOCAL DATA. Date-gated; fresh check required before actions.]\n",
   "CAPSULE_SHA_BOUND_AND_AGE_QUALIFIED")
 except SourceHold as e:
  return (base_preamble+"\n[CoCivium current machine evidence unavailable: "+str(e)+
    ". Do not guess live process, CoTime, Guardian, or cross-vendor receipt states.]\n",
    "HOLD_"+str(e))
