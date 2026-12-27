"""Disposable guest service + browser test; no production runtime."""
import hashlib, http.client, json, os, pathlib, socket, subprocess, sys, tempfile, threading, time, datetime, importlib.util
P=pathlib.Path(__file__).resolve().parent
def load():
    s=importlib.util.spec_from_file_location("guest",P/"guest_service_r0.py")
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
if len(sys.argv)>1 and sys.argv[1]=="child":
    import uvicorn
    root=pathlib.Path(sys.argv[2])
    g=load();app=g.create_app(root)
    sock=socket.socket();sock.bind(("127.0.0.1",0))
    server=uvicorn.Server(uvicorn.Config(app,access_log=False,log_level="critical",lifespan="off",timeout_graceful_shutdown=2))
    def stop():
        sys.stdin.readline();server.should_exit=True
    threading.Thread(target=stop,daemon=True).start()
    print(sock.getsockname()[1],flush=True)
    try:server.run(sockets=[sock])
    finally:sock.close()
    sys.exit(0)
BROWSER="const pp=require(process.env.FU_PUPPETEER||\"puppeteer\"),fs=require(\"fs\"),path=require(\"path\");\n(async()=>{let b;try{\nconst root=process.env.FU_TEST_DIR,url=process.env.FU_TEST_URL;\nb=await pp.launch({headless:true,executablePath:process.env.FU_EDGE_EXE,userDataDir:path.join(root,\"edge\"),args:[\"--disable-background-networking\",\"--disable-sync\",\"--no-first-run\"]});\nconst p=await b.newPage();await p.setViewport({width:390,height:900});\nconst errors=[],requests=[],checks={};p.on(\"pageerror\",e=>errors.push(String(e)));p.on(\"request\",r=>requests.push(r.url()));\nconst ck=(n,v)=>{if(!v)throw Error(n);checks[n]=true};\nawait p.goto(url,{waitUntil:\"load\"});const start=Date.now();\nck(\"mobile_layout\",await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));\nawait p.click(\"#example\");await p.click(\"#prepare\");\nawait p.waitForFunction(()=>document.querySelector(\"#output\").textContent.includes(\"WORK ID:\"));\nck(\"real_interaction_csp\",await p.$eval(\"#output\",e=>e.textContent.includes(\"AUTHORITY: NONE\")));\nconst target=path.join(root,\"export\");fs.mkdirSync(target);\nconst cdp=await p.target().createCDPSession();await cdp.send(\"Page.setDownloadBehavior\",{behavior:\"allow\",downloadPath:target});\nawait p.click(\"#export\");const filename=path.join(target,\"fu-portable-work-r0.json\");\nfor(let i=0;i<100&&!fs.existsSync(filename);i++)await new Promise(r=>setTimeout(r,50));\nconst exported=JSON.parse(fs.readFileSync(filename,\"utf8\"));ck(\"actual_download\",exported.authority===\"NONE\"&&exported.receiver_ack===false&&exported.execution===\"NOT_EXECUTED\");\nconst elapsed=Date.now()-start;\nawait p.click(\"#forget\");if(await p.$eval(\"#replace-review\",e=>!e.hidden))await p.click(\"#replace-work\");\nck(\"clear\",await p.$eval(\"#name\",e=>e.value===\"\"));\nck(\"no_editor_upload\",requests.every(u=>u===url||u===url+\"favicon.ico\"||u.startsWith(\"blob:\")));\nck(\"no_js_errors\",errors.length===0);\nconsole.log(JSON.stringify({checks,version:await b.version(),synthetic_elapsed_ms:elapsed,scripted_user_clicks_before_export:3,requests:requests.length,not_human_attention_measure:true}));\n}catch(e){console.error(String(e));process.exitCode=1}finally{if(b)await b.close()}})();"
g=load();checks={}
flags=set(sys.argv[1:])
if flags-{"--http-only","--checkout-inputs"}:raise RuntimeError("UNKNOWN_FLAG")
http_only="--http-only" in flags
browser=None
def ck(n,v):
    if not v:raise RuntimeError("HOLD "+n)
    checks[n]=True
def req(port,path,method="GET",headers=None):
    c=http.client.HTTPConnection("127.0.0.1",port,timeout=3)
    try:
        c.request(method,path,headers=headers or {})
        r=c.getresponse()
        return r.status,{k.lower():v for k,v in r.getheaders()},r.read()
    finally:c.close()
with tempfile.TemporaryDirectory(prefix="fu-guest-qa-") as d:
    temp=pathlib.Path(d);root=temp/"public"
    if "--checkout-inputs" in flags:
        root.mkdir()
        checkout=P.parents[1]
        for name,(relative,pin) in g.PINS.items():
            src=checkout/relative
            if not src.is_file() or src.is_symlink():raise RuntimeError("INPUT_TYPE_"+name)
            with src.open("rb") as stream: data=stream.read(g.LIMIT+1)
            if not 0<len(data)<=g.LIMIT or g.blob(data)!=pin:raise RuntimeError("CHECKOUT_PIN_"+name)
            with (root/name).open("xb") as stream:stream.write(data)
    else:
        g.prepare(root)
    raw=g.verified(root)
    ck("seven_public_source_pins",len(raw)==7)
    original=raw["index.html"]
    # A damaged executable source must stop app creation before importing any adapter.
    bad=root/"work_view.py";bad.write_bytes(raw["work_view.py"]+b"\n")
    try:g.create_app(root)
    except ValueError as e:ck("tamper_holds_before_start",str(e)=="PIN_work_view.py")
    else:ck("tamper_holds_before_start",False)
    bad.write_bytes(raw["work_view.py"])
    env=os.environ.copy();env.pop("FU_GUEST_HOSTS",None)
    child=subprocess.Popen([sys.executable,"-I","-B",__file__,"child",str(root)],stdin=subprocess.PIPE,
                           stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,env=env)
    try:
        port=int(child.stdout.readline())
        ck("ephemeral_not_incumbent",port!=4200)
        for i in range(60):
            try:status,headers,body=req(port,"/");break
            except OSError:time.sleep(.1)
        else:raise RuntimeError("HOLD readiness")
        ck("real_http_guest",status==200 and b"Guest web edition" in body)
        ck("html_policy", "connect-src 'none'" in headers["content-security-policy"] and
           "script-src 'sha256-" in headers["content-security-policy"] and headers["cache-control"]=="no-store")
        ck("exact_offline_source",req(port,"/fu/source")[2]==original)
        ck("product_brief",req(port,"/docs/Product/FU_FICUS_UNBOUND_R0_20261210.md")[2]==raw["product-brief.md"])
        state=json.loads(req(port,"/health")[2])
        ck("honest_guest_health",state["private_memory"] is False and state["model"] is False and state["authority"]=="NONE")
        w=json.loads(req(port,"/fu/work")[2]);ck("public_work",w["state"]=="SOURCE_MATCH" and len(w["work"])==1 and w["receiver_ack"] is False and w["external_effects"] is False)
        ck("human_work_view",req(port,"/fu/work/view")[0]==200)
        # An independent standard-library HTTP reader validates the public
        # advertisement rather than importing the service's internal constants.
        status,ch,raw_caps=req(port,"/fu/capabilities")
        caps=json.loads(raw_caps)
        ck("discoverable_from_home",b"href='/fu/capabilities'" in body)
        ck("capability_schema",status==200 and caps["schema"]=="CoCivium.FU.GuestCapabilities.R0" and caps["profile_revision"]=="R0.1")
        ck("capability_no_grant",caps["authority"]=="NONE" and caps["receiver_ack"] is False and caps["execution"]=="NOT_EXECUTED")
        entries=caps["available"]
        paths={x["path"] for x in entries}
        ck("capability_unique_ids",len(entries)==len({x["id"] for x in entries})==7)
        ck("capability_exact_routes",paths=={"/","/fu/source","/fu/work","/fu/work/view","/health","/fu/capabilities","/docs/Product/FU_FICUS_UNBOUND_R0_20261210.md"})
        ck("capability_get_only",all(x["method"]=="GET" and x["path"].startswith("/") and not x["path"].startswith("//") for x in entries))
        ck("capability_media_readback",all((lambda r,t:r[0]==200 and r[1]["content-type"].split(";")[0]==t)(req(port,x["path"]),x["media_type"]) for x in entries))
        source_entry=next(x for x in entries if x["id"]=="fu.guest.source.r0")
        ck("capability_exact_source",source_entry["sha256"]==hashlib.sha256(req(port,source_entry["path"])[2]).hexdigest())
        ck("capability_explicit_absence",set(caps["not_available"])=={"model_inference","server_side_user_storage","private_memory","protected_effects","autonomous_execution","federated_worker_exchange"})
        ck("capability_unknown_holds",caps["compatibility"]["unknown_capability"]=="NOT_QUALIFIED" and caps["compatibility"]["unknown_schema"]=="REVIEW_REQUIRED")
        ck("capability_no_store",ch["cache-control"]=="no-store")
        ck("capability_post_denied",req(port,"/fu/capabilities","POST")[0]==405)
        for path in ("/fu/memory","/fu/receipts","/fu/proposals","/v1/chat/completions","/v1/models","/openapi.json","/docs","/memory/human.md"):
            ck("denied_"+path,req(port,path)[0]==404)
        ck("post_not_admitted",req(port,"/","POST")[0]==405 and req(port,"/fu/work","POST")[0]==405)
        ck("wrong_host",req(port,"/",headers={"Host":"untrusted.invalid"})[0]==400)
        # Browser-based first-use test: separate temporary profile, no private content.
        if not http_only:
            js=temp/"browser.cjs"
            js.write_text(BROWSER,encoding="utf-8")
            env["FU_TEST_URL"]="http://127.0.0.1:"+str(port)+"/"
            env["FU_TEST_DIR"]=str(temp)
            z=subprocess.run(["node",str(js)],capture_output=True,text=True,timeout=60,env=env)
            if z.returncode:raise RuntimeError("BROWSER_HOLD "+z.stderr[-1400:])
            browser=json.loads(z.stdout)
            for k,v in browser["checks"].items():ck("browser_"+k,v)
        # Source drift is exposed as HOLD, never accepted as a new work object.
        (root/"work.json").write_bytes(b'{}')
        changed=json.loads(req(port,"/fu/work")[2]);ck("source_drift_visible",changed["state"]=="HOLD_SOURCE")
        (root/"work.json").write_bytes(raw["work.json"])
        ck("source_recovery",json.loads(req(port,"/fu/work")[2])["state"]=="SOURCE_MATCH")
        ck("no_private_memory_created",set(p.name for p in root.iterdir())==set(g.PINS))
    finally:
        child.stdin.write("\n");child.stdin.flush()
        try:rc=child.wait(timeout=8)
        except subprocess.TimeoutExpired:
            child.kill();child.wait();raise RuntimeError("HOLD child shutdown")
    ck("graceful_child_exit",rc==0)
ck("scratch_removed",not temp.exists())
if len(checks)!=(37 if http_only else 43):raise RuntimeError("CHECK_COUNT")
import platform, importlib.metadata
print(json.dumps({"state":"FU_GUEST_SERVICE_REHEARSAL","utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  "source_commit":g.REF,"service_blob":g.blob((P/"guest_service_r0.py").read_bytes()),
                  "harness_blob":g.blob(pathlib.Path(__file__).read_bytes()),
                  "matched":len(checks),"checks":checks,"browser":browser,
                  "browser_executed":not http_only,"input_mode":"CHECKOUT" if "--checkout-inputs" in flags else "PUBLIC_FETCH",
                  "environment":{"os":platform.system(),"python":platform.python_version(),"dependencies":{x:importlib.metadata.version(x) for x in ("fastapi","uvicorn","starlette","pydantic","anyio")}},
                  "scope":("Real temporary loopback HTTP; browser NOT RUN." if http_only else "Real temporary loopback HTTP and browser.")+" Pinned public inputs only; no model or incumbent memory, no public deployment or human acceptance.",
                  "authority":"NONE","public_deployed":False,"receiver_ack":False},sort_keys=True))
