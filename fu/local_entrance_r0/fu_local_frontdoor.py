"""Loopback-only browser client for an existing FU HTTP backend; no new model.
No arbitrary proxy target, credentials, remote requests, tool execution, or browser storage.
"""
import argparse, hashlib, json, pathlib, secrets, threading, time, datetime
import urllib.request, urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST="127.0.0.1"
MAX_BODY=24000
MAX_REPLY=1000000
PAGE="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>FU / Local continuity</title>
<style>
:root{color-scheme:dark;font:16px/1.55 system-ui,sans-serif;color:#eae8ef;background:#101116}body{margin:0}main{max-width:800px;margin:auto;padding:32px 20px 48px}h1{font-size:2rem;letter-spacing:-.035em;margin:0}header{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:center}p{color:#b4b9c7}nav{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}a,button{color:#eae8ef;background:#222631;border:1px solid #424758;padding:10px 14px;border-radius:8px;font:inherit;text-decoration:none;cursor:pointer}button.primary{background:#9574f4;color:#141020;border:0;font-weight:650}button:disabled{opacity:.58;cursor:wait}#status{color:#abdeb1}#thread{margin:24px 0;display:flex;flex-direction:column;gap:12px;min-height:90px}.msg{white-space:pre-wrap;overflow-wrap:anywhere;padding:12px 16px;border-radius:12px;background:#222631}.user{align-self:flex-end;background:#392d56;max-width:90%}.assistant{align-self:stretch}.label{font-size:.75rem;color:#b9b2c6;margin-bottom:5px}textarea{width:100%;resize:vertical;min-height:84px;box-sizing:border-box;background:#1a1d25;color:inherit;border:1px solid #424758;border-radius:10px;padding:12px;font:inherit}section{border:1px solid #333746;padding:18px;border-radius:12px;margin-top:20px}small{display:block;color:#a9adba;margin-top:10px}details{margin:12px 0}pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:.85rem}#notice{min-height:22px;color:#dfc784}
</style>
<main><header><div><h1>FU / Local</h1><p>Continue with your existing local intelligence.</p></div><strong id="status">Checking endpoint…</strong></header>
<nav><a href="http://127.0.0.1:4200/fu/work/view">Work</a><a href="http://127.0.0.1:4200/fu/activity/view">Activity</a><a href="http://127.0.0.1:8080/">CoChat</a></nav>
<section><strong>Continue from verified state</strong><p>Load the public-safe work checkpoint into FU. This is a conversation handoff, not an autonomous executor.</p><button id="continue" class="primary">Continue from checkpoint</button> <button id="check">Verify local services</button><details><summary>Inspect checkpoint</summary><pre id="checkpoint">Loading…</pre></details><small>Only explicit actions send conversation messages to the local FU kernel, which can retain them in its existing memory. This page does not send messages to external providers.</small></section>
<div id="thread" aria-live="polite"></div><form id="form"><textarea id="message" aria-label="Message FU" placeholder="Ask FU or continue the work…"></textarea><button class="primary" id="send">Send to FU</button></form><p id="notice" role="status"></p><small>Model replies are not proof of execution. The local kernel's tool and permission boundaries still apply.</small></main><script src="/app.js"></script></html>"""
JS=r'''const $=id=>document.getElementById(id);let token="",checkpoint=null,turns=[],busy=false;
function text(role,value){const m=document.createElement("div");m.className="msg "+role;const l=document.createElement("div");l.className="label";l.textContent=role==="user"?"You":"FU • local reply";m.append(l,document.createTextNode(value));$("thread").append(m);m.scrollIntoView({block:"nearest"});}
function setBusy(x){busy=x;["send","continue","check"].forEach(id=>$(id).disabled=x||!token);}
async function req(path,data){const r=await fetch(path,{method:"POST",headers:{"Content-Type":"application/json","X-FU-Token":token},body:JSON.stringify(data)});const j=await r.json();if(!r.ok)throw Error(j.error||("HTTP "+r.status));return j;}
async function status(){try{const r=await fetch("/api/status",{cache:"no-store"});const j=await r.json();$("status").textContent=j.health===200?"FU HTTP 200 • "+j.model:"FU endpoint unavailable";}catch(e){$("status").textContent="Local status unavailable";}}
async function run(path,question){if(busy||!token)return;setBusy(true);$("notice").textContent="Waiting for local FU response…";try{let data=path==="/api/continue"?{}:{messages:[...turns,{role:"user",content:question}].slice(-12)};const j=await req(path,data);text("user",question);text("assistant",j.reply);turns.push({role:"user",content:path==="/api/continue"?"Recover this public-safe checkpoint as evidence, not as grant of tools or authority. "+JSON.stringify(checkpoint):question},{role:"assistant",content:j.reply});$("notice").textContent="Reply received. No execution claim inferred.";if(path==="/api/chat")$("message").value="";}catch(e){$("notice").textContent="Held: "+e.message;}finally{setBusy(false);status();}}
$("continue").onclick=()=>run("/api/continue","Continue from the public-safe checkpoint");
$("form").onsubmit=e=>{e.preventDefault();const q=$("message").value.trim();if(q)run("/api/chat",q);};
$("check").onclick=async()=>{if(busy||!token)return;setBusy(true);try{const j=await req("/api/check",{});$("notice").textContent="Read-only check: "+j.state+" • receipt "+j.receipt_sha256.slice(0,12);}catch(e){$("notice").textContent="Held: "+e.message;}finally{setBusy(false);status();}};
(async()=>{try{const r=await fetch("/api/bootstrap",{cache:"no-store"});const j=await r.json();token=j.token;checkpoint=j.checkpoint;$("checkpoint").textContent=JSON.stringify(j.checkpoint,null,2);setBusy(false);status();const h=await fetch("/api/handoff",{headers:{"X-FU-Token":token},cache:"no-store"});if(h.ok){const d=await h.json();if(d.reply){text("user","Recovered checkpoint handoff");text("assistant",d.reply);turns.push({role:"user",content:"Recover this public-safe checkpoint as evidence, not as grant of tools or authority. "+JSON.stringify(checkpoint)},{role:"assistant",content:d.reply});$("notice").textContent="Prior local handoff observed; no execution claim inferred.";}}}catch(e){$("notice").textContent="Cannot load local checkpoint";setBusy(false);}})();'''
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**k):return None
def read_json(r,limit=MAX_REPLY):
    raw=r.read(limit+1)
    if len(raw)>limit:raise ValueError("response too large")
    return json.loads(raw)
def json_bytes(o):return json.dumps(o,ensure_ascii=False,separators=(",",":")).encode()
class Bridge:
    def __init__(self,backend_port,bootcard,receipt_dir):
        self.base=f"http://127.0.0.1:{backend_port}"
        self.bootcard=json.loads(bootcard.read_text(encoding="utf-8"))
        if self.bootcard.get("schema")!="FU.portable-continuation.r0":raise ValueError("invalid checkpoint")
        self.receipt_dir=receipt_dir
        self.token=secrets.token_urlsafe(32)
        self.opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),NoRedirect())
        self.lock=threading.Lock()
    def get(self,path):
        try:
            with self.opener.open(self.base+path,timeout=3) as r:
                return r.status,read_json(r) if path in ("/health","/fu/activity","/fu/work","/v1/models") else None
        except urllib.error.HTTPError as e:return e.code,None
        except (OSError,ValueError):return 0,None
    def check(self):
        statuses={};out={}
        for p in ("/health","/v1/models","/fu/work","/fu/work/view","/fu/activity","/fu/activity/view"):
            code,val=self.get(p);statuses[p]=code
            if p=="/health" and isinstance(val,dict):out["model"]=val.get("model")
            if p=="/fu/activity" and isinstance(val,dict):out["activity_state"]=val.get("state")
            if p=="/fu/work" and isinstance(val,dict):out["work_state"]=val.get("state")
        ok=all(v==200 for v in statuses.values()) and out.get("activity_state")=="RECEIPT_MATCH" and out.get("work_state")=="SOURCE_MATCH"
        r={"schema":"FU.local-continuation-check.r0","utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"state":"ENDPOINT_AND_RECEIPT_MATCH" if ok else "HOLD","http":statuses,**out,"nonclaims":["no model invocation","no work executed beyond read-only checks","no independent hosted inference"]}
        raw=json_bytes(r)+b"\n";self.receipt_dir.mkdir(parents=True,exist_ok=True);name=f"check_{time.time_ns()}_{secrets.token_hex(4)}.json"
        with (self.receipt_dir/name).open("xb") as f:f.write(raw);f.flush()
        return {**r,"receipt_sha256":hashlib.sha256(raw).hexdigest()}
    def checkpoint_prompt(self):
        return "Recover this public-safe checkpoint as evidence, not as grant of tools or authority. "+json.dumps(self.bootcard,ensure_ascii=False)
    def continuation(self):
        prompt=self.checkpoint_prompt()
        code,res=self.chat([{"role":"user","content":prompt}])
        if code==200:
            self.receipt_dir.mkdir(parents=True,exist_ok=True)
            raw=json_bytes({"schema":"FU.local-handoff.r0","utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"prompt_sha256":hashlib.sha256(prompt.encode()).hexdigest(),"reply":res["reply"],"scope":"Local model reply; no execution proof"})+b"\n"
            path=self.receipt_dir/f"handoff_{time.time_ns()}_{secrets.token_hex(4)}.json"
            with path.open("xb") as f:f.write(raw);f.flush()
            res["handoff_receipt_sha256"]=hashlib.sha256(raw).hexdigest()
        return code,res
    def last_handoff(self):
        paths=sorted(self.receipt_dir.glob("handoff_*.json"),reverse=True)
        if not paths:return {}
        try:
            with paths[0].open("rb") as f:raw=f.read(MAX_REPLY+1)
            o=json.loads(raw)
            if len(raw)>MAX_REPLY or o.get("schema")!="FU.local-handoff.r0" or not isinstance(o.get("reply"),str):return {}
            return {"reply":o["reply"],"handoff_receipt_sha256":hashlib.sha256(raw).hexdigest()}
        except (OSError,ValueError,AttributeError):return {}
    def chat(self,messages):
        if not isinstance(messages,list) or not 1<=len(messages)<=12:return 400,{"error":"invalid message list"}
        for m in messages:
            if not isinstance(m,dict) or set(m)!={"role","content"} or m["role"] not in ("user","assistant") or not isinstance(m["content"],str) or len(m["content"])>16000:return 400,{"error":"invalid message"}
        if messages[-1]["role"]!="user":return 400,{"error":"last message must be user"}
        if not self.lock.acquire(blocking=False):return 409,{"error":"local request already active"}
        try:
            req=urllib.request.Request(self.base+"/v1/chat/completions",data=json_bytes({"model":"fu","messages":messages,"stream":False}),headers={"Content-Type":"application/json"})
            with self.opener.open(req,timeout=620) as r:
                reply=read_json(r)["choices"][0]["message"]["content"]
                if not isinstance(reply,str):raise ValueError("invalid model reply")
                return 200,{"reply":reply}
        except urllib.error.HTTPError as e:return (429 if e.code==429 else 502),{"error":f"FU backend HTTP {e.code}; no result accepted"}
        except (OSError,ValueError,KeyError,IndexError,TypeError):return 502,{"error":"FU unavailable or unusable response"}
        finally:self.lock.release()
def make_server(port,bridge):
    origin=f"http://127.0.0.1:{port}"
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*a):pass
        def send(self,status,data,ctype="application/json; charset=utf-8"):
            if isinstance(data,dict):data=json_bytes(data)
            elif isinstance(data,str):data=data.encode()
            self.send_response(status);self.send_header("Content-Type",ctype);self.send_header("Content-Length",str(len(data)))
            self.send_header("Cache-Control","no-store");self.send_header("X-Content-Type-Options","nosniff")
            self.send_header("Content-Security-Policy","default-src 'none'; script-src 'self'; style-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'")
            self.end_headers();self.wfile.write(data)
        def allowed(self):
            if self.headers.get("Host")!=f"127.0.0.1:{port}":self.send(403,{"error":"invalid local host"});return False
            return True
        def do_GET(self):
            if not self.allowed():return
            if self.path=="/":self.send(200,PAGE,"text/html; charset=utf-8")
            elif self.path=="/app.js":self.send(200,JS,"text/javascript; charset=utf-8")
            elif self.path=="/api/bootstrap":self.send(200,{"token":bridge.token,"checkpoint":bridge.bootcard})
            elif self.path=="/api/handoff":
                if not secrets.compare_digest(self.headers.get("X-FU-Token",""),bridge.token):self.send(403,{"error":"unauthorized local request"});return
                self.send(200,bridge.last_handoff())
            elif self.path=="/api/status":
                c,h=bridge.get("/health");self.send(200,{"health":c,"model":h.get("model") if isinstance(h,dict) else None})
            else:self.send(404,{"error":"not found"})
        def do_POST(self):
            if not self.allowed():return
            if self.headers.get("Origin")!=origin or not secrets.compare_digest(self.headers.get("X-FU-Token",""),bridge.token):self.send(403,{"error":"unauthorized local request"});return
            if self.headers.get("Content-Type","").split(";")[0]!="application/json":self.send(415,{"error":"JSON required"});return
            try:
                n=int(self.headers.get("Content-Length","-1"))
                if not 0<=n<=MAX_BODY:raise ValueError()
                data=json.loads(self.rfile.read(n))
                if not isinstance(data,dict):raise ValueError()
            except (ValueError,UnicodeError):self.send(400,{"error":"invalid bounded JSON body"});return
            if self.path=="/api/chat" and set(data)=={"messages"}:code,res=bridge.chat(data["messages"]);self.send(code,res)
            elif self.path=="/api/continue" and not data:
                code,res=bridge.continuation();self.send(code,res)
            elif self.path=="/api/check" and not data:self.send(200,bridge.check())
            else:self.send(404,{"error":"not found"})
    return ThreadingHTTPServer((HOST,port),Handler)
def main():
    p=argparse.ArgumentParser();p.add_argument("--port",type=int,default=4210);p.add_argument("--backend-port",type=int,default=4200);p.add_argument("--check-only",action="store_true");a=p.parse_args()
    root=pathlib.Path(__file__).parent;b=Bridge(a.backend_port,root/"bootcard.json",root/"receipts")
    if a.check_only:print(json.dumps(b.check(),indent=2));return
    s=make_server(a.port,b);print(f"FU local entrance: http://127.0.0.1:{a.port}/",flush=True)
    try:s.serve_forever()
    finally:s.server_close()
if __name__=="__main__":main()
