# SPDX-License-Identifier: GPL-3.0-only
"""One real, bounded local inference on existing public CoMystery work.
Full candidate imported in disposable directory; no main/heartbeat/listener.
Run once, not a scheduler. No personal memory or commercial calls.
"""
import asyncio,datetime as dt,hashlib,json,os,pathlib as P,runpy,sys,tempfile,time,types
import httpx
def h(b):return hashlib.sha256(b).hexdigest()
def read(p,pin):
 b=p.read_bytes()
 if h(b)!=pin:raise ValueError("PIN:"+p.name)
 return b
def pack(v):return (json.dumps(v,sort_keys=True,indent=2,ensure_ascii=True)+"\n").encode()
def put(p,b):
 with p.open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
 if p.read_bytes()!=b:raise ValueError("READBACK")
def req(ok,label):
 if not ok:raise ValueError(label)
def main():
 root=P.Path(__file__).parent;candidate=read(P.Path(sys.argv[1]),"d5be27c5a36683504bc93fd7c6b05e93a170134b2850e4a5890844129c180141")
 sources=read(root/"sources.json","2a15f541915e07821d282ad84706bf11b4b0b0860af0a83b107b546135ffaabd")
 s=json.loads(sources);wid=s["work_id"]
 pins={"bootstrap.py":"d5147c67e8a075385c6d1a3a064376246fed19c0ac54e0e073cd472bd3948f0e","cold_reader.py":"e3b8ae770e9524b96ba1a9ee10437d82c91d82a8225b98cc197e41d08a502c82","work.json":"ef399982fc0a6cedbfb38a51e8399f6eabd3733fd9cc0b49d77f1d08ac93cd26","work_frontdoor.py":"addb6725b41b6ee1a979e8f348ba201305da9c3d684d75fa1f63ebb6fd3d0e4b","work_view.py":"7a4942ec4a6fe18ab5c795803fea4cb84e0c4cdb9725664e4aaf6c6eca7921e7"}
 data={n:read(root/"public_work_r0"/n,pin) for n,pin in pins.items()}
 req(json.loads(data["work.json"])["work_id"]==wid,"WORK_ID")
 model="qwen3:14b";model_pin="bdbd181c33f2ed1b31c972991882db3cf4d192569092138a7d29e973cd9debe8"
 url="http://127.0.0.1:11434";os.environ.update(FU_OLLAMA=url,FU_MODEL=model)
 # Explicitly bound public source excerpts, not an instruction to access
 # private memory or a model-generated claim to have reopened the sources.
 question=("Research work "+wid+". Two public source excerpts follow.\nA (CoQA): "+s["source_A"]["excerpt"]+
 "\nB (FU H0): "+s["source_B"]["excerpt"]+
 "\nGive exactly three short lines beginning A:, B:, Next:. State the two distinct meanings of CoMystery without merging them; give a concrete next discriminating review step. Keep H0 optional, retain competing interpretations, grant no authority. Do not claim independent host recovery or empirical validation. Maximum 330 characters total.")
 body={"model":"fu-ephemeral","fu_retention":"NONE","stream":False,"messages":[{"role":"user","content":question}]}
 put(root/"request.json",pack(body))
 checks={};calls=[];backend={};memory_events=[];network_events=[];guard={"active":False};t=time.monotonic()
 def check(n,v):checks[n]=bool(v);req(v,n)
 state="HOLD_REAL_WORK";failure=None;response_raw=None;resident_before=[];resident_after=[]
 with httpx.Client(trust_env=False,timeout=10) as local:
  try:
   tags=local.get(url+"/api/tags");tags.raise_for_status()
   check("installed_default_model_pin",any(x.get("name")==model and x.get("digest")==model_pin for x in tags.json()["models"]))
   ps=local.get(url+"/api/ps");ps.raise_for_status();resident_before=[x["name"] for x in ps.json()["models"]]
   # Never request unload of a model already resident for another client.
   check("default_model_not_already_resident",model not in resident_before)
   with tempfile.TemporaryDirectory(prefix="FU_PublicWorkActual_") as td:
    tmp=P.Path(td);kernel=tmp/"fu_candidate.py";put(kernel,candidate)
    pub=tmp/"public_work_r0";pub.mkdir()
    for n,b in data.items():put(pub/n,b)
    mem=tmp/"memory";mem.mkdir();put(mem/"human.md",b"ISOLATED_SENTINEL_NOT_FOR_MODEL\n")
    before={p.name:h(p.read_bytes()) for p in mem.iterdir()}
    def audit(event,args):
     if not guard["active"]:return
     if event=="open" and args and isinstance(args[0],(str,bytes,os.PathLike)):
      path=os.path.normcase(os.path.abspath(os.fsdecode(args[0])))
      m=os.path.normcase(str(mem))
      if path==m or path.startswith(m+os.sep):
       memory_events.append(event);raise PermissionError("ISOLATED_MEMORY_ACCESS_BLOCKED")
     if event=="socket.connect":
      addr=args[1];network_events.append("loopback_model" if addr==("127.0.0.1",11434) else "unexpected")
      if addr!=("127.0.0.1",11434):raise PermissionError("NON_MODEL_NETWORK_BLOCKED")
     if event in ("subprocess.Popen","os.system","os.exec"):raise PermissionError("PROCESS_EFFECT_BLOCKED")
    sys.addaudithook(audit)
    # Import full exact candidate without __main__, then invoke existing
    # public startup hook. No personal directory or heartbeat startup.
    loop=asyncio.new_event_loop()
    guard["active"]=True
    try:
     ns=runpy.run_path(str(kernel),run_name="_fu_actual_work_review")
     check("full_candidate_import",ns["ROOT"]==tmp and ns["MEM"]==mem and ns["CHAT_MODEL"]==model)
     check("actual_pinned_public_hook_attached",ns["_fu_public_work_startup"]() is True)
     env=ns["ollama_chat"].__globals__
     def bounded_post(dest,*,json,timeout):
      req(dest==url+"/api/chat" and not calls and json["model"]==model,"MODEL_EFFECT_BOUNDARY")
      req(json["stream"] is False and json["think"] is False and len(json["messages"])==2 and json["messages"][1]==body["messages"][0],"PROMPT_BOUNDARY")
      req("ISOLATED_SENTINEL" not in str(json["messages"]),"MEMORY_IN_PROMPT")
      # Preserve actual kernel helper/parsing. Deliberately override backend
      # resource options for this one isolated, public work evaluation.
      payload=dict(json);payload["options"]=dict(json["options"],temperature=0,num_ctx=2048,num_predict=220,num_gpu=0,num_thread=4);payload["keep_alive"]=0
      calls.append({"endpoint":"/api/chat","model":model,"options":payload["options"],"keep_alive":0,"prompt_projection_sha256":h(__import__("json").dumps(json["messages"],ensure_ascii=True,sort_keys=True,separators=(",",":")).encode("ascii"))})
      r=local.post(dest,json=payload,timeout=100);r.raise_for_status()
      v=r.json();backend.update({k:v.get(k) for k in ("model","done","done_reason","total_duration","load_duration","prompt_eval_count","eval_count")})
      return r
     env["httpx"]=types.SimpleNamespace(post=bounded_post)
     async def once():
      async with httpx.AsyncClient(transport=httpx.ASGITransport(app=ns["app"],raise_app_exceptions=True),base_url="http://fixture.invalid",trust_env=False) as c:
       w=await c.get("/fu/work");view=await c.get("/fu/work/view")
       check("full_app_public_routes_actual_200",w.status_code==view.status_code==200 and wid in w.text and wid in view.text)
       put(root/"public_work_projection.json",w.content);put(root/"public_work_projection.html",view.content)
       r=await c.post("/fu/v1/ephemeral/chat/completions",json=body)
       check("actual_ephemeral_response_200",r.status_code==200)
       return r.content
     response_raw=loop.run_until_complete(once())
    finally:
     guard["active"]=False
     loop.close()
    put(root/"response.json",response_raw)
    v=json.loads(response_raw);reply=v["choices"][0]["message"]["content"];w=v["fu_receipt"]
    check("actual_single_model_completion",len(calls)==1 and backend.get("done") is True and backend.get("model")==model and bool(reply.strip()))
    check("response_and_prompt_witness_match",w["prompt_projection_sha256"]==calls[0]["prompt_projection_sha256"] and w["response_sha256"]==h(reply.encode("utf-8")))
    check("no_inherited_authority",w["authority"]=="NONE" and w["receiver_ack"] is False and w["requested_retention"]=="NONE" and w["backend_retention"]=="UNKNOWN")
    check("no_candidate_memory_access",not memory_events and before=={p.name:h(p.read_bytes()) for p in mem.iterdir()})
    check("no_nonmodel_network",not any(x=="unexpected" for x in network_events))
    check("public_inputs_unchanged",all(h((pub/n).read_bytes())==pin for n,pin in pins.items()))
   state="PASS_ACTUAL_LOCAL_RESPONSE__SEMANTIC_REVIEW_PENDING"
  except Exception as e:failure=type(e).__name__+":"+str(e)[:280]
  try:
   ps=local.get(url+"/api/ps");ps.raise_for_status();resident_after=[x["name"] for x in ps.json()["models"]]
  except Exception:pass
 v={"schema":"CoCivium.FU.ActualPublicWork.R0","state":state,"observed_utc":dt.datetime.now(dt.timezone.utc).isoformat(),"work_id":wid,"source_projection_sha256":h(sources),"parent_work_sha256":pins["work.json"],"candidate_sha256":h(candidate),"request_sha256":h((root/"request.json").read_bytes()),"response_sha256":h(response_raw) if response_raw else None,"checks":checks,"model_requests":calls,"backend_observation":backend,"resident_models_before":resident_before,"resident_models_after":resident_after,"elapsed_s":round(time.monotonic()-t,3),"memory_access_events":len(memory_events),"network_connect_events":network_events,"failure":failure,"scope":"Full exact candidate module import and actual pinned public-work hook, in-process ASGI, one bounded real local Ollama request if admitted. CPU-only requested, not independently hardware-verified. Backend resource options overridden, no production performance claim. No live kernel, heartbeat, personal memory, external network, independent receiver, human participant or backend retention proof. Semantic review separate; public draft unchanged."}
 raw=pack(v);put(root/"actual_receipt.json",raw)
 print(json.dumps({"receipt_sha256":h(raw),**v,"reply":json.loads(response_raw)["choices"][0]["message"]["content"] if response_raw else None}))
 if state!="PASS_ACTUAL_LOCAL_RESPONSE__SEMANTIC_REVIEW_PENDING":raise SystemExit(4)
if __name__=="__main__":main()
