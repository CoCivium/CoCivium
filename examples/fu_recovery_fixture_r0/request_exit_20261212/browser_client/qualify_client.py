# SPDX-License-Identifier: GPL-3.0-only
"""Serve exact extracted R2 routes in a disposable loopback fixture, never personal FU.
Usage: python -I -B qualify_client.py R2_DIR
Existing FastAPI/Uvicorn/HTTPX, Node and Puppeteer required. Browser executable
paths supplied via FU_EDGE_EXE, FU_FIREFOX_EXE and optional FU_PUPPETEER.
"""
import pathlib as P,hashlib,json,os,sys,runpy,tempfile,socket,threading,time,asyncio,subprocess
from fastapi.responses import HTMLResponse,JSONResponse,RedirectResponse,Response
import uvicorn
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,expected):
 b=p.read_bytes()
 if sha(b)!=expected:raise ValueError("PIN:"+p.name)
 return b
def main():
 p=P.Path(__file__).parent;r=P.Path(sys.argv[1])
 html=pin(p/"client.html","77375993d8e8b2cc78a6d742bdc857f12f1d8da944f2e220993e3babe750ed5e")
 candidate=pin(r/"fu_candidate.py.txt","553579896b87f4d8053fed79dbda331cb4d572387683cc55404c7bfb80522de1")
 pin(r/"qualify.py","c8f3340deff3865e6d260f5fe91e452adc00c9d334bc1903d38c86f12ed95aa6")
 pin(r/"qualification.json","01df34d5e6823f09a77d00166570faf7a2876f112a266750672849a534cab9de")
 ns=runpy.run_path(str(r/"qualify.py"));build=ns["build_app"]
 with tempfile.TemporaryDirectory(prefix="FU_ClientFixture_") as td:
  root=P.Path(td);app,calls=build(candidate,root)
  state={"mode":"normal","attempts":0,"legacy":0}
  @app.get("/")
  async def page():
   return HTMLResponse(html,headers={"Cache-Control":"no-store","Content-Security-Policy":"default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; img-src data:; base-uri 'none'; form-action 'none'; frame-ancestors 'none'","Referrer-Policy":"no-referrer"})
  @app.get("/qa/status")
  async def status():
   return {"attempts":state["attempts"],"legacy":state["legacy"],"calls":[x[0] for x in calls],"files":len(list(root.iterdir()))}
  @app.post("/qa/mode")
  async def mode(req:ns["Request"]):
   body=await req.json();v=body.get("mode")
   if v not in ("normal","missing","wrong_mode","response_digest","projection_digest","redirect","unavailable","too_large","bad_json","markup","delayed"):return JSONResponse({"error":"fixture mode"},status_code=400)
   state["mode"]=v;return {"fixture":v}
  @app.middleware("http")
  async def fault(req,call_next):
   path=req.url.path
   if path=="/v1/chat/completions" and req.method=="POST":state["legacy"]+=1
   if path!="/fu/v1/ephemeral/chat/completions" or req.method!="POST":return await call_next(req)
   state["attempts"]+=1;v=state["mode"]
   if v=="redirect":return RedirectResponse("/v1/chat/completions",status_code=307)
   if v=="unavailable":return JSONResponse({"error":"fictional unavailable"},status_code=404)
   if v=="too_large":return Response(b" "*262145,media_type="application/json")
   if v=="bad_json":return Response(b"{",media_type="application/json")
   response=await call_next(req)
   if v=="normal":return response
   if response.status_code!=200:return response
   raw=b"".join([b async for b in response.body_iterator]);j=json.loads(raw)
   if v=="missing":j.pop("fu_receipt",None)
   elif v=="wrong_mode":j["fu_receipt"]["requested_retention"]="SAVE"
   elif v=="response_digest":j["fu_receipt"]["response_sha256"]="0"*64
   elif v=="projection_digest":j["fu_receipt"]["prompt_projection_sha256"]="0"*64
   elif v=="markup":
    s="<img src=x onerror=window.__fixtureExecuted=1>"
    j["choices"][0]["message"]["content"]=s;j["fu_receipt"]["response_sha256"]=sha(s.encode())
   elif v=="delayed":await asyncio.sleep(1.2)
   return JSONResponse(j)
  sock=socket.socket(socket.AF_INET,socket.SOCK_STREAM);sock.bind(("127.0.0.1",0));sock.listen(64)
  port=sock.getsockname()[1]
  server=uvicorn.Server(uvicorn.Config(app,host="127.0.0.1",port=port,access_log=False,log_level="error",lifespan="off"))
  thread=threading.Thread(target=server.run,kwargs={"sockets":[sock]},daemon=True);thread.start()
  try:
   for _ in range(200):
    if server.started:break
    if not thread.is_alive():raise ValueError("SERVER_START")
    time.sleep(.05)
   if not server.started:raise ValueError("SERVER_START_TIMEOUT")
   z=subprocess.run([os.environ.get("FU_NODE","node"),str(p/"browser_qa.cjs"),"http://127.0.0.1:"+str(port)],capture_output=True,text=True,encoding="utf8",timeout=110)
   try:j=json.loads(z.stdout.strip().splitlines()[-1])
   except Exception:j={"state":"HOLD_BROWSER_OUTPUT","error":z.stderr[-800:]}
   j["exit_code"]=z.returncode
   j["server_final"]={"attempts":state["attempts"],"legacy":state["legacy"],"memory_files":len(list(root.iterdir())),"helper_calls":[x[0] for x in calls]}
  finally:
   server.should_exit=True;thread.join(8);sock.close()
   if thread.is_alive():raise ValueError("FIXTURE_SHUTDOWN_UNVERIFIED")
 j["source_sha256"]=sha(html);j["r2_candidate_sha256"]=sha(candidate)
 j["browser_qa_sha256"]=sha((p/"browser_qa.cjs").read_bytes())
 j["harness_sha256"]=sha(P.Path(__file__).read_bytes())
 j["checks_total"]=len(j.get("checks",{}));j["checks_passed"]=sum(j.get("checks",{}).values())
 b=(json.dumps(j,sort_keys=True,indent=2)+"\n").encode()
 with (p/"qualification.json").open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
 print(json.dumps({"receipt_sha256":sha(b),**j}))
 if j["exit_code"]!=0 or j["state"]!="PASS_PERSONAL_EPHEMERAL_CLIENT_BROWSER_TCP_FIXTURE" or not j.get("checks") or not all(j["checks"].values()):raise SystemExit(4)
if __name__=="__main__":main()
