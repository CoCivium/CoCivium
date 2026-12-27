#!/usr/bin/env python3
"""CoHalo deterministic *builder* preflight. Not a browser sandbox or signature.
Fails closed on unsafe claim-URL schemes, duplicate keys and false trust metadata.
"""
from __future__ import annotations
import json,re
from urllib.parse import urlsplit
from pathlib import Path

SCHEMA="CoCivium.CoLineage.CoHalo.PublicClaimLedger.R0"
CATEGORIES={"documented","tested","hypothesis","held"}
PRIORITIES={"NOT_ASSESSED","BOUNDED_PRIOR_ART_SEARCH","CONTESTED","INSUFFICIENT_EVIDENCE","ESTABLISHED_FOR_NARROW_SCOPE"}
SOURCE_KINDS={"PROJECT_SOURCE","EXTERNAL_PRECEDENT","ASSISTANT_TEST_EVIDENCE"}
SHA1=re.compile(r"^[a-f0-9]{40}$")
CONTROL=re.compile(r"[\x00-\x20\x7f\\]")
class CoHaloLedgerHold(ValueError):pass
def no_dupes(pairs):
 out={}
 for key,value in pairs:
  if key in out:raise CoHaloLedgerHold("DUPLICATE_JSON_KEY:"+key)
  out[key]=value
 return out
def safe_https_link(url):
 if not isinstance(url,str) or len(url)>2048 or CONTROL.search(url):
  raise CoHaloLedgerHold("URL_UNSAFE_BYTES")
 p=urlsplit(url)
 if p.scheme!="https" or not p.hostname or p.username or p.password or p.port not in (None,443):
  raise CoHaloLedgerHold("URL_NOT_PLAIN_HTTPS")
 if p.hostname.startswith("-") or ".." in p.hostname:
  raise CoHaloLedgerHold("URL_HOST_MALFORMED")
 return True
def validate_claims(obj):
 if not isinstance(obj,dict) or obj.get("schema")!=SCHEMA:raise CoHaloLedgerHold("LEDGER_SCHEMA_HOLD")
 if obj.get("signed") is not False or obj.get("issued_credential") is not False or obj.get("reputation_score","MISSING") is not None:
  raise CoHaloLedgerHold("FALSE_CERTIFICATION_OR_REPUTATION_METADATA")
 if obj.get("live_service") is not False or obj.get("no_global_priority_claim") is not True:
  raise CoHaloLedgerHold("FALSE_LIVE_SERVICE_OR_PRIORITY")
 items=obj.get("claims")
 if not isinstance(items,list) or len(items)==0 or len(items)>100:
  raise CoHaloLedgerHold("CLAIM_COUNT_INVALID")
 seen=set()
 for c in items:
  if not isinstance(c,dict):raise CoHaloLedgerHold("CLAIM_NOT_OBJECT")
  cid=c.get("id")
  if not isinstance(cid,str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,70}",cid):
   raise CoHaloLedgerHold("CLAIM_ID_INVALID")
  if cid in seen:raise CoHaloLedgerHold("DUPLICATE_CLAIM_ID:"+cid)
  seen.add(cid)
  if c.get("category") not in CATEGORIES:raise CoHaloLedgerHold("CLAIM_CATEGORY_HOLD:"+cid)
  if c.get("priority_status") not in PRIORITIES:raise CoHaloLedgerHold("CLAIM_PRIORITY_UNKNOWN:"+cid)
  if c["category"]=="held" and c["priority_status"]!="INSUFFICIENT_EVIDENCE":
   raise CoHaloLedgerHold("SILENT_PRIORITY_PROMOTION:"+cid)
  for field in ["name","status","claim","scope","earliest_witness","nonclaim"]:
   value=c.get(field)
   if not isinstance(value,str) or not value.strip() or len(value)>6000:
    raise CoHaloLedgerHold("CLAIM_FIELD_HOLD:"+cid+":"+field)
  refs=c.get("sources")
  if not isinstance(refs,list) or len(refs)>30:raise CoHaloLedgerHold("SOURCES_NOT_LIST_OR_TOO_MANY:"+cid)
  for source in refs:
   if not isinstance(source,dict) or source.get("kind") not in SOURCE_KINDS:raise CoHaloLedgerHold("SOURCE_KIND_HOLD:"+cid)
   if not isinstance(source.get("label"),str) or not source["label"].strip():raise CoHaloLedgerHold("SOURCE_LABEL_HOLD:"+cid)
   safe_https_link(source.get("url"))
   blob=source.get("git_blob")
   if source["kind"]=="PROJECT_SOURCE":
    if not isinstance(blob,str) or not SHA1.fullmatch(blob):raise CoHaloLedgerHold("PROJECT_SOURCE_BLOB_MISSING:"+cid)
   elif blob is not None:raise CoHaloLedgerHold("NON_PROJECT_BLOB_UNSUPPORTED:"+cid)
 return True
def load_ledger(path):
 return json.loads(Path(path).read_text(encoding="utf8"),object_pairs_hook=no_dupes)
if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser()
 p.add_argument("ledger")
 args=p.parse_args()
 obj=load_ledger(args.ledger)
 validate_claims(obj)
 print("PASS_COHALO_BUILDER_PREFLIGHT: claims="+str(len(obj["claims"])))
