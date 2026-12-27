#!/usr/bin/env python3
"""Reproduce the public CoHalo draft in a TEMPORARY checkout copy.

Safe to run from a fresh git clone with historical receipt files already present.
Source is never overwritten. Old receipts remain evidence; new receipt writes
exclusively to --output. Network use is opt-in (--online), browser is opt-in
(--browser). Executing one host never qualifies as an independent receiver.
"""
from __future__ import annotations
import argparse, concurrent.futures, hashlib, json, os, pathlib, re, shutil
import subprocess, sys, tempfile, time
from datetime import datetime,timezone

HERE=pathlib.Path(__file__).resolve()
HTML_EXPECTED="8682e0345d857fae0a7bbd538a87b95929b2ffb23e4a08554787cbb022d3264a"
BASELINE_EXPECTED="f3b1086e7ab847c63f0d318062502ef0cea1f7aa2e84d5facc2538829fc03670"
REQUIRED_NONCLAIMS=[
 "LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
 "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
 "HASHING_IS_NOT_SEMANTIC_INGESTION",
 "DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
 "NO_HUMAN_UX_ACCEPTANCE","NO_INDEPENDENT_MACHINE","NO_PUBLIC_PRODUCT_RELEASE"]
def sha(b):return hashlib.sha256(b).hexdigest()
def encode(x):return (json.dumps(x,indent=2,sort_keys=True)+"\n").encode("utf8")
def command_result(spec):
 label,cmd,expected,working,environment=spec
 start=time.monotonic()
 try:
  p=subprocess.run(cmd,cwd=working,env=environment,capture_output=True,text=True,
   timeout=120,stdin=subprocess.DEVNULL)
  tail=(p.stdout+"\n"+p.stderr)[-1900:]
  ok=p.returncode==0
  if expected.get("substring"):
   ok=ok and expected["substring"] in (p.stdout+p.stderr)
  if expected.get("count"):
   ok=ok and bool(re.search(r"Ran\s+"+str(expected["count"])+r"\s+tests",p.stderr))
  if expected.get("json"):
   objs=[]
   for line in p.stdout.splitlines():
    try:objs.append(json.loads(line))
    except json.JSONDecodeError:pass
   last=next((v for v in reversed(objs) if isinstance(v,dict)),{})
   ok=ok and all(last.get(k)==v for k,v in expected["json"].items())
  return {"job":label,"state":"PASS" if ok else "HOLD",
   "seconds":round(time.monotonic()-start,2),"exit":p.returncode,
   "observed_output_tail":tail,
   "command":cmd}
 except Exception as e:
  return {"job":label,"state":"HOLD_EXCEPTION","seconds":round(time.monotonic()-start,2),
   "exception":str(e)[:240],"command":cmd}
def copy_candidate(root,temp):
 stage=temp/"repo"/"examples"/"cohalo_evidence_lens_r0"
 stage.parent.mkdir(parents=True,exist_ok=True)
 def ignore(dirname,names):
  # Historical run receipts/screenshots are *source evidence*, not inputs to replay.
  skip=set()
  if pathlib.Path(dirname)==root:
   for name in names:
    if name.endswith(".png") or re.match(r"^(90_|91_|receipt_).*\.json$",name):
     skip.add(name)
  return skip
 shutil.copytree(root,stage,ignore=ignore)
 srcbrand=root.parent.parent/"docs"/"Brand"/"COCIVIUM_COROOT_COHALO_BRAND_CONTRACT_R0_20261214.md"
 if not srcbrand.is_file():raise RuntimeError("BRAND_CONTRACT_MISSING_IN_CLONE")
 brand=temp/"repo"/"docs"/"Brand"/srcbrand.name
 brand.parent.mkdir(parents=True,exist_ok=True)
 shutil.copy2(srcbrand,brand)
 return stage
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--source",required=True,type=pathlib.Path,help="checked-out examples/cohalo_evidence_lens_r0 folder")
 p.add_argument("--output",required=True,type=pathlib.Path,help="new, never-overwritten JSON replay receipt")
 p.add_argument("--browser",action="store_true",help="run three offline Edge/Chromium Puppeteer suites")
 p.add_argument("--online",action="store_true",help="explicitly fetch five pinned PUBLIC docs from GitHub")
 p.add_argument("--jobs",type=int,default=4)
 args=p.parse_args()
 root=args.source.resolve()
 if not (root/"index.html").is_file():raise RuntimeError("NOT_A_SOURCE_CHECKOUT")
 if args.jobs<1 or args.jobs>5:raise ValueError("MAX_BOUNDED_WORKERS_5")
 if args.output.exists():raise FileExistsError("OUTPUT_ALREADY_EXISTS_NO_CLOBBER")
 control_sha=sha((root/"index.html").read_bytes())
 baseline_sha=sha((root/"baseline_plain_evidence_link_r0.html").read_bytes())
 if control_sha!=HTML_EXPECTED or baseline_sha!=BASELINE_EXPECTED:
  raise RuntimeError("PINNED_UI_SOURCE_DRIFT")
 started=datetime.now(timezone.utc).isoformat()
 record={"schema":"CoCivium.CoHalo.ColdReplayFreshCheckout.R0",
  "created_utc":started,"source_path":str(root),
  "source_html_sha256":control_sha,"source_baseline_sha256":baseline_sha,
  "source_draft_pr":"https://github.com/CoCivium/CoCivium/pull/569",
  "network_used_only_when_explicit":args.online,
  "browser_requested":args.browser,"max_parallel_workers":args.jobs,
  "scope":"LOCAL_FRESH_CHECKOUT_TESTS__NOT_INDEPENDENT_PHYSICAL_HOST",
  "nonclaims":REQUIRED_NONCLAIMS}
 jobs=[]
 with tempfile.TemporaryDirectory(prefix="CoHaloPublicColdReplay-") as tmp:
  scratch=pathlib.Path(tmp)
  stage=copy_candidate(root,scratch)
  python=sys.executable
  runner_env=os.environ.copy()
  jobdef=[
   ("contract_16",[python,"-B",str(stage/"test_contract.py")],{"count":16}),
   ("preflight_17",[python,"-B",str(stage/"test_ledger_preflight.py")],{"count":17}),
   ("builder_7",[python,"-B",str(stage/"test_build_security.py")],{"json":{"passed":7,"total":7}}),
   ("prior_art_contract_13",[python,"-B",str(stage/"check_external_crosswalk_r1.py")],{"json":{"passed":13,"total":13}})
  ]
  if args.browser:
   jobdef.extend([
    ("browser_ui_25",["node",str(stage/"test_browser_r2.cjs")],
      {"json":{"passed":25,"total":25,"state":"PASS_BOUNDED_OFFLINE_BRAND_LENS_QA"}}),
    ("accessibility_sample_24",["node",str(stage/"audit_access_r2.cjs"),
      str(stage/"index.html"),str(stage/"95_ACCESS_COLD_REPLAY.json")],
      {"json":{"passed":24,"total":24,"state":"PASS_ACCESS_AUDIT_CASES"}}),
    ("ab_mechanical_43",["node",str(stage/"test_comparator_r0.cjs"),
      str(stage/"index.html"),str(stage/"baseline_plain_evidence_link_r0.html"),
      str(stage/"95_AB_COLD_REPLAY.json")],
      {"json":{"passed":43,"total":43,"state":"PASS_BOUNDED_AB_FUNCTIONAL_EQUIVALENCE"}})
   ])
  if args.online:
   jobdef.extend([
    ("source_bytes_5_edges_6",[python,"-B",str(stage/"verify_claim_sources.py"),
      "--ledger",str(stage/"claims.json"),"--online","--receipt",str(stage/"95_SOURCE_COLD_REPLAY.json")],
      {"json":{"sources":5,"ref_edges":6,"state":"PASS_BLOB_AND_WITNESS_SOURCE_BOUNDING"}}),
    ("source_negative_7",[python,"-B",str(stage/"test_lineage_negative_public.py"),
      "--ledger",str(stage/"claims.json"),"--online","--receipt",str(stage/"95_SOURCE_NEGATIVE_REPLAY.json")],
      {"json":{"passed":7,"total":7,"state":"PASS_SEVEN_EXACT_POSITIVE_AND_NEGATIVE_CONTROLS"}})
   ])
  def do(job):
   label,cmd,expected=job
   return command_result((label,cmd,expected,stage,runner_env))
  with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
   futures={pool.submit(do,j):j[0] for j in jobdef}
   for future in concurrent.futures.as_completed(futures):
    result=future.result()
    jobs.append(result)
    print(json.dumps({"job":result["job"],"state":result["state"],
     "seconds":result["seconds"]}),flush=True)
  # Extra deterministic, byte-exact build in scratch, not tracked source.
  regen=scratch/"regen"
  regen.mkdir()
  for item in ["build.py","validate_ledger.py","claims.json","index.template.html"]:
   shutil.copy2(stage/item,regen/item)
  r=command_result(("regenerated_html",[python,"-B",str(regen/"build.py")],
   {"json":{"html_sha256":HTML_EXPECTED,"claims":6}},regen,runner_env))
  jobs.append(r)
  print(json.dumps({"job":r["job"],"state":r["state"]}),flush=True)
  # Baseline generation from original source into an unoccupied scratch filename.
  bl=scratch/"regenerated_baseline.html"
  r=command_result(("regenerated_AB_baseline",[python,"-B",str(stage/"make_baseline_portable.py"),
   str(stage/"index.html"),str(bl)],{"json":{"baseline_sha256":BASELINE_EXPECTED}},stage,runner_env))
  jobs.append(r)
  print(json.dumps({"job":r["job"],"state":r["state"]}),flush=True)
  record["temp_stage_removed_on_exit"]=True
  record["input_identity_check"]=control_sha==HTML_EXPECTED and baseline_sha==BASELINE_EXPECTED
 record["jobs"]=sorted(jobs,key=lambda x:x["job"])
 record["job_count"]=len(jobs)
 record["passed_jobs"]=sum(x["state"]=="PASS" for x in jobs)
 record["held_jobs"]=record["job_count"]-record["passed_jobs"]
 record["status"]="PASS_BOUNDED_FRESH_REPLAY" if record["held_jobs"]==0 else "HOLD_BOUNDED_FRESH_REPLAY"
 record["finished_utc"]=datetime.now(timezone.utc).isoformat()
 # All executable receipts are versioned and separately read back.
 data=encode(record)
 args.output.parent.mkdir(parents=True,exist_ok=True)
 with args.output.open("xb") as f:f.write(data)
 if args.output.read_bytes()!=data:raise RuntimeError("FINAL_RECEIPT_READBACK_MISMATCH")
 print(json.dumps({"state":record["status"],"jobs":record["job_count"],
  "passed":record["passed_jobs"],"held":record["held_jobs"],
  "receipt_sha256":sha(data),"browser":args.browser,"online":args.online},sort_keys=True))
 return 0 if record["held_jobs"]==0 else 2
if __name__=="__main__":sys.exit(main())
