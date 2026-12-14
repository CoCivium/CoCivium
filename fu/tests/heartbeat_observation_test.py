"""Offline regression for FU health observation. Standard library only.
Run: python -I -B fu/tests/heartbeat_observation_test.py fu/fu_kernel.py
Uses selected source functions, fictional reports, temp dirs. No server/model/real health.
"""
import ast, hashlib, json, pathlib, re, sys, tempfile, threading, time
source=pathlib.Path(sys.argv[1]).read_bytes()
tree=ast.parse(source)
names={"health_observation","_state","heartbeat_once","write_receipt","_get"}
nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
if {n.name for n in nodes}!=names:raise ValueError("selected source functions")
code=compile(ast.Module(body=nodes,type_ignores=[]),"selected_fu_functions","exec")
def need(ok,label):
 if not ok:raise ValueError(label)
 checks.append(label)
checks=[]
def report(*rows,n=1):
 return {"report":[f"CoHealth SLO report: last 7d, {n} probes",*rows]}
def row(key,result):
 return f"  {key:16}  90.00%  target 99.0%  error budget used   100%  {result}"
with tempfile.TemporaryDirectory(prefix="fu_health_observation_") as td:
 root=pathlib.Path(td)
 g={"MEM":root,"json":json,"time":time,"re":re,"LOCK":threading.Lock(),"_git_commit":lambda _:None}
 exec(code,g)
 parse=g["health_observation"]
 baseline=parse(report(row("disk","BREACH"),row("gateway","OK")),{"not_ok":[]})
 need(baseline["not_ok"]==["disk"] and baseline["health_feed_state"]=="SCOPED_REPORT_PARSED","initial reported breach")
 for label,value,state in [
  ("unreachable",{"error":"fictional"},"UNAVAILABLE"),
  ("missing report",{},"INVALID_REPORT"),
  ("empty report",{"report":[]},"INVALID_REPORT"),
  ("zero probes",report(n=0),"NO_SCOPED_SAMPLE"),
  ("zero probes contradictory rows",report(row("disk","OK"),n=0),"INVALID_REPORT"),
  ("empty nonzero report",report(n=3),"NO_SCOPED_SAMPLE"),
  ("wrong type",{"report":"OK"},"INVALID_REPORT"),
  ("invalid row",report(row("disk","OK"),"fictional malformed row"),"INVALID_REPORT"),
  ("duplicate scope",report(row("disk","OK"),row("disk","BREACH")),"INVALID_REPORT"),
  ("unsupported status",report(row("disk","NOT OK")),"INVALID_REPORT"),
  ("malformed header",{"report":["untrusted heading",row("disk","OK")]},"INVALID_REPORT"),
  ("mixed error and rows",{"error":"fictional",**report(row("disk","OK"))},"UNAVAILABLE")]:
  v=parse(value,baseline)
  need(v["health_feed_state"]==state and v["not_ok"]==["disk"] and v["health_last_scoped"]==baseline["health_last_scoped"] and not v["health_observed_keys"],label)
 partial=parse(report(row("gateway","OK")),baseline)
 need(partial["not_ok"]==["disk"] and partial["health_missing_keys"]==["disk"] and partial["health_observed_keys"]==["gateway"],"omitted failing scope retained")
 corrected=parse(report(row("disk","OK")),partial)
 need(corrected["not_ok"]==[] and corrected["health_missing_keys"]==["gateway"],"explicit same-scope report clears breach")
 legacy=parse({"error":"fictional"},{"not_ok":["disk"]})
 need(legacy["not_ok"]==["disk"] and legacy["health_last_scoped"]["disk"]["observed_utc"] is None,"legacy evidence not promoted")
 # Health transport HTTP errors must not turn a parseable error response into a success.
 class Response:
  def raise_for_status(self):raise RuntimeError("synthetic HTTP error")
  def json(self):raise AssertionError("invalid response body read")
 class Client:
  def get(self,*a,**k):return Response()
 g["httpx"]=Client();g["COTOOLS"]="http://unused.invalid"
 need(g["_get"]("/health")=={"error":"synthetic HTTP error"},"http error not interpreted as report")
 resp={"/health":report(row("disk","BREACH")),"/receipts":[{"job":"A"},{"job":"A"},{"job":123}]}
 proposals=[]; ci_calls=[]
 g["propose"]=lambda *args:proposals.append(args)
 g["_proposals"]=lambda:[]
 g["ci_watch"]=lambda st,obs:ci_calls.append(True)
 resp.update({"/discovery":{"open":0,"by_repo_category":{}},"/status":{"status":["ollama: True"]}})
 g["_get"]=lambda p:resp[p]
 obs=g["heartbeat_once"]();st=g["_state"]()
 need(st["seen_jobs"]==["A"] and any("1 distinct recent job identifier" in o for o in obs),"unique job identities not receipt count")
 need(len(proposals)==1 and proposals[0][0]=="slo-disk","observed breach proposes once in fixture")
 resp["/health"]={"error":"fictional"}
 resp["/receipts"]=[]
 obs=g["heartbeat_once"]();st=g["_state"]();world=(root/"world.md").read_text()
 need(st["not_ok"]==["disk"] and st["health_feed_state"]=="UNAVAILABLE" and "Health feed: UNAVAILABLE" in world and "missing prior scopes: ['disk']" in world,"persist and display missing feed")
 need(len(proposals)==1,"unavailable retained breach cannot propose")
 resp["/health"]=report(row("gateway","OK"))
 g["heartbeat_once"]()
 need(g["_state"]()["not_ok"]==["disk"] and len(proposals)==1,"omitted retained breach cannot propose")
 resp["/health"]=report(row("disk","OK"))
 g["heartbeat_once"]();st=g["_state"]()
 need(st["not_ok"]==[] and st["health_feed_state"]=="SCOPED_REPORT_PARSED","explicit later same-scope recovery")
 need(len((root/"receipts.jsonl").read_text().splitlines())==4,"existing beat receipts retained")
 need(len(proposals)==1 and len(ci_calls)==1,"recovery does not propose; hourly CI path preserved")
 need(g["_state"]()["d_open"]==0 and g["_state"]()["s_lines"]==["ollama: True"],"r2 discovery and status state retained")
print(json.dumps({"schema":"fu.heartbeat_observation.synthetic.v1","checks":checks,"passed":len(checks),"source_sha256":hashlib.sha256(source).hexdigest(),"live_effects":0},sort_keys=True))
