"""Public-only FU startup/rollback rehearsal. No main entry or heartbeat.
Run with Python and incumbent FU dependencies. Downloads commit-pinned public
inputs into a disposable directory. Child processes bind only ephemeral loopback
ports and exit on their private stdin; no production process is contacted.
"""
import ast
import datetime
import hashlib
import http.client
import importlib.util
import json
import pathlib
import queue
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request

REF = "215b0586576859494a7eaecc52e7a6c833724dce"
CORE = "4e374c078c81dede742652ebfca3c69bd439b168"
URL = "https://raw.githubusercontent.com/CoCivium/CoCivium/"
PREFIX = "examples/fu_portable_work_r0/"
FILES = {
    "fu_kernel.py": (CORE, "fu/fu_kernel.py", "02eb8f524092f737ad404a976e946dc2bd3a88ef"),
    "bootstrap.py": (REF, PREFIX+"public_work_bootstrap.py", "f623a48d2b7355e3a8cbc98641be6d25035bd7c6"),
    "work_view.py": (REF, PREFIX+"work_view.py", "316e24447e69158b84c5afc5839753572c8d7152"),
    "work_frontdoor.py": (REF, PREFIX+"work_frontdoor.py", "28d1be77674aaa6661549bc5bd5621e715befb71"),
    "cold_reader.py": (REF, PREFIX+"cold_reader.py", "4917be280a2fbff15a7c6058770174d0b0ed4bcd"),
    "work.json": (REF, PREFIX+"work.json", "e22b08050842440683e5c1ec920b69eb55d208ae"),
}
BOOT_PIN = "d5147c67e8a075385c6d1a3a064376246fed19c0ac54e0e073cd472bd3948f0e"
HOOK = '''
def _fu_public_work_startup():
    # Public-only optional projection. Private memory remains untouched.
    import hashlib, sys
    try:
        root = ROOT / "public_work_r0"
        with (root / "bootstrap.py").open("rb") as f:
            raw = f.read(262145)
        if hashlib.sha256(raw).hexdigest() != "d5147c67e8a075385c6d1a3a064376246fed19c0ac54e0e073cd472bd3948f0e":
            raise ValueError("PUBLIC_BOOTSTRAP_PIN")
        ns = {"__name__": "_fu_public_bootstrap", "__file__": str(root / "bootstrap.py")}
        exec(compile(raw, ns["__file__"], "exec"), ns)
        return ns["attach"](app, root)
    except Exception as exc:
        print("FU_PUBLIC_WORK_HOLD: "+type(exc).__name__, file=sys.stderr)
        return False

'''
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()
def need(ok, label):
    if not ok: raise RuntimeError("HOLD "+label)

def child(root, mode):
    import uvicorn
    p = pathlib.Path(root)/"fu_kernel.py"
    spec = importlib.util.spec_from_file_location("fu_rehearsal", p)
    k = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = k
    spec.loader.exec_module(k)
    def denied(*a, **kw): raise RuntimeError("Effect outside rehearsal")
    for n in ("heartbeat_loop", "heartbeat_once", "learn", "ollama_chat", "ci_watch", "_get"):
        if hasattr(k,n): setattr(k,n,denied)
    before = {r.path for r in k.app.routes}
    status = None if mode == "rollback" else k._fu_public_work_startup()
    after = {r.path for r in k.app.routes}
    s = socket.socket()
    s.bind(("127.0.0.1",0))
    port = s.getsockname()[1]
    need(port != 4200,"PORT_COLLISION")
    server = uvicorn.Server(uvicorn.Config(k.app, log_level="critical", access_log=False,
                                          lifespan="off", timeout_graceful_shutdown=3))
    def stop():
        sys.stdin.readline()
        server.should_exit = True
    threading.Thread(target=stop, daemon=True).start()
    print(json.dumps({"port":port,"attached":status,"added":sorted(after-before),
                      "preserved":before<=after}),flush=True)
    try: server.run(sockets=[s])
    finally: s.close()

def get(port,path):
    c=http.client.HTTPConnection("127.0.0.1",port,timeout=2)
    try:
        c.request("GET",path)
        r=c.getresponse()
        return r.status,{n.lower():v for n,v in r.getheaders()},r.read()
    finally: c.close()

def run():
    checks = {}
    def ck(n,v):
        need(v,n)
        checks[n]=True
    downloaded = {}
    with tempfile.TemporaryDirectory(prefix="fu-public-transition-") as d:
        root=pathlib.Path(d)
        q=root/"public_work_r0"
        q.mkdir()
        k=root/"fu_kernel.py"
        for name,(ref,path,pin) in FILES.items():
            with urllib.request.urlopen(URL+ref+"/"+path,timeout=10) as r:
                b=r.read(262145)
            ck("pin_"+name,len(b)<=262144 and blob(b)==pin)
            downloaded[name]=b
            (k if name=="fu_kernel.py" else q/name).write_bytes(b)
        parent=downloaded["fu_kernel.py"]
        ck("bootstrap_sha",sha(downloaded["bootstrap.py"])==BOOT_PIN)
        original=parent.decode("utf-8")
        marker='if __name__ == "__main__":\n    import uvicorn\n'
        ck("unique_startup_seam",original.count(marker)==1)
        derived=original.replace(marker,HOOK+marker+"    _fu_public_work_startup()\n").encode("utf-8")
        a=ast.parse(parent).body
        b=ast.parse(derived).body
        def dump(nodes): return ast.dump(ast.Module(body=nodes,type_ignores=[]),include_attributes=False)
        ck("prior_ast_unchanged",dump(a[:-1])==dump(b[:-2]))
        ck("exact_startup_addition",b[-2].name=="_fu_public_work_startup" and
           ast.unparse(b[-1].body[1])=="_fu_public_work_startup()" and
           dump(a[-1].body)==dump([b[-1].body[0]]+b[-1].body[2:]))
        k.write_bytes(derived)
        def exercise(label,mode,expected,body):
            proc=subprocess.Popen([sys.executable,"-I","-B",str(pathlib.Path(__file__).resolve()),
                                  "--child",str(root),mode],cwd=root,stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
            port=None
            try:
                lines=queue.Queue()
                threading.Thread(target=lambda:lines.put(proc.stdout.readline()),daemon=True).start()
                info=json.loads(lines.get(timeout=12))
                port=info["port"]
                ck(label+"_ephemeral_port",port!=4200)
                ck(label+"_route_composition",info["attached"] is expected and info["preserved"] and
                   info["added"]==(["/fu/work","/fu/work/view"] if expected else []))
                until=time.monotonic()+8
                while True:
                    try:
                        status,_,_=get(port,"/health")
                        break
                    except OSError:
                        if proc.poll() is not None or time.monotonic()>until: raise
                        time.sleep(.04)
                ck(label+"_health",status==200)
                ck(label+"_models",get(port,"/v1/models")[0]==200)
                body(port)
                proc.stdin.write("stop\n")
                proc.stdin.flush()
                proc.stdin.close()
                ck(label+"_graceful_child_exit",proc.wait(timeout=10)==0)
            finally:
                if proc.poll() is None:
                    proc.terminate()
                    try: proc.wait(timeout=5)
                    except subprocess.TimeoutExpired: proc.kill();proc.wait(timeout=5)
                for f in (proc.stdin,proc.stdout,proc.stderr):
                    if f and not f.closed: f.close()
            with socket.socket() as s:
                s.settimeout(.5)
                ck(label+"_listener_closed",s.connect_ex(("127.0.0.1",port))!=0)
        def absent(label):
            return lambda port:ck(label+"_no_work_routes",get(port,"/fu/work")[0]==404 and
                                  get(port,"/fu/work/view")[0]==404)
        (q/"bootstrap.py").write_bytes(b"tampered")
        exercise("bad_bootstrap","candidate",False,absent("bad_bootstrap"))
        (q/"bootstrap.py").write_bytes(downloaded["bootstrap.py"])
        (q/"work.json").write_bytes(b"tampered")
        exercise("bad_fixture","candidate",False,absent("bad_fixture"))
        (q/"work.json").write_bytes(downloaded["work.json"])
        def candidate(port):
            s,_,raw=get(port,"/fu/work")
            row=json.loads(raw)["work"][0]
            ck("work_source_bound",s==200 and row["work_id"]=="fu-local-comystery-20261210-r0"
               and row["state"]=="SOURCE_MATCH")
            ck("no_authority",row["authority"]=="NONE" and row["receiver_ack"] is False
               and row["automatic_adoption"] is False)
            s,h,html=get(port,"/fu/work/view")
            ck("visible_work",s==200 and b"Proposed next deed" in html and b"Exact source matched" in html)
            ck("no_cache",h.get("cache-control")=="no-store")
            (q/"work.json").write_bytes(b"changed")
            s,_,r=get(port,"/fu/work")
            ck("changed_source_held",s==200 and json.loads(r)["work"][0]["reason"]=="SOURCE_PIN_MISMATCH"
               and b"Proposed next deed" not in get(port,"/fu/work/view")[2])
            (q/"work.json").write_bytes(downloaded["work.json"])
            ck("restored_projection",get(port,"/fu/work/view")[2]==html)
        exercise("candidate","candidate",True,candidate)
        k.write_bytes(parent)
        ck("rollback_exact",k.read_bytes()==parent)
        exercise("rollback","rollback",None,absent("rollback"))
        ck("no_memory",not (root/"memory").exists())
    ck("scratch_removed",not root.exists())
    source=pathlib.Path(__file__).read_bytes()
    print(json.dumps(dict(state="PUBLIC_SOURCE_CHILD_PROCESS_REHEARSAL",utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        candidate_commit=REF,core_commit=CORE,source_blob=blob(source),source_sha256=sha(source),
        parent_sha256=sha(parent),derived_sha256=sha(derived),matched=len(checks),checks=checks,
        authority="NONE",live_integration=False,receiver_ack=False,
        scope="Public inputs; derived composition, four sequential disposable child processes; explicit startup hook, not main or heartbeat. No live service transition or independent host."),
        sort_keys=True))

if __name__=="__main__":
    if len(sys.argv)==4 and sys.argv[1]=="--child": child(sys.argv[2],sys.argv[3])
    else: run()
