#!/usr/bin/env python3
"""Verify CoHalo's PUBLIC project-source references against exact Git blob bytes.

- No git credentials, requests package, third-party service, signatures or model calls.
- Offline: --source-dir <dir> with fixture filenames matching source basenames.
- Online opt-in: --online to fetch raw.githubusercontent.com source at pinned commit.
- Exclusive receipt creation; returns nonzero on any failure.
- Provenance/literal-witness check only, NEVER proof of originality or ethics.
"""
from __future__ import annotations
import argparse,hashlib,json,pathlib,re,sys,urllib.request
from datetime import datetime,timezone
from urllib.parse import urlparse,unquote

REPO="CoCivium/CoCivium"
PINNED_COMMIT="195245a8767d6742664cad2bff95a2f80f612e08"
WITNESS_TERMS={
 "docs/Public/IA_FU_RESEARCH_HANDOFF_20261210_R0.md":(
  "portable state","consent","revocation","separate operator"),
 "fu/ROOT_ASSUMPTIONS.md":(
  "needs count even without buyers","g_dside","no coercion"),
 "docs/Outreach/AI_WARS_YOU_WERE_NEVER_SUPPOSED_TO_BE_THE_OPERATING_SYSTEM_R1.md":(
  "cohalo","opt-in evidence","community reputation"),
 "docs/Architecture/COCOPY_COACKREWISE_DAILY_CONTINUITY_R0_20261026.md":(
  "cohalo","health/currentness/boundary","projection"),
 "docs/Evolution/COFUTUREPULL_GDSIDE_R0.md":(
  "g_dside","optimization/design metaphor","not a verified physical force"),
}
NONCLAIMS=[
 "LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
 "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
 "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
 "SOURCE_HASH_NE_HISTORICAL_PRIORITY","SOURCE_TERM_NE_SCIENTIFIC_VALIDATION",
 "NO_INDEPENDENT_REVIEWER_OR_HUMAN_USER_TEST"]
def digest(content:bytes)->str:return hashlib.sha256(content).hexdigest()
def git_blob(content:bytes)->str:
 prefix=b"blob "+str(len(content)).encode("ascii")+b"\0"
 return hashlib.sha1(prefix+content).hexdigest()
def parse_ref(ref):
 u=urlparse(ref["url"])
 if u.scheme!="https" or u.netloc!="github.com":
  raise ValueError("PROJECT_SOURCE_NOT_GITHUB")
 p=unquote(u.path)
 prefix=f"/{REPO}/blob/{PINNED_COMMIT}/"
 if not p.startswith(prefix):raise ValueError("UNPINNED_OR_FOREIGN_SOURCE_URL:"+p)
 relative=p[len(prefix):]
 if not relative or relative.startswith("/") or ".." in pathlib.PurePosixPath(relative).parts:
  raise ValueError("UNSAFE_RELATIVE_PATH")
 if relative not in WITNESS_TERMS:raise ValueError("UNREVIEWED_ADDED_SOURCE:"+relative)
 want=ref.get("git_blob","")
 if not re.fullmatch(r"[0-9a-f]{40}",want):raise ValueError("MISSING_GIT_BLOB_ID:"+relative)
 return relative,want
def get_source(path,source_dir,online):
 if online:
  url=f"https://raw.githubusercontent.com/{REPO}/{PINNED_COMMIT}/{path}"
  req=urllib.request.Request(url,headers={"User-Agent":"CoCivium-CoHalo-claim-source-audit-R0"})
  with urllib.request.urlopen(req,timeout=14) as response:
   data=response.read(120000)
  if len(data)>119999:raise ValueError("REMOTE_SOURCE_TOO_BIG")
  return data
 # Fixture basenames are unique in this pinned corpus. No private repo material here.
 basename=pathlib.PurePosixPath(path).name
 fp=source_dir/basename
 if not fp.is_file() or fp.is_symlink():raise FileNotFoundError(str(fp))
 return fp.read_bytes()
def verify(ledger,source_dir,online):
 if ledger.get("schema")!="CoCivium.CoLineage.CoHalo.PublicClaimLedger.R0":
  raise ValueError("WRONG_LEDGER_SCHEMA")
 if ledger.get("signed") is not False or ledger.get("reputation_score","unset") is not None:
  raise ValueError("LEDGER_MISREPRESENTS_AUTHORITY")
 cases=[];expected_by_path={};claim_count=0;external=[]
 for claim in ledger["claims"]:
  if claim.get("priority_status") not in ("NOT_ASSESSED","BOUNDED_PRIOR_ART_SEARCH","CONTESTED","INSUFFICIENT_EVIDENCE","ESTABLISHED_FOR_NARROW_SCOPE"):
   raise ValueError("UNKNOWN_PRIORITY_STATE")
  if claim.get("category")=="held" and claim.get("priority_status")!="INSUFFICIENT_EVIDENCE":
   raise ValueError("PRIORITY_HELD_DOWNGRADED_SILENTLY")
  for reference in claim.get("sources",[]):
   if reference["kind"]!="PROJECT_SOURCE":
    external.append({"claim_id":claim["id"],"kind":reference["kind"],"url":reference["url"],"proof":"NOT_EVALUATED_AS_SOURCE_BLOB"})
    continue
   claim_count+=1
   path,want=parse_ref(reference)
   if path in expected_by_path and expected_by_path[path]!=want:
    raise ValueError("CONFLICTING_SHA_IN_LEDGER:"+path)
   expected_by_path[path]=want
   cases.append({"claim_id":claim["id"],"source_path":path,"expected_git_blob":want})
 if set(expected_by_path)!=set(WITNESS_TERMS):
  raise ValueError("LEDGER_SOURCE_SET_CHANGED_WITHOUT_REVIEW:"+repr(sorted(expected_by_path)))
 observed=[]
 for path,want in sorted(expected_by_path.items()):
  b=get_source(path,source_dir,online)
  observed_sha=git_blob(b)
  if observed_sha!=want:
   raise ValueError("SOURCE_CONTENT_HASH_MISMATCH:"+path+":expected="+want+":got="+observed_sha)
  text=b.decode("utf8")
  missing=[term for term in WITNESS_TERMS[path] if term.casefold() not in text.casefold()]
  if missing:raise ValueError("REQUIRED_PROJECT_WITNESS_TERMS_NOT_FOUND:"+path+":"+str(missing))
  observed.append({"path":path,"git_blob_sha1":observed_sha,"sha256":digest(b),
     "bytes":len(b),"literal_witness_terms_present":list(WITNESS_TERMS[path]),
     "semantic_claim_validation":"NOT_AUTOMATICALLY_ESTABLISHED"})
 return {"schema":"CoCivium.CoHalo.ActualSourceLineageAudit.R0",
  "verified_utc":datetime.now(timezone.utc).isoformat(),
  "pinned_repository":REPO,"pinned_commit":PINNED_COMMIT,
  "ledger_declared_project_refs":claim_count,
  "unique_source_bytes_verified":len(observed),
  "observed_sources":observed,
  "source_bindings":cases,
  "other_references":external,
  "source_mode":"NETWORK_EXPLICIT" if online else "OFFLINE_PINNED_FIXTURES",
  "state":"PASS_BLOB_AND_WITNESS_SOURCE_BOUNDING",
  "claim_support":"SOURCE_PRESENT_AND_BOUNDED_LITERALS_VERIFIED_ONLY",
  "date_first_discovery":"NOT_ESTABLISHED",
  "lineage_cardinality":"FIVE_UNIQUE_PROJECT_DOCS__SIX_REFERENCE_EDGES",
  "human_prior_art_review":"NOT_PERFORMED",
  "nonclaims":NONCLAIMS}
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--ledger",type=pathlib.Path,required=True)
 g=p.add_mutually_exclusive_group(required=True)
 g.add_argument("--source-dir",type=pathlib.Path)
 g.add_argument("--online",action="store_true")
 p.add_argument("--receipt",type=pathlib.Path,required=True)
 args=p.parse_args()
 raw=args.ledger.read_bytes()
 ledger=json.loads(raw.decode("utf8"))
 try:
  report=verify(ledger,args.source_dir,args.online)
  code=0
 except Exception as e:
  report={"schema":"CoCivium.CoHalo.ActualSourceLineageAudit.R0",
   "verified_utc":datetime.now(timezone.utc).isoformat(),"state":"HOLD_SOURCE_OR_WITNESS_PROOF",
   "error":str(e)[:460],"source_mode":"NETWORK_EXPLICIT" if args.online else "OFFLINE_PINNED_FIXTURES",
   "nonclaims":NONCLAIMS}
  code=1
 report["ledger_sha256"]=digest(raw)
 receipt=(json.dumps(report,indent=2,sort_keys=True)+"\n").encode("utf8")
 with args.receipt.open("xb") as f:f.write(receipt)
 assert args.receipt.read_bytes()==receipt
 print(json.dumps({"state":report["state"],"sources":report.get("unique_source_bytes_verified",0),
  "ref_edges":report.get("ledger_declared_project_refs",0),
  "receipt_sha256":digest(receipt),"error":report.get("error")},sort_keys=True))
 return code
if __name__=="__main__":sys.exit(main())
