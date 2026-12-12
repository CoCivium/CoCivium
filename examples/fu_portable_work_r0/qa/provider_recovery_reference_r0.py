"""FU provider recovery reference -- fictional local HTTP only.

A changed or recovered endpoint is not an admitted capability. A timed-out
request may still complete remotely. This is an advisory pure assessment,
not a durable lease, cancellation mechanism, scheduler or authority grant.
"""
import datetime as dt
import re

def assess(observation, qualification, attempt, now, max_age=120):
    """Compare exact epoch tuples, monotonic caller time, and attempt disposition.

    Caller supplies a trustworthy process/start witness where available.
    Missing identity or clock evidence is a HOLD, not equality by default.
    """
    def result(state, eligible=False):
        return {"state":state,"route_candidate":eligible,
                "effect_authorized":False,"retry_authorized":False,
                "prior_attempt_reconciled":False}
    if not isinstance(observation,dict) or observation.get("reachable") is not True:
        return result("HOLD_ENDPOINT_UNREACHABLE")
    keys=("endpoint","provider_version","instance_epoch","model_digest","adapter_blob")
    def epoch(x):
        if not isinstance(x,dict):return None
        vals=tuple(x.get(k) for k in keys)
        if not all(type(v) is str and v.strip() for v in vals):return None
        if not re.fullmatch(r"[0-9a-f]{64}",vals[3]) or not re.fullmatch(r"[0-9a-f]{40}",vals[4]):return None
        return vals
    e=epoch(observation)
    if e is None:return result("HOLD_EPOCH_UNKNOWN")
    if not isinstance(attempt,dict) or attempt.get("disposition") not in {"NONE","TERMINAL_READBACK","CANCEL_READBACK"}:
        return result("HOLD_PRIOR_OUTCOME_UNKNOWN")
    # Terminal/cancellation claims require an external exact-attempt witness;
    # a timeout, process exit, or provider restart cannot supply one.
    if attempt["disposition"]!="NONE" and not (
        type(attempt.get("attempt_id")) is str and attempt["attempt_id"].strip()
        and type(attempt.get("readback_sha256")) is str
        and re.fullmatch(r"[0-9a-f]{64}",attempt["readback_sha256"])
        and attempt.get("readback_verified") is True):
        return result("HOLD_PRIOR_READBACK")
    if epoch(qualification)!=e:return result("HOLD_EPOCH_REQUALIFICATION")
    if qualification.get("quality_verified") is not True or qualification.get("boundary_verified") is not True:
        return result("HOLD_CAPABILITY_UNQUALIFIED")
    try:
        times=[dt.datetime.fromisoformat(x) for x in (observation["observed_at"],qualification["observed_at"],now)]
        if any(t.utcoffset() is None for t in times):raise ValueError()
        obs,qual,n=times
        if not (0 <= (n-obs).total_seconds() <= max_age and 0 <= (n-qual).total_seconds() <= max_age):
            return result("HOLD_STALE_OR_FUTURE_EVIDENCE")
    except (KeyError,ValueError,TypeError,OverflowError):
        return result("HOLD_CLOCK_UNKNOWN")
    return result("QUALIFIED_ROUTE_CANDIDATE",True)

if __name__=="__main__":
    import copy, hashlib, http.server, json, pathlib, threading, time, urllib.request
    REF="c6568299fd61e7faacc3a05d42547b47b9ff114a"
    PIN="6d9308a00fbc4881087a7da338fc05c6123b6657"
    def blob(b):return hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()
    with urllib.request.urlopen("https://raw.githubusercontent.com/CoCivium/CoCivium/"+REF+"/examples/comodelfabric/ollama_gateway_r0.py",timeout=10) as r:
        raw=r.read(262145)
    assert 0<len(raw)<=262144 and blob(raw)==PIN
    ns={"__name__":"pinned_gateway"};exec(compile(raw,"pinned_gateway","exec"),ns)
    checks={}
    def ck(k,v):
        if not v:raise RuntimeError("HOLD "+k)
        checks[k]=True
    entered=threading.Event();completed=threading.Event();release=threading.Event()
    calls=[]
    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def do_GET(self):
            if self.path!="/api/tags":self.send_error(404);return
            b=b'{"models":[{"name":"fictional"}]}'
            self.send_response(200);self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
        def do_POST(self):
            if self.path!="/api/generate":self.send_error(404);return
            self.rfile.read(int(self.headers["Content-Length"]))
            calls.append("fictional attempt");entered.set()
            release.wait(4);completed.set()
            b=b'{"response":"fictional result","done":true}'
            try:
                self.send_response(200);self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
            except (BrokenPipeError,ConnectionResetError):pass
    with http.server.ThreadingHTTPServer(("127.0.0.1",0),Handler) as srv:
        t=threading.Thread(target=srv.serve_forever);t.start()
        try:
            gateway=ns["OllamaGateway"]("http://127.0.0.1:"+str(srv.server_port),timeout=.25)
            ck("reachable_model_list",gateway.models()==["fictional"])
            r=gateway.generate("fictional work","fictional","fixture-1")
            ck("legacy_timeout_classification",r["status"]=="MODEL_UNAVAILABLE" and entered.is_set())
            ck("provider_not_yet_completed",not completed.is_set())
            release.set()
            ck("provider_completed_after_client_timeout",completed.wait(2))
            ck("one_request_no_retry",len(calls)==1)
        finally:release.set();srv.shutdown();t.join(3)
    now="2026-12-12T19:55:00+00:00"
    o={"endpoint":"fictional-local","provider_version":"v1","instance_epoch":"fixture-start-1",
       "model_digest":"a"*64,"adapter_blob":PIN,"observed_at":"2026-12-12T19:54:50+00:00","reachable":True}
    q={**o,"quality_verified":True,"boundary_verified":True}
    a={"disposition":"NONE"}
    def state(obs=o,qual=q,attempt=a,at=now):return assess(obs,qual,attempt,at)["state"]
    ck("qualified_same_epoch",state()=="QUALIFIED_ROUTE_CANDIDATE")
    for k,v in [("provider_version","v2"),("instance_epoch","fixture-start-2"),("model_digest","b"*64),("adapter_blob","c"*40),("endpoint","another-local")]:
        ck("changed_"+k,state(obs={**o,k:v})=="HOLD_EPOCH_REQUALIFICATION")
    ck("unreachable",state(obs={**o,"reachable":False})=="HOLD_ENDPOINT_UNREACHABLE")
    ck("unknown_epoch",state(obs={**o,"instance_epoch":None})=="HOLD_EPOCH_UNKNOWN")
    ck("unknown_attempt_after_recovery",state(attempt={"disposition":"TIMEOUT"})=="HOLD_PRIOR_OUTCOME_UNKNOWN")
    ck("restart_does_not_clear_attempt",state(obs={**o,"instance_epoch":"new"},attempt={"disposition":"TIMEOUT"})=="HOLD_PRIOR_OUTCOME_UNKNOWN")
    ck("claimed_cancel_without_readback",state(attempt={"disposition":"CANCEL_READBACK"})=="HOLD_PRIOR_READBACK")
    ck("verified_terminal_witness",state(attempt={"disposition":"TERMINAL_READBACK","attempt_id":"fixture-1","readback_sha256":"d"*64,"readback_verified":True})=="QUALIFIED_ROUTE_CANDIDATE")
    ck("stale_qualification",state(qual={**q,"observed_at":"2026-12-12T19:50:00+00:00"})=="HOLD_STALE_OR_FUTURE_EVIDENCE")
    ck("future_observation",state(obs={**o,"observed_at":"2026-12-12T20:00:00+00:00"})=="HOLD_STALE_OR_FUTURE_EVIDENCE")
    ck("clock_missing_zone",state(at="2026-12-12T19:55:00")=="HOLD_CLOCK_UNKNOWN")
    ck("unverified_quality",state(qual={**q,"quality_verified":False})=="HOLD_CAPABILITY_UNQUALIFIED")
    ck("unverified_boundary",state(qual={**q,"boundary_verified":False})=="HOLD_CAPABILITY_UNQUALIFIED")
    ck("truthy_not_boolean",state(qual={**q,"quality_verified":1})=="HOLD_CAPABILITY_UNQUALIFIED")
    before=copy.deepcopy((o,q,a))
    result=assess(o,q,a,now)
    ck("no_mutation",(o,q,a)==before)
    ck("no_effect_or_retry_grant",not result["effect_authorized"] and not result["retry_authorized"] and not result["prior_attempt_reconciled"])
    print(json.dumps({"state":"FU_PROVIDER_RECOVERY_REFERENCE","utc":dt.datetime.now(dt.timezone.utc).isoformat(),"source_blob":blob(pathlib.Path(__file__).read_bytes()),"gateway_blob":PIN,"matched":len(checks),"checks":checks,"scope":"Real disposable HTTP timeout witness and synthetic epoch comparisons; no installed model, real work, cancellation, actual provider update, live integration or authority.","authority":"NONE"},sort_keys=True))
