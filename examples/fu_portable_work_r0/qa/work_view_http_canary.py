"""FU work view: actual disposable loopback HTTP canary. Run with pinned public files in directory argv[1]."""
import hashlib,importlib.util,json,pathlib,socket,sys,tempfile,threading,time,urllib.request,urllib.error
import uvicorn
PINS={"work_view.py":"316e24447e69158b84c5afc5839753572c8d7152","cold_reader.py":"4917be280a2fbff15a7c6058770174d0b0ed4bcd","fu_kernel.py":"02eb8f524092f737ad404a976e946dc2bd3a88ef","work.json":"e22b08050842440683e5c1ec920b69eb55d208ae"}
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()
def req(ok,label):
    if not ok:raise ValueError(label)
def load(n,p):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);sys.modules[n]=m;s.loader.exec_module(m);return m
def main():
    src=pathlib.Path(sys.argv[1]);data={n:(src/n).read_bytes() for n in PINS}
    req(all(blob(b)==PINS[n] for n,b in data.items()),"PIN_DRIFT")
    checks={}
    def test(n,v):checks[n]=bool(v);req(v,n)
    with tempfile.TemporaryDirectory(prefix="fu-http-") as d:
        root=pathlib.Path(d)
        for n,b in data.items():(root/n).write_bytes(b)
        a=load("workview",root/"work_view.py");r=load("cold",root/"cold_reader.py");k=load("kernel",root/"fu_kernel.py")
        def denied(*a,**kw):raise RuntimeError("unexpected effect")
        for n in ["ollama_chat","learn","heartbeat_once","heartbeat_loop","_get","ci_watch"]:setattr(k,n,denied)
        raw=data["work.json"];o=r.parse(raw);w=root/"work.json"
        def decode(b,h,wid):
            x=r.parse(b)
            return dict(work_id=x["work_id"],source=x["source"],next_deed=x["next_deed"],authority="NONE",receiver_ack=False,automatic_adoption=False)
        pub=a.WorkSource(o["work_id"],sha(raw),w,"PUBLIC",decode)
        priv=a.WorkSource("fictional-private",sha(b"fictional"),root/"missing-private","PRIVATE",denied)
        a.install(k.app,[pub,priv])
        sock=socket.socket();sock.bind(("127.0.0.1",0));sock.listen(16);port=sock.getsockname()[1]
        server=uvicorn.Server(uvicorn.Config(k.app,host="127.0.0.1",port=port,log_level="critical",access_log=False,lifespan="off"))
        t=threading.Thread(target=server.run,kwargs={"sockets":[sock]},daemon=True);t.start()
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        def get(path="/fu/work",method="GET"):
            try:
                with opener.open(urllib.request.Request("http://127.0.0.1:"+str(port)+path,method=method),timeout=3) as z:return z.status,z.headers,json.loads(z.read())
            except urllib.error.HTTPError as e:return e.code,e.headers,json.loads(e.read())
        try:
            until=time.monotonic()+8
            while not server.started and t.is_alive() and time.monotonic()<until:time.sleep(.02)
            req(server.started,"STARTUP")
            status,h,j=get();row=j["work"][0]
            test("real_http",status==200)
            test("no_store",h.get("Cache-Control")=="no-store")
            test("private_hidden",len(j["work"])==1 and "fictional-private" not in json.dumps(j))
            test("exact_source",row["state"]=="SOURCE_MATCH" and row["expected_sha256"]==sha(raw))
            test("next_deed",row["projection"]["source"]==o["source"] and row["projection"]["next_deed"]==o["next_deed"])
            test("no_authority",row["authority"]=="NONE" and row["receiver_ack"] is False and j["model_invoked"] is False)
            test("get_only",get(method="POST")[0]==405)
            test("no_path_selection",get("/fu/work?path=../../other")[2]==j)
            w.write_bytes(b"changed");x=get()[2]["work"][0]
            test("tamper_held",x["reason"]=="SOURCE_PIN_MISMATCH" and "projection" not in x)
            w.unlink();x=get()[2]["work"][0]
            test("missing_held",x["reason"]=="SOURCE_MISSING" and "projection" not in x)
            w.write_bytes(raw);test("restore_exact",get()[2]==j)
            test("no_kernel_memory",not (root/"memory").exists())
        finally:server.should_exit=True;t.join(10);sock.close()
        test("listener_stopped",not t.is_alive())
        test("source_unchanged",all((src/n).read_bytes()==b for n,b in data.items()))
    print(json.dumps(dict(state="SCOPED_LOOPBACK_HTTP_OBSERVED",checks=checks,matched=sum(checks.values()),total=len(checks),pins=PINS,authority="NONE",receiver_ack=False,live_integration=False),sort_keys=True))
if __name__=="__main__":main()
