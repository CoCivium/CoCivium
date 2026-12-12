"""FU cooperative drain reference; no scheduler, HTTP control or effect authority.
QUIESCED means admitted calls settled, not durable memory or successor approval.
"""
import math
import threading

class DrainGate:
    def __init__(self):
        self._cv=threading.Condition()
        self._stop=threading.Event()
        self._active=self._admitted=self._settled=self._failed=self._rejected=0

    @property
    def stopping(self):
        return self._stop.is_set()

    def wait_stop(self,seconds):
        return self._stop.wait(seconds)

    def spawn(self,target,*args,**kw):
        if not callable(target): raise TypeError("target")
        with self._cv:
            if self.stopping:
                self._rejected+=1
                return False
            self._active+=1
            self._admitted+=1
            def settle(failed):
                with self._cv:
                    self._active-=1
                    self._settled+=1
                    self._failed+=int(failed)
                    self._cv.notify_all()
            def run():
                failed=True
                try:
                    target(*args,**kw)
                    failed=False
                finally:
                    settle(failed)
            t=threading.Thread(target=run,daemon=False)
            try:
                t.start()
            except RuntimeError:
                settle(True)
                raise
            return True

    def begin_drain(self):
        with self._cv:
            self._stop.set()
            self._cv.notify_all()

    def snapshot(self):
        with self._cv:
            state=("ACCEPTING" if not self.stopping else
                   "HOLD_ACTIVE" if self._active else
                   "QUIESCED_WITH_FAILURE" if self._failed else "QUIESCED")
            return dict(state=state,active=self._active,admitted=self._admitted,
                        settled=self._settled,failed=self._failed,rejected=self._rejected,
                        durability_verified=False,successor_authorized=False)

    def wait_drained(self,timeout):
        if type(timeout) not in (int,float) or not math.isfinite(timeout) or timeout<0:
            raise ValueError("finite nonnegative timeout")
        with self._cv:
            if not self.stopping: raise RuntimeError("close admission first")
            self._cv.wait_for(lambda:self._active==0,timeout=timeout)
            return self.snapshot()

def heartbeat_until_draining(gate,beat,interval):
    # One loop admitted through the gate. The caller handles beat exceptions.
    while not gate.stopping:
        beat()
        if gate.wait_stop(interval): break

if __name__=="__main__":
    import ast,datetime,hashlib,json,pathlib,subprocess,sys,tempfile,urllib.request
    from unittest.mock import patch
    CORE="4e374c078c81dede742652ebfca3c69bd439b168"
    PIN="02eb8f524092f737ad404a976e946dc2bd3a88ef"
    def need(ok,k):
        if not ok: raise RuntimeError("HOLD "+k)
    def blob(b): return hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()
    if len(sys.argv)==3 and sys.argv[1]=="--daemon-witness":
        p=pathlib.Path(sys.argv[2]); entered=threading.Event()
        def learn(*a):
            (p/"entered").write_text("entered",encoding="ascii")
            entered.set()
            threading.Event().wait()
            (p/"finished").write_text("finished",encoding="ascii")
        exec(compile((p/"expression.py").read_text(encoding="utf-8"),"<pinned expression>","exec"),
             dict(threading=threading,learn=learn,user_text="fixture",reply="fixture"))
        need(entered.wait(3),"entered")
        sys.exit(0)
    checks={}
    def ck(k,v):
        need(v,k);checks[k]=True
    with urllib.request.urlopen("https://raw.githubusercontent.com/CoCivium/CoCivium/"+CORE+"/fu/fu_kernel.py",timeout=10) as r:
        raw=r.read(262145)
    ck("public_kernel_pin",len(raw)<=262144 and blob(raw)==PIN)
    source=raw.decode("utf-8")
    tree=ast.parse(source)
    def expr(name):
        candidates=[n for n in ast.walk(tree) if isinstance(n,ast.Expr)
                    and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Attribute)
                    and n.value.func.attr=="start" and isinstance(n.value.func.value,ast.Call)
                    and any(k.arg=="target" and isinstance(k.value,ast.Name) and k.value.id==name
                            for k in n.value.func.value.keywords)]
        need(len(candidates)==1,"unique "+name)
        return candidates[0]
    def daemon(n):
        return any(k.arg=="daemon" and isinstance(k.value,ast.Constant) and k.value.value is True
                   for k in n.value.func.value.keywords)
    learn_expr=expr("learn")
    ck("incumbent_learning_daemon",daemon(learn_expr))
    ck("incumbent_heartbeat_daemon",daemon(expr("heartbeat_loop")))
    with tempfile.TemporaryDirectory(prefix="fu-drain-witness-") as d:
        p=pathlib.Path(d)
        (p/"expression.py").write_text(ast.get_source_segment(source,learn_expr)+"\n",encoding="utf-8")
        z=subprocess.run([sys.executable,"-I","-B",str(pathlib.Path(__file__).resolve()),
                          "--daemon-witness",str(p)],capture_output=True,timeout=8)
        ck("daemon_child_normal_exit",z.returncode==0)
        ck("unfinished_daemon_witness",(p/"entered").exists() and not (p/"finished").exists())
    ck("witness_removed",not p.exists())

    g=DrainGate(); entered=threading.Event(); release=threading.Event(); finished=threading.Event()
    def slow():
        entered.set()
        need(release.wait(5),"fixture release")
        finished.set()
    ck("fresh_accepting",g.snapshot()["state"]=="ACCEPTING")
    try: g.wait_drained(0)
    except RuntimeError: ck("cannot_drain_open_gate",True)
    else: ck("cannot_drain_open_gate",False)
    try:
        ck("admitted",g.spawn(slow))
        ck("active",entered.wait(2) and g.snapshot()["active"]==1)
        g.begin_drain();g.begin_drain()
        ck("reject_new",g.spawn(lambda:None) is False)
        ck("timeout_hold",g.wait_drained(0)["state"]=="HOLD_ACTIVE" and not finished.is_set())
        release.set();r=g.wait_drained(3)
        ck("work_finishes",finished.is_set() and r["state"]=="QUIESCED")
        ck("counts",r["active"]==0 and r["admitted"]==r["settled"]==1 and r["failed"]==0 and r["rejected"]==1)
        ck("no_durable_or_authority_claim",r["durability_verified"] is False and r["successor_authorized"] is False)
        ck("closed_stays_closed",g.spawn(lambda:None) is False)
    finally: release.set();g.begin_drain()
    h=DrainGate(); seen=threading.Event(); beats=[]
    def beat(): beats.append(1);seen.set()
    ck("heartbeat_admitted",h.spawn(heartbeat_until_draining,h,beat,3600))
    try: ck("beat_started",seen.wait(2))
    finally: h.begin_drain()
    ck("idle_beat_wakes",h.wait_drained(3)["state"]=="QUIESCED" and len(beats)==1)
    f=DrainGate()
    def fail(): raise RuntimeError("fictional failure")
    with patch.object(threading,"excepthook",lambda args:None):
        ck("failed_work_admitted",f.spawn(fail))
        f.begin_drain();r=f.wait_drained(3)
    ck("failure_visible",r["state"]=="QUIESCED_WITH_FAILURE" and r["failed"]==1)
    s=DrainGate()
    with patch.object(threading.Thread,"start",side_effect=RuntimeError("fictional start failure")):
        try: s.spawn(lambda:None)
        except RuntimeError: ck("start_failure_visible",True)
        else: ck("start_failure_visible",False)
    s.begin_drain();r=s.wait_drained(0)
    ck("start_failure_settled",r["active"]==0 and r["failed"]==1 and r["state"]=="QUIESCED_WITH_FAILURE")
    q=DrainGate(); barrier=threading.Barrier(9); lock=threading.Lock(); admitted=[]; ran=[]
    def action(i):
        with lock: ran.append(i)
    def caller(i):
        barrier.wait(3)
        if q.spawn(action,i):
            with lock: admitted.append(i)
    callers=[threading.Thread(target=caller,args=(i,)) for i in range(8)]
    for t in callers:t.start()
    barrier.wait(3);q.begin_drain()
    for t in callers:t.join(3)
    ck("race_callers_finished",all(not t.is_alive() for t in callers))
    r=q.wait_drained(3)
    ck("race_exact",r["state"]=="QUIESCED" and sorted(admitted)==sorted(ran)
       and len(admitted)==r["admitted"] and r["admitted"]+r["rejected"]==8)
    ck("race_closed",q.spawn(action,99) is False)
    b=pathlib.Path(__file__).read_bytes()
    print(json.dumps(dict(state="SCOPED_DRAIN_REFERENCE",utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        kernel_commit=CORE,kernel_blob=PIN,source_blob=blob(b),source_sha256=hashlib.sha256(b).hexdigest(),
        matched=len(checks),checks=checks,authority="NONE",receiver_ack=False,live_integration=False,
        prior_harness_failure="AST main guard quote-format assumption; corrected by selecting unique target thread expressions",
        scope="Public kernel AST, fictional daemon child and cooperative gate tests. No actual memory, kernel main, models, live stop, durable checkpoint or independent host."),sort_keys=True))
