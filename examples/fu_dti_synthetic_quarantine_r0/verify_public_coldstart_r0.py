#!/usr/bin/env python3
"""Source-pinned public cold replay, no real data, no source-tree output writes.
Fresh scratch copy; actual testing on the invoking host is NOT independent
receiver acceptance. Public schema network fetch requires explicit --online.
"""
import argparse,hashlib,json,re,shutil,subprocess,sys,tempfile
from pathlib import Path
from datetime import datetime,timezone

ROOT=Path(__file__).resolve().parent
FILES=["fu_dti_quarantine_r0.py","fetch_pinned_dti_schema.py",
       "test_fu_dti_quarantine.py","synthetic_conversation.json"]
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def run(cmd,cwd):
 r=subprocess.run(cmd,cwd=cwd,capture_output=True,text=True,timeout=30,stdin=subprocess.DEVNULL)
 if r.returncode:raise RuntimeError("REPLAY_PROCESS_HOLD:"+str(r.returncode)+":"+r.stderr[-320:])
 return r
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--online",action="store_true",help="explicit public pinned schema fetch only")
 p.add_argument("--local-schema",type=Path,help="instead copy an existing pinned, public schema into scratch")
 p.add_argument("--receipt",required=True,type=Path,help="exclusive outside checkout")
 a=p.parse_args()
 if not a.online and a.local_schema is None:
  raise RuntimeError("PINNED_SCHEMA_SOURCE_REQUIRED_USE_ONLINE_OR_LOCAL_SCHEMA")
 if a.online and a.local_schema is not None:raise RuntimeError("EXACTLY_ONE_SCHEMA_MODE")
 if a.receipt.exists():raise FileExistsError("OUTPUT_ALREADY_EXISTS")
 prior=json.loads((ROOT/"90_TEST_RECEIPT.json").read_text(encoding="utf8"))
 assert prior["tests"]==49 and prior["state"]=="PASS_49_SYNTHETIC_UNIT_AND_REJECTION_CASES"
 if digest(ROOT/"fu_dti_quarantine_r0.py")!=prior["program_sha256"]:
  raise RuntimeError("PUBLIC_SOURCE_PROGRAM_CHANGED")
 if digest(ROOT/"test_fu_dti_quarantine.py")!=prior["test_program_sha256"]:
  raise RuntimeError("PUBLIC_SOURCE_TEST_CHANGED")
 if digest(ROOT/"synthetic_conversation.json")!=prior["synthetic_fixture_sha256"]:
  raise RuntimeError("PUBLIC_SYNTHETIC_FIXTURE_CHANGED")
 results=[]
 with tempfile.TemporaryDirectory(prefix="CoFU-DTI-COLD-") as t:
  scratch=Path(t)
  for name in FILES:shutil.copyfile(ROOT/name,scratch/name)
  schema=scratch/"source"/"ai-conversation.json"
  schema.parent.mkdir()
  if a.online:
   r=run([sys.executable,"-B",str(scratch/"fetch_pinned_dti_schema.py"),
      "--online","--out",str(schema)],scratch)
   recorded=json.loads(r.stdout.strip())
   if recorded["state"]!="PASS_PINNED_PUBLIC_SCHEMA_FETCH":
    raise RuntimeError("FETCH_NOT_PINNED")
  else:
   shutil.copyfile(a.local_schema,schema)
  if digest(schema)!=prior["source_sha256"]:
   raise RuntimeError("SCHEMA_SHA256_MISMATCH")
  tests=run([sys.executable,"-B",str(scratch/"test_fu_dti_quarantine.py")],scratch)
  match=re.search(r"Ran (\d+) tests",tests.stderr)
  if not match or int(match.group(1))!=49:raise RuntimeError("UNIT_TEST_COUNT_DRIFT")
  results.append({"test":"SOURCE_BOUND_UNIT_AND_REFUSAL","passed":49,"total":49})
  base=[sys.executable,"-B",str(scratch/"fu_dti_quarantine_r0.py"),
      "--schema",str(schema),"--synthetic-only"]
  quarantine=run(base+["quarantine","--input",str(scratch/"synthetic_conversation.json"),
      "--packet",str(scratch/"packet.json"),"--receipt",str(scratch/"receipt1.json")],scratch)
  restore=run(base+["restore","--packet",str(scratch/"packet.json"),
      "--output",str(scratch/"restored.json"),"--receipt",str(scratch/"receipt2.json")],scratch)
  j=json.loads((scratch/"packet.json").read_text())
  if (scratch/"restored.json").read_bytes()!=(scratch/"synthetic_conversation.json").read_bytes():
   raise RuntimeError("RESTORE_RAW_BYTES_DIFFER")
  if j["authority"]!="NONE" or j["consent"] is not False or j["receiver_ack"] is not False or j["execution"]!="NOT_EXECUTED" or j["fu_work_mapping"]!="NONE" or j["network"]!="NOT_USED":
   raise RuntimeError("UNSAFE_PROMOTION")
  results.append({"test":"SYNTHETIC_3_MESSAGE_BYTE_EXACT_QUARANTINE_RESTORE",
    "passed":1,"total":1,
    "source_sha256":digest(scratch/"synthetic_conversation.json"),
    "restored_sha256":digest(scratch/"restored.json")})
 report={
 "schema":"CoCivium.FU.DTI.PublicFreshColdReplay.R0",
 "recorded_utc":datetime.now(timezone.utc).isoformat(),
 "state":"PASS_SYNTHETIC_FRESH_COPY_REPLAY",
 "source_commit":"73b687c8e9707fe50aff49c278b9f0ccdbc0300b",
 "source_git_blob_sha1":"02bcf48ecc4d412fa27bbaab4af45f886db791be",
 "public_schema_sha256":prior["source_sha256"],
 "tested_program_sha256":prior["program_sha256"],
 "source_pin_checked":True,
 "network_scope":"EXPLICIT_PINNED_PUBLIC_SCHEMA_ONLY" if a.online else "NO_NETWORK",
 "test_results":results,
 "assertions_passed":50,
 "real_participants":0,
 "scope":"FRESH_DISPOSABLE_COPY_ON_INVOCATION_HOST_NOT_OFFHOST_RECEIVER",
 "user_data":"NONE_SYNTHETIC_ONLY",
 "authority":"NONE","receiver_ack":False,"consent":False,
 "execution":"NOT_EXECUTED",
 "source_checkout_modified":False,
 "nonclaims":["NO_FULL_DTI_STANDARDS_CONFORMANCE","NO_REAL_PROVIDER_IMPORT",
   "NO_FU_WORK_ITEM","NO_INDEPENDENT_MACHINE",
   "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_PRODUCT_RELEASE"]}
 raw=(json.dumps(report,sort_keys=True,indent=2)+"\n").encode()
 a.receipt.parent.mkdir(parents=True,exist_ok=True)
 with a.receipt.open("xb") as f:f.write(raw)
 if a.receipt.read_bytes()!=raw:raise RuntimeError("RECEIPT_READBACK_HOLD")
 print(json.dumps({"state":report["state"],"tests":49,"roundtrip":True,
  "receipt_sha256":hashlib.sha256(raw).hexdigest(),"source_pin":True},sort_keys=True))
if __name__=="__main__":
 try:main()
 except Exception as e:
  print("HOLD:"+str(e)[:500],file=sys.stderr)
  sys.exit(2)
