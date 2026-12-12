# SPDX-License-Identifier: GPL-3.0-only
"""Rebind previous FU request-exit donor and exercise actual FastAPI/HTTPX ASGI.
Usage: python -I -B qualify.py CURRENT_KERNEL PRIOR_KERNEL PRIOR_DONOR [--emit]
Synthetic helpers only; no personal kernel import, real inference or listener.
"""
import argparse,ast,asyncio,difflib,hashlib,json,pathlib,time,types,uuid,os,tempfile,runpy
import fastapi,httpx,starlette
from fastapi import FastAPI,Request
from fastapi.responses import JSONResponse,StreamingResponse
P=pathlib.Path
def sha(b):return hashlib.sha256(b).hexdigest()
def require(ok,label):
    if not ok:raise ValueError(label)
CURRENT="d7e76902cf60a511dc56da445c711c3e7da076316b15b7037a1dcb18ae60f38e"
PRIOR="a53f3c3aa7bdf011ce4fee99f66e59dac64149f0c541e25ff79fd457a4a12fcf"
DONOR="afb0747edfcdc13866e235668ca323f3ce182f1fb48882dc49cf853559169aa9"
BLOB="c614ab6c510ca44338d3e08f3ebb7a064599ad1b"
def node(b,name):
    return next(n for n in ast.parse(b).body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name==name)
def compose(raw,prior,donor):
    require(sha(raw)==CURRENT and sha(prior)==PRIOR and sha(donor.read_bytes())==DONOR,"SOURCE_PIN")
    require(hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==BLOB,"BLOB_PIN")
    require(ast.dump(node(raw,"chat"))==ast.dump(node(prior,"chat")),"CHAT_DRIFT")
    # Reuse the exact prior donor's tested composition, changing only its
    # source pin after verifying the incumbent chat AST is unchanged.
    ns=runpy.run_path(str(donor));fn=ns["compose"];fn.__globals__["PIN"]=BLOB
    base=fn(raw).decode("utf8")
    anchor='@app.post("/v1/chat/completions")\nasync def chat(req: Request):\n    body = await req.json()\n'
    require(base.count(anchor)==1,"ROUTE_ANCHOR")
    replacement='''@app.post("/v1/chat/completions")
async def chat(req: Request):
    body = await req.json()
    if type(body) is dict and body.get("model") == "fu-ephemeral":
        return JSONResponse({"error": {"message": "fu-ephemeral requires the dedicated /fu/v1/ephemeral/chat/completions endpoint."}}, status_code=400)
    return await _chat_body(body)

def _unique_request_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key.")
        result[key] = value
    return result

def _reject_request_constant(value):
    raise ValueError("Unsupported JSON constant.")

@app.post("/fu/v1/ephemeral/chat/completions")
async def ephemeral_chat(req: Request):
    # Separate route identity prevents a stripped optional field from
    # selecting the incumbent retaining behavior. Never fall back.
    if req.headers.get("content-type", "").split(";", 1)[0].strip().lower() != "application/json":
        return JSONResponse({"error": {"message": "Expected application/json."}}, status_code=415)
    raw = bytearray()
    try:
        async for chunk in req.stream():
            if len(raw) + len(chunk) > 131072:
                return JSONResponse({"error": {"message": "Ephemeral request body exceeds 131072 bytes."}}, status_code=413)
            raw.extend(chunk)
        body = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_request_pairs,
                          parse_constant=_reject_request_constant)
    except (ValueError, UnicodeError, RecursionError):
        return JSONResponse({"error": {"message": "Invalid or ambiguous JSON."}}, status_code=400)
    if type(body) is not dict or body.get("model") != "fu-ephemeral" or body.get("fu_retention") != "NONE":
        return JSONResponse({"error": {"message": "Explicit fu-ephemeral model and fu_retention NONE required; no fallback."}}, status_code=400)
    return await _chat_body(body)

async def _chat_body(body):
'''
    s=base.replace(anchor,replacement)
    # Label the witness with the requested mode, not a guarantee about backend.
    anchor2='            "schema": "CoCivium.FU.RequestObservation.R0",'
    require(s.count(anchor2)==1,"RECEIPT_ANCHOR")
    s=s.replace(anchor2,anchor2+'\n            "requested_retention": "NONE",')
    b=s.encode("utf8");compile(b,"fu_kernel_candidate.py","exec")
    changed={"chat","ephemeral_chat","_unique_request_pairs","_reject_request_constant","_chat_body"}
    def other(x):return [ast.dump(n) for n in ast.parse(x).body if not (isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name in changed)]
    require(other(raw)==other(b),"UNRELATED_AST_CHANGE")
    return b

def build_app(raw,root):
    app=FastAPI();calls=[]
    def prompt(t):calls.append(("memory_read",t));return "Synthetic inherited memory"
    def model(m,c):
        calls.append(("model",m,c))
        if c[-1]["content"]=="Synthetic failure":raise RuntimeError("Synthetic model failure")
        return "Synthetic reply; Not claimed: verification."
    def write(*a,**kw):calls.append(("disk_receipt",));(root/"receipt.txt").write_text("synthetic")
    def log(*a):calls.append(("disk_turn",));(root/"turn.txt").write_text("synthetic")
    def read(*a):calls.append(("file_read",));return "Synthetic world"
    def learn(*a):raise ValueError("Do not launch actual learner")
    class Thread:
        def __init__(self,**kw):pass
        def start(self):calls.append(("learning_started",))
    ns={"app":app,"Request":Request,"JSONResponse":JSONResponse,"StreamingResponse":StreamingResponse,
        "json":json,"uuid":uuid,"time":time,"threading":types.SimpleNamespace(Thread=Thread),
        "CHAT_MODEL":"fictional-local-model","system_prompt":prompt,"ollama_chat":model,
        "log_turn":log,"write_receipt":write,"_read":read,"learn":learn}
    names={"chat","ephemeral_chat","_unique_request_pairs","_reject_request_constant","_chat_body"}
    nodes=[n for n in ast.parse(raw).body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name in names]
    exec(compile(ast.Module(body=nodes,type_ignores=[]),"exact_route_fixture","exec"),ns)
    return app,calls
async def run(raw,nb):
    checks={}
    def check(n,v):checks[n]=bool(v);require(v,n)
    legacy="/v1/chat/completions";ep="/fu/v1/ephemeral/chat/completions"
    base={"model":"fu","messages":[{"role":"user","content":"Fictional research question."}]}
    good=dict(base,model="fu-ephemeral",fu_retention="NONE")
    with tempfile.TemporaryDirectory(prefix="FU_ASGI_") as td:
        root=P(td);oldroot=root/"original";oldroot.mkdir();newroot=root/"candidate";newroot.mkdir()
        old,oc=build_app(raw,oldroot);app,calls=build_app(nb,newroot)
        def snapshot():return {p.name:sha(p.read_bytes()) for p in newroot.iterdir()}
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=old,raise_app_exceptions=False),base_url="http://fixture.invalid",trust_env=False) as c:
            original=await c.post(legacy,json=base)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app,raise_app_exceptions=False),base_url="http://fixture.invalid",trust_env=False) as c:
            r=await c.post(legacy,json=base)
            check("incumbent_ordinary_response",r.status_code==original.status_code==200 and r.json()["choices"]==original.json()["choices"])
            check("incumbent_ordinary_helpers",calls==oc and [x[0] for x in calls]==["memory_read","model","disk_turn","disk_turn","file_read","disk_receipt","learning_started"])
            oldfiles=snapshot();check("ordinary_fixture_disk_effects_observed",set(oldfiles)=={"receipt.txt","turn.txt"})
            calls.clear()
            r=await c.post(ep,json=good);j=r.json();w=j["fu_receipt"]
            check("dedicated_json_real_framework",r.status_code==200 and r.headers["content-type"].startswith("application/json"))
            check("ephemeral_only_model_helper",[x[0] for x in calls]==["model"])
            convo=calls[0][2]
            check("no_inherited_memory_in_prompt","Synthetic inherited memory" not in convo[0]["content"] and convo[1:]==good["messages"])
            check("prompt_projection_pin",w["prompt_projection_sha256"]==sha(json.dumps(convo,ensure_ascii=True,sort_keys=True,separators=(",",":")).encode("ascii")))
            check("response_pin",w["response_sha256"]==sha(j["choices"][0]["message"]["content"].encode()))
            check("witness_limits",w["requested_retention"]=="NONE" and w["backend_retention"]=="UNKNOWN" and w["authority"]=="NONE" and w["receiver_ack"] is False)
            check("ephemeral_disk_unchanged",snapshot()==oldfiles)
            calls.clear()
            r=await c.post(ep,json=dict(good,stream=True))
            lines=[x[6:] for x in r.text.splitlines() if x.startswith("data: ")]
            events=[json.loads(x) for x in lines[:-1]]
            check("real_sse_content_type",r.status_code==200 and r.headers["content-type"].startswith("text/event-stream"))
            check("real_sse_receipt_and_done",lines[-1]=="[DONE]" and len(events)==2 and events[-1]["fu_receipt"]==w)
            check("sse_response_pin",sha(events[0]["choices"][0]["delta"]["content"].encode())==w["response_sha256"])
            check("sse_no_retention",[x[0] for x in calls]==["model"] and snapshot()==oldfiles)
            calls.clear()
            r=await c.post(legacy,json=dict(base,fu_retention="NONE"))
            check("previous_explicit_none_path_preserved",r.status_code==200 and r.json()["fu_receipt"]==w and [x[0] for x in calls]==["model"])
            # Model marker surviving an accidental path rewrite must not
            # silently invoke legacy retention, even if NONE survives too.
            tests=[
                ("stripped_retention",ep,{k:v for k,v in good.items() if k!="fu_retention"},400),
                ("stripped_model",ep,{k:v for k,v in good.items() if k!="model"},400),
                ("both_markers_stripped",ep,base,400),
                ("wrong_mode",ep,dict(good,fu_retention="SAVE"),400),
                ("null_mode",ep,dict(good,fu_retention=None),400),
                ("wrong_model",ep,dict(good,model="fu"),400),
                ("path_rewritten",legacy,good,400),
                ("path_and_field_rewritten",legacy,dict(base,model="fu-ephemeral"),400),
                ("oversized_content",ep,dict(good,messages=[{"role":"user","content":"x"*16001}]),400),
                ("wrong_role",ep,dict(good,messages=[{"role":"system","content":"x"}]),400),
                ("wrong_stream_type",ep,dict(good,stream="true"),400),
                ("nonobject",ep,[],400)
            ]
            for label,path,body,status in tests:
                calls.clear();r=await c.post(path,json=body)
                check("hold_"+label,r.status_code==status and not calls and snapshot()==oldfiles)
            goodraw=json.dumps(good).encode()
            bads=[
                ("duplicate_mode",b'{"fu_retention":"SAVE",'+goodraw[1:],400),
                ("escaped_duplicate_mode",b'{"fu_retent\\u0069on":"SAVE",'+goodraw[1:],400),
                ("nested_duplicate",goodraw.replace(b'"content":',b'"content":"other","content":'),400),
                ("nonfinite",goodraw[:-1]+b',"extra":NaN}',400),
                ("invalid_utf8",b"\xff"+goodraw,400),
                ("bom",b"\xef\xbb\xbf"+goodraw,400),
                ("malformed",b"{",400),
                ("body_cap",b" "*131073,413)
            ]
            for label,b,status in bads:
                calls.clear();r=await c.post(ep,content=b,headers={"Content-Type":"application/json"})
                check("hold_"+label,r.status_code==status and not calls and snapshot()==oldfiles)
            calls.clear();r=await c.post(ep,content=goodraw,headers={"Content-Type":"text/plain"})
            check("hold_media_type",r.status_code==415 and not calls)
            # Actual streaming request body reaches the Starlette cap.
            async def large():
                for _ in range(3):yield b" "*65536
            calls.clear();r=await c.post(ep,content=large(),headers={"Content-Type":"application/json"})
            check("streamed_body_cap",r.status_code==413 and not calls and snapshot()==oldfiles)
            calls.clear();r=await c.post(ep,json=dict(good,messages=[{"role":"user","content":"Synthetic failure"}]))
            check("model_failure_no_disk_or_witness",r.status_code==500 and [x[0] for x in calls]==["model"] and snapshot()==oldfiles and "fu_receipt" not in r.text)
            calls.clear()
            # Distinct ephemeral and ordinary requests sharing one ASGI app.
            responses=await asyncio.gather(c.post(ep,json=good),c.post(ep,json=dict(good,stream=True)))
            check("two_ephemeral_requests_no_memory",all(x.status_code==200 for x in responses) and [x[0] for x in calls]==["model","model"] and snapshot()==oldfiles)
            check("guest_not_advertised_by_fixture",not any(x.path=="/fu/memory" for x in app.routes))
    return checks
def main():
    p=argparse.ArgumentParser();p.add_argument("current",type=P);p.add_argument("prior",type=P);p.add_argument("donor",type=P);p.add_argument("--emit",action="store_true");a=p.parse_args()
    raw=a.current.read_bytes();nb=compose(raw,a.prior.read_bytes(),a.donor)
    checks=asyncio.run(run(raw,nb));checks["prior_chat_ast_exact"]=True;checks["all_other_ast_preserved"]=True
    patch="".join(difflib.unified_diff(raw.decode().splitlines(True),nb.decode().splitlines(True),fromfile="a/fu/fu_kernel.py",tofile="b/fu/fu_kernel.py")).encode()
    if a.emit:
        for name,b in [("candidate.patch",patch),("fu_candidate.py.txt",nb)]:
            f=P(__file__).with_name(name)
            with f.open("xb") as x:x.write(b);x.flush();os.fsync(x.fileno())
            require(f.read_bytes()==b,"WRITE_READBACK")
    import sys
    print(json.dumps({"schema":"CoCivium.FU.EphemeralASGIQualification.R2","state":"PASS_DEDICATED_EPHEMERAL_ASGI_FIXTURE__OWNER_REVIEW_HELD","parent_blob":BLOB,"parent_sha256":sha(raw),"prior_donor_sha256":DONOR,"candidate_sha256":sha(nb),"patch_sha256":sha(patch),"versions":{"python":sys.version.split()[0],"fastapi":fastapi.__version__,"httpx":httpx.__version__,"starlette":starlette.__version__},"checks":checks,"passed":sum(checks.values()),"total":len(checks),"actual_model_calls":0,"network_calls":0,"scope":"Actual FastAPI/Starlette request parsing, ASGITransport JSON/SSE response serialization, synthetic helpers and disposable file witness. In-process ASGI, not TCP/browser, full app import, real model or independent host. Previous explicit NONE legacy route preserved; dedicated endpoint requires both markers. A client losing endpoint AND markers can still use retaining legacy route. Backend retention unknown. No runtime change, security/privacy guarantee, deployment or independent acceptance."},sort_keys=True))
if __name__=="__main__":main()
