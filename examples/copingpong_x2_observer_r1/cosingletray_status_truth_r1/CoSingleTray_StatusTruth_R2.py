#!/usr/bin/env python3
"""CoSingleTray R1: historical CoHalo/CoSingleTray successor.
Read selected machine-produced local JSON files, never manipulate NotifyIcon,
Explorer, tasks, processes, launchers, credentials or browser sessions.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse, hashlib, html, json, os, sys, uuid

ROOT=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoSingleTray_StatusTruth_R1_20261130")
DEFAULT={
 "r7":r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\renderer_status.json",
 "guardian":r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\guardian_r7_task_status.json",
 "tasks":r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianTray_R0_20261114\status_snapshot_R0.json",
 "continuity":r"D:\CoCivium\CoFarm\CoDesktop\CoSessionContinuity_20261130_R0\HEAD.json"}
NONCLAIMS=["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
 "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
 "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
 "STATUS_DASHBOARD_NE_NATIVE_TRAY_ICON_CONSOLIDATION",
 "TASK_RUNNING_NE_TASK_COMPLETE","TASK_DISABLED_NE_VERIFIED_FAILURE",
 "HISTORICAL_R6_ACK_NE_CURRENT_COTIME_ACK","UI_PREVIEW_NE_USER_ACCEPTANCE"]
def stamp(s):
    try:return datetime.fromisoformat(str(s).replace("Z","+00:00")).astimezone(timezone.utc)
    except (ValueError,TypeError,OverflowError):return None
def age_seconds(value,now):
    d=stamp(value)
    if d is None or (d-now).total_seconds()>30:return None
    return max(0,round((now-d).total_seconds(),1))
def dig(b):return hashlib.sha256(b).hexdigest()
def read(p):
    raw=Path(p).read_bytes()
    return json.loads(raw),{"path":str(p),"sha256":dig(raw),"bytes":len(raw)}
def classify_task(name,state):
    state=str(state)
    if state=="Ready":return {"code":"READY_LOCAL","severity":"neutral","meaning":"Scheduled and locally available; not evidence of useful work"}
    if state=="Running":return {"code":"RUNNING_DURATION_UNVERIFIED","severity":"neutral","meaning":"Active according to Task Scheduler; completion and runtime duration not established"}
    if state=="Disabled":return {"code":"DISABLED_INTENT_UNVERIFIED","severity":"hold","meaning":"Disabled; reason and intended authority must be verified before enabling"}
    if state=="Queued":return {"code":"QUEUED_NOT_FAILED","severity":"neutral","meaning":"Waiting for scheduling; not an automatic failure"}
    return {"code":"UNRECOGNIZED_TASK_STATE","severity":"hold","meaning":"Unrecognized Scheduler state; investigate without changing it"}
def evaluate(r7,guard,snapshot,now=None):
    now=now or datetime.now(timezone.utc)
    errors=[]
    if r7.get("schema")!="CoCivium.CoDesktop.RendererObservation.v1":errors.append("R7_SCHEMA_UNSUPPORTED")
    if guard.get("schema")!="CoCivium.CoGuardian.ExistingTaskCombinedReceiver.R1":errors.append("GUARDIAN_SCHEMA_UNSUPPORTED")
    if snapshot.get("schema")!="CoGuardianStatusR0" or snapshot.get("status_scope")!="X2_OBSERVATION_ONLY":errors.append("TASK_SNAPSHOT_SCOPE_UNSUPPORTED")
    ages={"r7":age_seconds(r7.get("observed_at"),now),
          "guardian":age_seconds(guard.get("observed_utc"),now),
          "task_snapshot":age_seconds(snapshot.get("observed_utc"),now),
          "cotime_sample":age_seconds(r7.get("source_observed_at"),now)}
    if ages["r7"] is None or ages["r7"]>90:errors.append("R7_CURRENTNESS_HOLD")
    if ages["guardian"] is None or ages["guardian"]>150:errors.append("GUARDIAN_CURRENTNESS_HOLD")
    if ages["task_snapshot"] is None or ages["task_snapshot"]>180:errors.append("TASK_SNAPSHOT_CURRENTNESS_HOLD")
    ready=(r7.get("bar_visible") is True and r7.get("orb_visible") is True and
           r7.get("appbar_registered") is True and int(r7.get("pid") or 0)>0)
    guardpass=(guard.get("state")=="PASS_COMBINED_EXISTING_GUARDIAN_AND_R7" and
              guard.get("guardian")=="PASS_EXISTING_WATCHDOG_INVOCATION" and
              guard.get("r7")=="PASS_SCOPED_RECOVERY_CHECK" and
              int(guard.get("new_scheduler",-1))==0)
    if not ready:errors.append("NATIVE_FRONT_NOT_VERIFIED")
    if not guardpass:errors.append("GUARDIAN_ACTION_NOT_QUALIFIED")
    if snapshot.get("tray_process_count")!=1:errors.append("GUARDIAN_TRAY_SINGLETON_HOLD")
    ts=snapshot.get("tasks")
    if not isinstance(ts,list) or len(ts)==0:errors.append("TASK_LIST_ABSENT");ts=[]
    rows=[]
    for task in ts:
        if not isinstance(task,dict):errors.append("MALFORMED_TASK_ROW");continue
        info=classify_task(task.get("name"),task.get("state"))
        rows.append({"name":str(task.get("name","UNKNOWN")),
           "task_scheduler_state":str(task.get("state","UNKNOWN")),"state_code":info["code"],
           "severity":info["severity"],"meaning":info["meaning"]})
    counts={"ready":sum(t["state_code"]=="READY_LOCAL" for t in rows),
       "running":sum(t["state_code"]=="RUNNING_DURATION_UNVERIFIED" for t in rows),
       "disabled_unverified":sum(t["state_code"]=="DISABLED_INTENT_UNVERIFIED" for t in rows),
       "unrecognized":sum(t["state_code"]=="UNRECOGNIZED_TASK_STATE" for t in rows)}
    current_coTime_ack=r7.get("receiver_ack")=="ESTABLISHED"
    if current_coTime_ack:errors.append("UNSUPPORTED_CURRENT_COTIME_ACK_CLAIM")
    historical=r7.get("coobserve_r6_state")=="PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER"
    # AMBER is cautious, not a verified fault. A verified fatal effect needs separate proof.
    if errors:level="HOLD";headline="Source or runtime status needs verification"
    elif counts["disabled_unverified"] or counts["unrecognized"]:
        level="AMBER";headline="Local front healthy; scheduled-task intent unresolved"
    else:level="TEAL";headline="Local front responding; custody remains unproven"
    report={
       "schema":"CoCivium.CoSingleTray.StatusTruth.R2",
       "observed_utc":now.isoformat(),
       "state":"PASS_READ_ONLY_CLASSIFICATION" if not errors else "HOLD_SOURCE_QUALIFICATION",
       "level":level,"headline":headline,
       "live": {"r7_pid":r7.get("pid"),"bar_visible":ready,
          "native_owner_process_census":"NOT_VERIFIED_BY_THIS_JSON_ONLY",
          "r7_age_seconds":ages["r7"],
          "cotime_source_sample_age_seconds":ages["cotime_sample"],
          "cotime_source_sample_observed_at":r7.get("source_observed_at"),
          "cotime_source_freshness_claim":str(r7.get("source_freshness","UNKNOWN")),
          "cotime_source_cadence_contract":"NOT_ESTABLISHED_BY_STATUS_JSON",
          "guardian_recovery_check":guardpass,
          "guardian_age_seconds":ages["guardian"],
          "guardian_task_tray_singleton":snapshot.get("tray_process_count")==1,
          "task_snapshot_age_seconds":ages["task_snapshot"],
          "historical_r6_local_pickup":historical,
          "current_coTime_receiver_ack":"NOT_ESTABLISHED"},
       "scheduler": {"counts":counts,"items":rows,"task_runtime_durations":"NOT_AVAILABLE_IN_SOURCE",
         "disabled_authority":"NOT_ESTABLISHED","task_exit_codes":"NOT_AVAILABLE_IN_SNAPSHOT"},
       "explanation":{
         "old_guardian_tray_warning":"LIVE_R0_COUNTS_EVERY_NON_READY_STATE_AS_WARNING",
         "corrected_interpretation":"RUNNING_IS_ACTIVE_UNVERIFIED; DISABLED_IS_INTENT_HOLD_NOT_CONFIRMED_FAILURE",
         "no_override":"NO_DISABLED_TASK_WAS_ENABLED_OR_MARKED_HEALTHY",
         "product_target":"ONE_COCIVIUM_OWNED_CONTROL_SURFACE_WITH_SUBSYSTEM_STATUS",
         "additional_tray_icon_created":False,
         "third_party_icons":"MUST_RETAIN_VENDOR_OWNERSHIP_AND_EXPLICIT_LIFECYCLE",
         "native_tray_migration":"NOT_DEPLOYED"},
       "risks":["Legacy CoGuardian tray may still display TASK_WARNING until a source-pinned owner migration",
         "Windows controls icon pinning and visibility",
         "Quit actions in different vendors have different scopes; never collapse into one implicit global Exit",
         "A fresh native UI tick does not prove a fresh CoTime sample; source age is separately reported. A missing chat-rendered UI is not evidence that server work continued",
         "Do not restart or terminate running R7 or other tray apps based on this report"],
       "errors":errors,"nonclaims":NONCLAIMS}
    return report
def esc(v):return html.escape(str(v),quote=True)
def render(r):
    counts=r["scheduler"]["counts"]
    source_age=r["live"]["cotime_source_sample_age_seconds"]
    age_note="unknown" if source_age is None else f"{round(source_age/60,1)} min"
    line=[("CoBar R7",f"PID {r['live']['r7_pid']} · UI tick {round(r['live']['r7_age_seconds'] or 0)} sec · CoTime source {age_note} old"),
          ("Guardian", "Recovery check PASS" if r["live"]["guardian_recovery_check"] else "Recovery not verified"),
          ("Continuity", "SHA-bound local handoff; hosted pickup unproven")]
    rows="".join("<tr><td>"+esc(t["name"])+"</td><td>"+esc(t["task_scheduler_state"])+"</td><td><span class='state "+("hold" if t["severity"]=="hold" else "neutral")+"'>"+esc(t["state_code"])+"</span></td></tr>" for t in r["scheduler"]["items"])
    tiles="".join("<article class='tile'><h3>"+esc(a)+"</h3><p>"+esc(b)+"</p></article>" for a,b in line)
    return """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>CoSingleTray R2 · source age separated</title><style>
:root{color-scheme:dark;--bg:#07161d;--surface:#0e252e;--stroke:#29444c;--dim:#9eb7c0;--text:#e8f5f5;--teal:#6bdccf;--amber:#ffd283;--violet:#c5b7ff}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at 85% -18%,#144b55 0,transparent 53%),var(--bg);font:15px/1.5 'Segoe UI',Arial,sans-serif;color:var(--text)}
main{max-width:1080px;margin:0 auto;padding:30px 28px 48px}header{display:flex;gap:18px;justify-content:space-between;align-items:flex-start;border-bottom:1px solid var(--stroke);padding-bottom:20px}
small,.muted{color:var(--dim)}h1{font-size:27px;margin:6px 0;font-weight:600;letter-spacing:-.5px}h2{font-size:17px;margin:0 0 13px}
.eyebrow{font-size:11px;letter-spacing:1.7px;text-transform:uppercase;color:var(--teal)}
.seal{display:grid;place-items:center;flex:0 0 52px;width:52px;height:52px;border:2px solid var(--teal);border-radius:50%;box-shadow:0 0 24px #3bddd426;position:relative}
.seal:after{content:'';width:17px;height:17px;border-radius:50%;background:var(--teal);box-shadow:0 0 16px var(--teal)}
.hero{margin:23px 0;background:linear-gradient(100deg,#143a41,#12262e);padding:20px 22px;border:1px solid #29676c;border-radius:14px}
.status{font-size:12px;letter-spacing:1px;text-transform:uppercase;color:var(--amber);font-weight:700}.hero h2{font-size:19px;margin:6px 0}.hero p{margin:0;color:#bed2d8}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.tile{padding:17px;border:1px solid var(--stroke);background:var(--surface);border-radius:12px;min-height:110px}
.tile h3{font-size:13px;margin:0 0 11px;color:var(--teal);font-weight:600}.tile p{margin:0}
main section{margin-top:25px}.pair{display:grid;grid-template-columns:minmax(0,1fr) 275px;gap:20px}
table{border-collapse:collapse;width:100%;font-size:13px}th{text-align:left;color:var(--dim);font-size:11px;text-transform:uppercase;letter-spacing:.8px}th,td{padding:10px;border-bottom:1px solid #29434d}td:first-child{overflow-wrap:anywhere}
.state{font-size:10px;letter-spacing:.2px;word-break:break-word}.state.hold{color:var(--amber)}.state.neutral{color:#b5d2db}
aside{border:1px solid var(--stroke);background:var(--surface);border-radius:12px;padding:17px}aside p{margin:8px 0;font-size:13px;color:var(--dim)}
.metric{font-size:32px;font-weight:600;color:var(--amber);line-height:1}.mini{display:flex;gap:9px;align-items:center;margin:11px 0}
.dot{width:8px;height:8px;border-radius:50%;background:var(--teal);display:inline-block}
footer{padding:20px 0 0;color:var(--dim);font-size:12px;border-top:1px solid var(--stroke);margin-top:30px}
details{margin:15px 0;background:#0b2028;border:1px solid var(--stroke);padding:11px 15px;border-radius:9px}summary{cursor:pointer;color:#d2eaea;font-weight:500}
a{color:#91e5d8}kbd{border:1px solid #385866;padding:2px 5px;border-radius:3px}
@media(max-width:770px){main{padding:21px 15px}.grid,.pair{grid-template-columns:1fr}.seal{width:42px;height:42px;flex-basis:42px}h1{font-size:23px}table{font-size:12px}}
</style></head><body><main><header><div><div class="eyebrow">CoAll / Here · CoSingleTray R2</div><h1>One home. Many independent services.</h1><small>Read-only source-bound UX candidate · no new tray owner · """+esc(r["observed_utc"])+"""</small></div><div class="seal" aria-label="Proposed status ring, not deployed icon"></div></header>
<div class="hero"><div class="status">"""+esc(r["level"])+""" · Local observation only</div><h2>"""+esc(r["headline"])+"""</h2><p>Running is not broken. Disabled is not automatically broken either. Neither proves a successful task. Local status is separate from an acknowledged receiver.</p></div>
<div class="grid">"""+tiles+"""</div>
<div class="pair"><section><h2>Guardian task interpretation</h2><table><thead><tr><th>Task</th><th>Observed</th><th>Honest classification</th></tr></thead><tbody>"""+rows+"""</tbody></table></section>
<section><aside><h2>What's unresolved</h2><div class="metric">"""+str(counts["disabled_unverified"])+"""</div><p>Disabled task(s) whose intent has not been established. Never switch them on just to make a status light prettier.</p><div class="mini"><span class="dot"></span><span>Guardian recovery check passing</span></div><p>Current CoTime receiver ACK: <strong>NOT_ESTABLISHED</strong></p><p>Historical R6 pickup: local and source-bound, not new work.</p></aside></section></div>
<section><h2>CoTray convergence contract</h2><p class="muted">One elected CoCivium status and control surface should subsume CoGuardian and the legacy CoCivium tray helper only after source-pinned replacement and rollback. PowerToys, Ollama, chat apps and other vendor utilities remain separately owned. The OS decides tray pin visibility.</p>
<details><summary>Exit controls and recovery</summary><p>Exit CoBar, stop a model, pause an awake utility, quit a chat client, and stop Guardian are different effects. A future unified menu should show the exact target, authority, effect and recovery before each destructive action. There is no working global Quit in this preview.</p></details>
<details><summary>Evidence boundaries</summary><p>Seven selected X2 source objects, task snapshot and native receipts are local observations, not a complete machine or provider-session inventory. Source ages and incomplete receipts must remain visible. No external send, scheduled task modification, native icon creation, or real user acceptance follows from this preview.</p>
<a href="https://github.com/CoCivium/CoCivium/pull/509">Open the existing draft evidence and recovery work</a></details></section>
<footer>Read-only preview · CoSingleTray R2 · UX_ACCEPTANCE_UNPROVEN · no restart, process exit, task enablement or registry edit.</footer></main></body></html>"""
def atomic_new(p,b):
    with p.open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
def main(argv=None):
    ap=argparse.ArgumentParser()
    for k,v in DEFAULT.items():ap.add_argument("--"+k,default=v)
    ap.add_argument("--out",default=None)
    args=ap.parse_args(argv)
    now=datetime.now(timezone.utc)
    data={};sources={}
    try:
        for k in ("r7","guardian","tasks"):
            data[k],sources[k]=read(getattr(args,k))
        report=evaluate(data["r7"],data["guardian"],data["tasks"],now)
        # A previous Head is a recovery pointer only, never an automatic currentness ACK.
        try:head,sources["continuity"]=read(args.continuity)
        except (OSError,ValueError):head={}
        report["continuity"]={"checkpoint_sha256":head.get("checkpoint_sha256"),
              "new_chat_session_receiver_ack":False,
              "status":"POINTER_ONLY_MUST_REVALIDATE"}
    except Exception as ex:
        report={"schema":"CoCivium.CoSingleTray.StatusTruth.R2",
           "observed_utc":now.isoformat(),"state":"HOLD_INPUT_READ_FAILED",
           "error":type(ex).__name__+":"+str(ex)[:160],
           "nonclaims":NONCLAIMS}
    report["source_lineage"]=sources
    if args.out:
        target=Path(args.out)
        target.mkdir(parents=True,exist_ok=True)
        stem=now.strftime("%Y%m%dT%H%M%S%fZ")
        f=target/("snapshot_"+stem+".json")
        raw=(json.dumps(report,indent=2,sort_keys=True)+"\n").encode()
        atomic_new(f,raw)
        if report["state"]=="PASS_READ_ONLY_CLASSIFICATION":
            h=target/("preview_"+stem+".html")
            atomic_new(h,render(report).encode())
            report["html_path"]=str(h)
        report["json_path"]=str(f)
        report["json_sha256"]=dig(raw)
    print(json.dumps({"state":report["state"],"level":report.get("level"),
      "headline":report.get("headline"),"task_counts":report.get("scheduler",{}).get("counts"),
      "paths":{k:report[k] for k in ("json_path","html_path","json_sha256") if k in report},
      "errors":report.get("errors",[])}))
    return 0 if report["state"]=="PASS_READ_ONLY_CLASSIFICATION" else 2
if __name__=="__main__":sys.exit(main())
