"""R21 composed candidate: real loopback proof, no model or heartbeat.
Run with the activity_runtime_r0 package staged as described in receipt."""
import os, sys, tempfile, pathlib, subprocess, shutil, json, hashlib, time, urllib.request, urllib.error
ROOT=pathlib.Path(__file__).resolve().parents[1]
PIN="0805f1b03db6dc800b1e5717d100cdfa1f23abeaffbce6a59dd43e4ef9393417"
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def require(ok,code):
 if not ok: raise AssertionError(code)
require(sha(ROOT/"fu_kernel.py")==PIN,"KERNEL_PIN")
LAUNCH=r'''
import socket, pathlib, uvicorn, fu_kernel as k
assert k._fu_public_work_startup()
attached=k._fu_public_activity_startup()
s=socket.socket();s.bind(("127.0.0.1",0));s.listen(64)
pathlib.Path("port.txt").write_text(str(s.getsockname()[1]))
uvicorn.Server(uvicorn.Config(k.app,log_level="critical",lifespan="off")).run(sockets=[s])
'''
checks={}
def check(name,val):checks[name]=bool(val);require(val,name)
with tempfile.TemporaryDirectory(prefix="fu-composed-") as tmp:
 root=pathlib.Path(tmp)
 for name in ("fu_kernel.py","model_output_guard.py"):shutil.copyfile(ROOT/name,root/name)
 for name in ("public_work_r0","activity_runtime_r0"):shutil.copytree(ROOT/name,root/name)
 def launch():
  (root/"port.txt").unlink(missing_ok=True)
  env=os.environ.copy();env.pop("PYTHONPATH",None);env.update(FU_DEPLOYMENT_MODE="cloud",FU_HOST_ALIAS="fixture-node",FU_OLLAMA="http://127.0.0.1:1")
  p=subprocess.Popen([sys.executable,"-c",LAUNCH],cwd=root,env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  try:
   for _ in range(150):
    if p.poll() is not None:raise RuntimeError("PROCESS_EXIT")
    if (root/"port.txt").exists():
     try:
      base="http://127.0.0.1:"+str(int((root/"port.txt").read_text()))
      with urllib.request.urlopen(base+"/health",timeout=1) as h:
       if h.status==200:return p,base
     except (ValueError,OSError):pass
    time.sleep(.05)
   raise RuntimeError("STARTUP_TIMEOUT")
  except BaseException:p.kill();p.wait();raise
 def stop(p):p.terminate();p.wait(timeout=8)
 def get(base,path):
  try:
   with urllib.request.urlopen(base+path,timeout=3) as z:return z.status,z.read()
  except urllib.error.HTTPError as e:return e.code,e.read()
 p,base=launch()
 try:
  h=json.loads(get(base,"/health")[1]);c=h["execution_context"]
  check("declared_cloud_not_attested",c["mode"]=="cloud" and c["host_identity_verified"] is False and c["independent_provider_verified"] is False)
  check("no_alias_leak",b"fixture-node" not in get(base,"/health")[1])
  w=json.loads(get(base,"/fu/work")[1]);check("incumbent_work_unchanged",w["state"]=="SOURCE_MATCH")
  code,raw=get(base,"/fu/activity");a=json.loads(raw)
  check("activity_api_matched",code==200 and a["state"]=="RECEIPT_MATCH" and a["events"][0]["proof"]["test_count"]==11)
  check("no_live_or_authority_claim",not a["runtime_currentness_verified"] and a["authority"]=="NONE")
  code,html=get(base,"/fu/activity/view");check("activity_view",code==200 and b"11 tests passed" in html)
  receipt=root/"activity_runtime_r0"/"ai"/"research"/"coallaccess-adapter-proof-r0.json"
  original=receipt.read_bytes();receipt.write_bytes(b'{"fake":"PRIVATE_SENTINEL"}')
  code,raw=get(base,"/fu/activity");a=json.loads(raw)
  check("tampered_receipt_held",code==200 and a["state"]=="HOLD" and a["events"]==[] and b"PRIVATE_SENTINEL" not in raw)
  check("work_survives_tamper",json.loads(get(base,"/fu/work")[1])["state"]=="SOURCE_MATCH")
  receipt.write_bytes(original)
 finally:stop(p)
 check("first_process_stopped",p.poll() is not None)
 module=root/"activity_runtime_r0"/"fu"/"public_activity_r0.py";module.write_bytes(module.read_bytes()+b"\n# drift")
 p,base=launch()
 try:
  check("tampered_code_not_attached",get(base,"/fu/activity")[0]==404)
  check("health_work_survive_code_hold",get(base,"/health")[0]==200 and json.loads(get(base,"/fu/work")[1])["state"]=="SOURCE_MATCH")
 finally:stop(p)
 check("second_process_stopped",p.poll() is not None)
print(json.dumps({"schema":"FU.composed-activity-startup.r0","passed":sum(checks.values()),"checks":checks,"kernel_sha256":PIN,"scope":"real isolated loopback, no model, no heartbeat, no live deployment"},indent=2))
