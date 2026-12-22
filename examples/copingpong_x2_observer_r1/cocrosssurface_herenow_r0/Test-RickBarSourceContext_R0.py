#!/usr/bin/env python3
"""Pure source-pinned rickBar evidence adapter checks; never calls a model/server."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
from hashlib import sha256
import tempfile,json,importlib.util,sys,shutil,os,unittest
ROOT=Path(__file__).resolve().parent
modspec=importlib.util.spec_from_file_location("rickbar_cohere_context",ROOT/"rickbar_source_context_adapter_r0.py")
m=importlib.util.module_from_spec(modspec);sys.modules[modspec.name]=m;modspec.loader.exec_module(m)
NOW=datetime.now(timezone.utc)
def H(p):return sha256(p.read_bytes()).hexdigest()
def fixture(root,change=None):
 src=json.loads((ROOT/"HEAD.json").read_bytes())
 target=root/"runs"/"fixtureA";target.mkdir(parents=True)
 for key in ("capsule_path","context_path","writer_receipt_path","html_path"):
  p=Path(src[key]);shutil.copyfile(p,target/p.name)
 cap=target/"CAPSULE.json"
 if change:
  payload=json.loads(cap.read_bytes())
  change(payload)
  cap.write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
 head={
  "schema":"CoCivium.CoCrossSurfaceHereNow.IsolatedHead.R0",
  "capsule_path":str(cap),"capsule_sha256":H(cap),
  "context_path":str(target/"rickbar_context.txt"),"context_sha256":H(target/"rickbar_context.txt"),
  "writer_receipt_path":str(target/"WRITER_RECEIPT.json"),"writer_receipt_sha256":H(target/"WRITER_RECEIPT.json"),
 }
 dest=root/"HEAD.json";dest.write_text(json.dumps(head,indent=2),encoding="utf-8")
 return dest,H(dest)
class AdapterTest(unittest.TestCase):
 def test_live_capsule_injected_with_explicit_limits(self):
  base="[rickBar local model] time: "+NOW.isoformat()+"\n"
  value,state=m.grounded_preamble(base,now=NOW)
  self.assertEqual(state,"CAPSULE_SHA_BOUND_AND_AGE_QUALIFIED")
  for phrase in ("CoHereNow:","CoTime:","Other surfaces:","NOT_ESTABLISHED",
                 "not an elected task","BEGIN VERIFIED-LOCAL DATA"):
   self.assertIn(phrase,value)
 def test_live_source_returns_context_str(self):
  self.assertLess(len(m.verified_context(now=NOW).encode()),m.MAX_PREAMBLE_BYTES)
 def test_head_pin_wrong_holds(self):
  _,state=m.grounded_preamble("test",head_sha="0"*64,now=NOW)
  self.assertEqual(state,"HOLD_UNTRUSTED_HEAD_SHA")
 def test_stale_snapshot_holds_instead_of_guess(self):
  _,state=m.grounded_preamble("test",now=NOW+timedelta(seconds=901))
  self.assertEqual(state,"HOLD_CAPSULE_EXPIRED")
 def test_clock_far_before_snapshot_holds(self):
  _,state=m.grounded_preamble("test",now=NOW-timedelta(days=1))
  self.assertEqual(state,"HOLD_CAPSULE_EXPIRED")
 def test_base_required(self):
  with self.assertRaises(ValueError):m.grounded_preamble("",now=NOW)
 def test_fake_head_schema_rejected(self):
  with tempfile.TemporaryDirectory() as directory:
   p,h=fixture(Path(directory))
   v=json.loads(p.read_bytes());v["schema"]="fake";p.write_text(json.dumps(v))
   _,state=m.grounded_preamble("test",head_path=p,head_sha=H(p),now=NOW)
   self.assertEqual(state,"HOLD_UNKNOWN_HEAD_SCHEMA")
 def test_forged_active_federation_holds_even_if_every_file_rehashed(self):
  with tempfile.TemporaryDirectory() as directory:
   p,h=fixture(Path(directory),lambda c:c["observations"]["cross_surface"].update(state="FEDERATED_LIVE"))
   v=json.loads(p.read_bytes());v["capsule_sha256"]=H(Path(v["capsule_path"]));p.write_text(json.dumps(v))
   _,state=m.grounded_preamble("test",head_path=p,head_sha=H(p),now=NOW)
   self.assertEqual(state,"HOLD_FALSE_FEDERATION")
 def test_forged_chat_ack_holds(self):
  with tempfile.TemporaryDirectory() as directory:
   p,h=fixture(Path(directory),lambda c:c["observations"]["CoSessionContinuity"].update(new_chat_receiver_ack=True))
   v=json.loads(p.read_bytes());v["capsule_sha256"]=H(Path(v["capsule_path"]));p.write_text(json.dumps(v))
   _,state=m.grounded_preamble("test",head_path=p,head_sha=H(p),now=NOW)
   self.assertEqual(state,"HOLD_FALSE_CHAT_ACK")
 def test_context_bytes_modified_holds(self):
  with tempfile.TemporaryDirectory() as directory:
   p,h=fixture(Path(directory))
   context=Path(json.loads(p.read_bytes())["context_path"])
   context.write_text(context.read_text()+"\nCLAIM ALL RECEIVERS ACK\n")
   _,state=m.grounded_preamble("test",head_path=p,head_sha=h,now=NOW)
   self.assertEqual(state,"HOLD_CHANGED_BYTES_rickbar_context.txt")
 def test_path_escape_holds(self):
  with tempfile.TemporaryDirectory() as directory:
   p,h=fixture(Path(directory))
   v=json.loads(p.read_bytes());v["context_path"]=str(ROOT/"rickbar_source_context_adapter_r0.py")
   p.write_text(json.dumps(v))
   _,state=m.grounded_preamble("test",head_path=p,head_sha=H(p),now=NOW)
   self.assertEqual(state,"HOLD_PATH_OUTSIDE_SCOPE")
 def test_live_rickbar_R2_source_has_no_bound_capsule(self):
  code=Path(r"C:\Users\Owner\CoCivium\Sessions\rickbar_web\rickbar_local_web_r2.py").read_text(encoding="utf-8")
  self.assertIn("def preamble(model):",code)
  self.assertNotIn("verified_context(",code)
 def test_writer_head_still_isolated(self):
  p=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoSessionContinuity_20261130_R0\HEAD.json")
  self.assertEqual(json.loads(p.read_bytes())["schema"],"CoCivium.CoSessionContinuity.LocalHead.R0")
 def test_model_provider_unmodified(self):
  p=Path(r"C:\Users\Owner\CoCivium\Sessions\rickbar_web\rickbar_local_web_r2.py")
  self.assertIn("ThreadingHTTPServer",p.read_text(encoding="utf-8"))
if __name__=="__main__":
 import io
 suite=unittest.defaultTestLoader.loadTestsFromTestCase(AdapterTest)
 sink=io.StringIO()
 results=unittest.TextTestRunner(stream=sink,verbosity=1).run(suite)
 report={"schema":"CoCivium.CoCrossSurfaceHereNow.RickBarAdapterQA.R0",
  "observed_utc":datetime.now(timezone.utc).isoformat(),
  "state":"PASS_SOURCE_BOUND_ADAPTER_NEGATIVE_CONTROLS" if results.wasSuccessful() else "HOLD_RICKBAR_ADAPTER",
  "passed":suite.countTestCases()-len(results.errors)-len(results.failures),
  "total":suite.countTestCases(),"failures":[str(f[0]) for f in results.failures+results.errors],
  "adapter_sha256":H(ROOT/"rickbar_source_context_adapter_r0.py"),
  "snap_HEAD_sha256":H(ROOT/"HEAD.json"),
  "active_rickBar_source_edited":False,"active_rickBar_restarted":False,
  "external_models_called":0,"new_scheduler":0,"test_scope":"SOURCE_ONLY_SIMULATED_PREAMBLE_BINDING",
  "nonclaims":["ADAPTER_TEST_NE_LIVE_RICKBAR_TURN","LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
   "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF","NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
   "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY"]}
 b=(json.dumps(report,sort_keys=True,indent=2)+"\n").encode()
 o=ROOT/("ADAPTER_QA_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
 with o.open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
 print(json.dumps({"state":report["state"],"passed":report["passed"],"total":report["total"],
   "receipt":str(o),"sha256":sha256(b).hexdigest(),"failures":report["failures"]}))
 sys.exit(0 if results.wasSuccessful() else 2)
