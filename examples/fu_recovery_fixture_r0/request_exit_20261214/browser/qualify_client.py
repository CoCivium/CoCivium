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
 html=pin(p/"client.html","e444e932cb5698fbb47a6591763e02de74d351b6b96c7285b7d785fc3cc70b7d")
 candidate=pin(r/"fu_candidate.py.txt","d5be27c5a36683504bc93fd7c6b05e93a170134b2850e4a5890844129c180141")
 pin(r/"qualify.py","c8f3340deff3865e6d260f5fe91e452adc00c9d334bc1903d38c86f12ed95aa6")
 pin(r/"qualification.json","9a00cdc02c04a1d3797eee1eae13761129023437fb575ba9cea2c7a225edc382")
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
   if v not in ("normal","missing","wrong_mode","response_digest","projection_digest","redirect","unavailable","too_large","bad_json","duplicate_response","escaped_duplicate","nested_duplicate","nonfinite","bad_utf8","bom","deep_json","wrong_media_type","blank_model","markup","delayed"):return JSONResponse({"error":"fixture mode"},status_code=400)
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
   elif v=="duplicate_response":return Response(b'{"model":"legacy",'+raw[1:],media_type="application/json")
   elif v=="escaped_duplicate":return Response(b'{"\\u006dodel":"legacy",'+raw[1:],media_type="application/json")
   elif v=="nested_duplicate":
    changed=raw.replace(b'"requested_retention":"NONE"',b'"requested_retention":"SAVE","requested_retention":"NONE"')
    if changed==raw:raise ValueError("DUPLICATE_FIXTURE_ANCHOR")
    return Response(changed,media_type="application/json")
   elif v=="nonfinite":return Response(raw[:-1]+b',"extra":1e999}',media_type="application/json")
   elif v=="bad_utf8":return Response(b'\xff'+raw,media_type="application/json")
   elif v=="bom":return Response(b'\xef\xbb\xbf'+raw,media_type="application/json")
   elif v=="deep_json":return Response(raw[:-1]+b',"extra":'+b'['*40+b'0'+b']'*40+b'}',media_type="application/json")
   elif v=="wrong_media_type":return Response(raw,media_type="application/jsonp")
   elif v=="blank_model":j["fu_receipt"]["model"]=" "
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
