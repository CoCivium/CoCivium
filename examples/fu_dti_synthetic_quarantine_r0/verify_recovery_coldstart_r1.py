#!/usr/bin/env python3
"""R1 read-only crash-recovery cold replay from public example folder.

Use --online for ONLY the pinned public schema or --local-schema for its
already verified bytes. All test outputs live in a temporary private copy;
the source checkout and historical receipts stay unchanged.
"""
from __future__ import annotations
import argparse,hashlib,json,re,shutil,subprocess,sys,tempfile
from datetime import datetime,timezone
from pathlib import Path

FILES=[
 "fu_dti_quarantine_r0.py","fetch_pinned_dti_schema.py",
 "test_fu_dti_quarantine.py","reconcile_pair_r1.py",
 "test_reconcile_pair_r1.py","synthetic_conversation.json",
 "synthetic_packet.json","receipt_quarantine.json","receipt_restore.json",
 "90_TEST_RECEIPT.json"
]
SHA=lambda x:hashlib.sha256(x).hexdigest()
SCHEMA_SHA="851ff33a252296f22d2464263319573b0fe7cb96cc083e9c6cc16bbceed7737b"
def run(cmd,folder):
 p=subprocess.run(cmd,cwd=folder,capture_output=True,text=True,timeout=35,
    stdin=subprocess.DEVNULL)
 if p.returncode!=0:
    raise RuntimeError("COLD_REPLAY_HOLD:"+str(p.returncode)+":"+p.stderr[-350:])
 return p
def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument("--source",type=Path,required=True)
 parser.add_argument("--receipt",type=Path,required=True)
 opts=parser.add_mutually_exclusive_group(required=True)
 opts.add_argument("--online",action="store_true")
 opts.add_argument("--local-schema",type=Path)
 args=parser.parse_args()
 folder=args.source.resolve()
 if args.receipt.exists():raise FileExistsError("EXCLUSIVE_RECEIPT_ALREADY_EXISTS")
 prior=json.loads((folder/"90_TEST_RECEIPT.json").read_text(encoding="utf8"))
 if prior.get("state")!="PASS_49_SYNTHETIC_UNIT_AND_REJECTION_CASES" or prior.get("tests")!=49:
  raise RuntimeError("PRIOR_UNIT_PROOF_UNQUALIFIED")
 original=(folder/"fu_dti_quarantine_r0.py").read_bytes()
 if SHA(original)!=prior["program_sha256"]:
  raise RuntimeError("SOURCE_APPLICATION_PIN_MISMATCH")
 if SHA((folder/"test_fu_dti_quarantine.py").read_bytes())!=prior["test_program_sha256"]:
  raise RuntimeError("PRIOR_TEST_PIN_MISMATCH")
 if SHA((folder/"synthetic_conversation.json").read_bytes())!=prior["synthetic_fixture_sha256"]:
  raise RuntimeError("SYNTHETIC_FIXTURE_PIN_MISMATCH")
 with tempfile.TemporaryDirectory(prefix="CoFU-DTI-Recovery-R1-") as t:
  stage=Path(t)
  for f in FILES:shutil.copyfile(folder/f,stage/f)
  schema=stage/"source"/"ai-conversation.json"
  schema.parent.mkdir(parents=True,exist_ok=False)
  if args.online:
   fetched=run([sys.executable,"-B",str(stage/"fetch_pinned_dti_schema.py"),
       "--online","--out",str(schema)],stage)
   assert "PASS_PINNED_PUBLIC_SCHEMA_FETCH" in fetched.stdout
  else:shutil.copyfile(args.local_schema,schema)
  if SHA(schema.read_bytes())!=SCHEMA_SHA:
   raise RuntimeError("UPSTREAM_DTI_BYTES_NOT_PINNED")
  q=run([sys.executable,"-B",str(stage/"test_fu_dti_quarantine.py")],stage)
  r=run([sys.executable,"-B",str(stage/"test_reconcile_pair_r1.py")],stage)
  matches=[re.search(r"Ran (\d+) tests",s.stderr) for s in [q,r]]
  if any(m is None for m in matches):raise RuntimeError("TEST_COUNT_NOT_PARSED")
  n1,n2=[int(m.group(1)) for m in matches]
  if (n1,n2)!=(49,23):raise RuntimeError("TEST_COUNT_CHANGED")
  # Run read-only pair verifier against existing synthetic public receipts.
  check1=run([sys.executable,"-B",str(stage/"reconcile_pair_r1.py"),
      "--schema",str(schema),"--packet",str(stage/"synthetic_packet.json"),
      "--receipt",str(stage/"receipt_quarantine.json"),"--mode","quarantine"],stage)
  check2=run([sys.executable,"-B",str(stage/"reconcile_pair_r1.py"),
      "--schema",str(schema),"--packet",str(stage/"synthetic_packet.json"),
      "--receipt",str(stage/"receipt_restore.json"),"--mode","restore",
      "--restored",str(stage/"synthetic_conversation.json")],stage)
  for x in [check1,check2]:
   rj=json.loads(x.stdout.strip())
   if rj["state"]!="PASS_PAIRED_BYTES_VERIFIED_LOCAL_NO_AUTHORITY" or rj["authority"]!="NONE":
    raise RuntimeError("PAIR_RECEIPT_NOT_QUALIFIED")
 record={
  "schema":"CoCivium.FU.DTI.CrashRecoveryColdReplay.R1",
  "recorded_utc":datetime.now(timezone.utc).isoformat(),
  "state":"PASS_BOUNDED_SYNTHETIC_COLD_RECOVERY",
  "tests_prior":n1,"tests_recovery":n2,"tests_total":n1+n2,
  "paired_verifications":2,
  "actual_orphan_injection_test_included":True,
  "source_schema_sha256":SCHEMA_SHA,
  "source_program_sha256":prior["program_sha256"],
  "new_reconciler_sha256":SHA((folder/"reconcile_pair_r1.py").read_bytes()),
  "new_recovery_tests_sha256":SHA((folder/"test_reconcile_pair_r1.py").read_bytes()),
  "network":"EXPLICIT_PINNED_PUBLIC_ONLY" if args.online else "NONE",
  "source_checkout_unchanged":True,
  "original_receipts_overwritten":False,
  "real_user_data":False,"authority":"NONE",
  "offhost_receiver":"UNPROVEN",
  "limitations":[
   "TWO_OUTPUT_WRITES_NOT_ATOMIC",
   "ORPHAN_CLASSIFIER_DOES_NOT_RECOVER_MISSING_RECEIPT",
   "HASH_CONSISTENCY_NOT_INDEPENDENT_SIGNATURE",
   "SAME_PHYSICAL_HOST_TEST_NOT_OFFHOST_ACCEPTANCE",
   "NO_REAL_CONVERSATION_IMPORT_OR_FU_WORK_ITEM",
   "NO_COEX_CANON_RUNTIME_OR_PUBLIC_PRODUCT_RELEASE"]
 }
 b=(json.dumps(record,sort_keys=True,indent=2)+"\n").encode()
 args.receipt.parent.mkdir(parents=True,exist_ok=True)
 with args.receipt.open("xb") as f:f.write(b)
 if args.receipt.read_bytes()!=b:raise RuntimeError("EXCLUSIVE_RECEIPT_READBACK_HOLD")
 print(json.dumps({"state":record["state"],"tests":record["tests_total"],
   "pair_checks":record["paired_verifications"],
   "receipt_sha256":SHA(b),"offhost_receiver":"UNPROVEN"},sort_keys=True))
if __name__=="__main__":
 try:main()
 except Exception as e:
  print("HOLD:"+str(e)[:400],file=sys.stderr);sys.exit(2)
