import hashlib,importlib.util,json,pathlib,socket,sys,tempfile,threading,time,urllib.request,urllib.error
import uvicorn
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()
def need(v,k):
 if not v:raise ValueError(k)
def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);sys.modules[n]=m;s.loader.exec_module(m);return m
root=pathlib.Path(sys.argv[1])
pins={"work_view.py":"316e24447e69158b84c5afc5839753572c8d7152","cold_reader.py":"4917be280a2fbff15a7c6058770174d0b0ed4bcd","fu_kernel.py":"02eb8f524092f737ad404a976e946dc2bd3a88ef","work.json":"e22b08050842440683e5c1ec920b69eb55d208ae"}
need(all(blob((root/n).read_bytes())==h for n,h in pins.items()),"PIN_DRIFT")
a=load("view",root/"work_view.py");r=load("reader",root/"cold_reader.py");f=load("front",root/"work_frontdoor.py");k=load("kernel",root/"fu_kernel.py")
def deny(*a,**kw):raise RuntimeError("effect not allowed")
for n in ("ollama_chat","learn","heartbeat_once","heartbeat_loop","_get","ci_watch"):setattr(k,n,deny)
w=root/"work.json";raw=w.read_bytes();o=r.parse(raw)
def decode(b,h,wid):
 x=r.parse(b);return dict(work_id=x["work_id"],name=x["name"],goal=x["goal"],next_deed=x["next_deed"],authority="NONE",receiver_ack=False,automatic_adoption=False)
pub=a.WorkSource(o["work_id"],sha(raw),w,"PUBLIC",decode)
priv=a.WorkSource("fictional-private",sha(b"secret"),root/"missing","PRIVATE",deny)
checks={}
def test(n,v):checks[n]=bool(v);need(v,n)
from fastapi import FastAPI
x=FastAPI()
try:f.attach(x,a,[priv]);private=False
except ValueError:private=True
test("private_configuration_refused",private and not any(z.path.startswith("/fu/work") for z in x.routes))
f.attach(k.app,a,[pub])
try:f.attach(k.app,a,[pub]);collision=False
except ValueError:collision=True
test("duplicate_attach_refused",collision)
s=socket.socket();s.bind(("127.0.0.1",0));s.listen(16);port=s.getsockname()[1]
server=uvicorn.Server(uvicorn.Config(k.app,host="127.0.0.1",port=port,log_level="critical",access_log=False,lifespan="off"))
t=threading.Thread(target=server.run,kwargs={"sockets":[s]},daemon=True);t.start()
op=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def get(path="/fu/work/view",method="GET"):
 try:
  with op.open(urllib.request.Request("http://127.0.0.1:"+str(port)+path,method=method),timeout=3) as z:return z.status,z.headers,z.read().decode()
 except urllib.error.HTTPError as e:return e.code,e.headers,e.read().decode()
try:
 until=time.monotonic()+8
 while not server.started and t.is_alive() and time.monotonic()<until:time.sleep(.02)
 need(server.started,"START")
 status,h,html=get()
 test("real_html",status==200 and h.get_content_type()=="text/html")
 test("source_bound_work",o["work_id"] in html and sha(raw) in html and "Exact source matched" in html)
 test("actual_deed",__import__("html").escape(o["next_deed"],quote=True) in html)
 test("evidence_disclosure","<details>" in html and "Not established" in html)
 test("security_headers",h.get("Cache-Control")=="no-store" and "default-src 'none'" in h.get("Content-Security-Policy",""))
 test("no_private_record","fictional-private" not in html)
 test("json_route_preserved",json.loads(get("/fu/work")[2])["work"][0]["state"]=="SOURCE_MATCH")
 test("no_post",get(method="POST")[0]==405)
 w.write_bytes(b"changed");held=get()[2];test("no_stale_content_on_tamper","HOLD" in held and "SOURCE_PIN_MISMATCH" in held and __import__("html").escape(o["next_deed"],quote=True) not in held)
 w.unlink();test("missing_source_visible","SOURCE_MISSING" in get()[2])
 w.write_bytes(raw);test("restore_exact",get()[2]==html)
 test("no_memory_created",not (root/"memory").exists())
 # independently test escaping an otherwise valid public projection
 x=FastAPI()
 hostile=a.WorkSource(pub.work_id,pub.source_sha256,w,"PUBLIC",lambda *z:dict(work_id=pub.work_id,name="<script>alert(1)</script>",goal="<img src=x onerror=alert(1)>",next_deed="&",authority="NONE",receiver_ack=False,automatic_adoption=False))
 f.attach(x,a,[hostile])
 from fastapi.testclient import TestClient
 out=TestClient(x).get("/fu/work/view").text
 test("html_payload_escaped","<script>" not in out and "&lt;script&gt;" in out and "<img" not in out)
finally:
 server.should_exit=True;t.join(10);s.close()
test("listener_stopped",not t.is_alive())
test("input_restored",w.read_bytes()==raw)
print(json.dumps(dict(state="SCOPED_PUBLIC_FRONTDOOR_HTTP_OBSERVED",checks=checks,matched=sum(checks.values()),total=len(checks),pins=pins,frontdoor_sha256=sha((root/"work_frontdoor.py").read_bytes()),authority="NONE",receiver_ack=False,live_integration=False),sort_keys=True))
