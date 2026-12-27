#!/usr/bin/env python3
"""Seven source-lineage controls, reproduces with public pinned source or preexisting offline fixtures."""
import argparse,copy,hashlib,json,shutil,tempfile
from pathlib import Path
from verify_claim_sources import verify,get_source,WITNESS_TERMS
HERE=Path(__file__).resolve().parent

def run(ledger,fixtures):
 checks=[]
 def attempt(name,source,folder,expect_success,want_error=""):
  try:
   observed=verify(source,folder,False)
   ok=observed["state"]=="PASS_BLOB_AND_WITNESS_SOURCE_BOUNDING"
   detail="PASS"
  except Exception as e:
   ok=False;detail=str(e)
  good=(ok==expect_success) and (ok or want_error in detail)
  checks.append({"control":name,"passed":good,"observed":"PASS" if ok else "HOLD",
   "error_prefix":None if ok else detail.split(":")[0]})
  if not good:raise RuntimeError("CONTROL_FAILED:"+name+":"+detail)
 attempt("exact_source_positive",ledger,fixtures,True)
 with tempfile.TemporaryDirectory(prefix="CoHaloNegative-") as t:
  temp=Path(t)
  for file in fixtures.iterdir():
   if file.is_file():shutil.copyfile(file,temp/file.name)
  tampered=temp/"AI_WARS_YOU_WERE_NEVER_SUPPOSED_TO_BE_THE_OPERATING_SYSTEM_R1.md"
  data=tampered.read_bytes()
  if data.count(b"CoHalo")<1:raise RuntimeError("EXPECTED_TERM_NOT_FOUND")
  tampered.write_bytes(data.replace(b"CoHalo",b"CoHal0",1))
  attempt("single_byte_source_tamper",ledger,temp,False,"SOURCE_CONTENT_HASH_MISMATCH")
 changed=copy.deepcopy(ledger)
 changed["claims"][0]["sources"][0]["git_blob"]="0"*40
 attempt("fake_well_formed_git_blob",changed,fixtures,False,"SOURCE_CONTENT_HASH_MISMATCH")
 changed=copy.deepcopy(ledger)
 changed["claims"][0]["sources"][0]["url"]="https://github.com/CoCivium/CoCivium/blob/main/docs/Public/IA_FU_RESEARCH_HANDOFF_20261210_R0.md"
 attempt("moving_unpinned_source_url",changed,fixtures,False,"UNPINNED_OR_FOREIGN_SOURCE_URL")
 changed=copy.deepcopy(ledger)
 next(c for c in changed["claims"] if c["id"]=="cotog")["priority_status"]="ESTABLISHED_FOR_NARROW_SCOPE"
 attempt("silent_held_priority_promotion",changed,fixtures,False,"PRIORITY_HELD_DOWNGRADED_SILENTLY")
 changed=copy.deepcopy(ledger)
 changed["signed"]=True
 attempt("false_credential_flag",changed,fixtures,False,"LEDGER_MISREPRESENTS_AUTHORITY")
 changed=copy.deepcopy(ledger)
 changed["claims"][0]["sources"][0]["url"]="https://github.com/AnotherOrg/OtherRepo/blob/195245a8767d6742664cad2bff95a2f80f612e08/docs/x.md"
 attempt("foreign_repository_attribution",changed,fixtures,False,"UNPINNED_OR_FOREIGN_SOURCE_URL")
 return checks

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--ledger",type=Path,default=HERE/"claims.json")
 g=p.add_mutually_exclusive_group(required=True)
 g.add_argument("--source-dir",type=Path)
 g.add_argument("--online",action="store_true")
 p.add_argument("--receipt",type=Path,required=True)
 args=p.parse_args()
 ledger=json.loads(args.ledger.read_text(encoding="utf8"))
 with tempfile.TemporaryDirectory(prefix="CoHaloSources-") as work:
  if args.online:
   fixture_dir=Path(work)
   for path in WITNESS_TERMS:
    raw=get_source(path,None,True)
    (fixture_dir/Path(path).name).write_bytes(raw)
  else:fixture_dir=args.source_dir
  checks=run(ledger,fixture_dir)
 output={
 "schema":"CoCivium.CoHalo.SourceLineageNegativeControls.R1",
 "source_mode":"EXPLICIT_PUBLIC_NETWORK" if args.online else "PINNED_OFFLINE_FIXTURE",
 "ledger_sha256":hashlib.sha256(args.ledger.read_bytes()).hexdigest(),
 "state":"PASS_SEVEN_EXACT_POSITIVE_AND_NEGATIVE_CONTROLS",
 "total":len(checks),"passed":sum(x["passed"] for x in checks),"checks":checks,
 "source_scope":"FIVE_PINNED_PUBLIC_PROJECT_DOCS",
 "limitations":["SOURCE_BYTES_NE_HISTORICAL_PRIORITY","STRING_WITNESS_NE_SEMANTIC_TRUTH",
  "NOT_AN_INDEPENDENT_REVIEWER","NO_NEW_AUTHORITY_COEX_CANON_RUNTIME"]}
 data=(json.dumps(output,indent=2,sort_keys=True)+"\n").encode()
 with args.receipt.open("xb") as file:file.write(data)
 if args.receipt.read_bytes()!=data:raise RuntimeError("RECEIPT_READBACK_MISMATCH")
 print(json.dumps({"state":output["state"],"passed":output["passed"],"total":output["total"],
  "receipt_sha256":hashlib.sha256(data).hexdigest(),"mode":output["source_mode"]},sort_keys=True))
if __name__=="__main__":main()
