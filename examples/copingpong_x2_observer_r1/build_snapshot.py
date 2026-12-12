#!/usr/bin/env python3
"""CoPingPong CoOrb observer R1: bounded read-only X2 snapshot.
Reads only explicit CoFarm receipts and Task Scheduler status.
Writes new immutable files under its own runs directory. No agent calls,
device input, network, publisher operations, task modifications or UI launch.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, html, json, os, subprocess

ROOT = Path(r"D:\CoCivium\CoFarm\CoPingPong_CoOrb_Observer_20261129_R1")
COFARM = Path(r"D:\CoCivium\CoFarm")
STATUS = COFARM / r"CoPrime260903-S1\CoTidalSupervisor\v0_4\state\STATUS.json"
LOCAL = COFARM / r"CoPingPong_NoTouch_20261129_R0\CoPingPong_NoTouch_20261129_R0_receipt.json"
ACK = COFARM / r"CoPingPongRemoteReadback_20261129_R0\ACK_X2_RECEIVER_R0.json"
PONG = COFARM / r"CoPingPongRemoteReadback_20261129_R0\PONG_REMOTE_OBSERVER_R0.json"
TASKS = ["CoTidalSessionSupervisor10Min", "CoPing_CopyBlock_InboxProcessor_1min_V05", "CoBarCurrentnessProjection2Min"]

def hash_bytes(data):
    return hashlib.sha256(data).hexdigest()

def load(path):
    raw = path.read_bytes()
    obj = json.loads(raw)
    if not isinstance(obj, dict):
        raise ValueError("NOT_OBJECT:" + path.name)
    return obj, hash_bytes(raw)

def tasks():
    quoted = ",".join("'" + x + "'" for x in TASKS)
    cmd = ("@(" + quoted + ") | ForEach-Object { "
           "$n=$_; $t=Get-ScheduledTask -TaskName $n -ErrorAction SilentlyContinue; "
           "if($t){ $i=Get-ScheduledTaskInfo -TaskName $n; "
           "[PSCustomObject]@{name=$n;state=[string]$t.State;"
           "last_result=$i.LastTaskResult;"
           "last_run_utc=$i.LastRunTime.ToUniversalTime().ToString('o')} } "
           "} | ConvertTo-Json -Compress")
    try:
        p = subprocess.run(["powershell.exe", "-NoLogo", "-NoProfile", "-NonInteractive", "-Command", cmd],
                           capture_output=True, text=True, timeout=24, check=True)
        o=json.loads(p.stdout)
        if isinstance(o, dict): o=[o]
        return {v["name"]: {"state":v["state"],"last_result":v["last_result"],
                            "last_run_utc":v["last_run_utc"]} for v in o}
    except (OSError, subprocess.TimeoutExpired, ValueError, subprocess.CalledProcessError):
        return {x:{"state":"UNKNOWN","last_result":None,"last_run_utc":None} for x in TASKS}

def validate():
    status, status_hash = load(STATUS)
    local, local_hash = load(LOCAL)
    pong, pong_hash = load(PONG)
    ack, ack_hash = load(ACK)
    if status.get("state") != "ACTIVE_BOUNDED_PARALLEL_LOCAL_SUPERVISOR":
        raise ValueError("SUPERVISOR_NOT_QUALIFIED")
    last_root = Path(status["last_run_root"])
    expected_runs = str(COFARM / r"CoPrime260903-S1\CoTidalSupervisor\v0_4\runs").lower() + "\\"
    if not str(last_root).lower().startswith(expected_runs):
        raise ValueError("UNEXPECTED_RUN_ROOT")
    receipt, receipt_hash = load(last_root / "99_RECEIPT.json")
    if receipt_hash.lower() != status["last_receipt_sha256"].lower():
        raise ValueError("SUPERVISOR_RECEIPT_HASH_MISMATCH")
    if receipt.get("STATE") != "PASS_COTIDAL_V04_BOUNDED_PARALLEL_EXECUTION_FANIN":
        raise ValueError("SUPERVISOR_RUN_NOT_PASS")
    if local.get("state") != "PASS_LOCAL_DIFFERENT_MODEL_FAMILIES_TWO_HOPS":
        raise ValueError("LOCAL_TWO_HOP_NOT_PASS")
    hops=local.get("hops",[])
    if len(hops) != 2 or len({x["model_family"] for x in hops}) != 2:
        raise ValueError("MODEL_FAMILY_INDEPENDENCE_NOT_ESTABLISHED")
    if not local.get("no_human_input") or local.get("duplicate_effects") != 0:
        raise ValueError("NO_TOUCH_NOT_ESTABLISHED")
    if local.get("network_boundary") != "127.0.0.1:11434":
        raise ValueError("LOCAL_NETWORK_BOUNDARY")
    if pong.get("schema") != "CoAll.CoPingPong.RemoteObserverReadback.R0":
        raise ValueError("PONG_SCHEMA")
    if ack.get("state") != "EXACT_TWO_OBJECT_LOCAL_READBACK_PASS":
        raise ValueError("NO_X2_RECEIVER_ACK")
    if ack["input_return_sha256"].lower() != pong_hash:
        raise ValueError("PONG_HASH_MISMATCH")
    upstream=Path(ack["upstream_ping_path"])
    origin=COFARM / r"CoPrime260903-S1\CoTidalSupervisor\v0_4\runs"
    if not str(upstream).lower().startswith(str(origin).lower()+"\\"):
        raise ValueError("UPSTREAM_ROOT_UNEXPECTED")
    if hash_bytes(upstream.read_bytes()) != ack["upstream_ping_sha256"].lower():
        raise ValueError("ORIGINAL_PING_HASH_MISMATCH")
    if pong["ping"]["sha256"].lower() != ack["upstream_ping_sha256"].lower():
        raise ValueError("CHAIN_MISMATCH")
    if pong["pong"]["active_cross_vendor_AI_session_handshake"] if "active_cross_vendor_AI_session_handshake" in pong["pong"] else False:
        raise ValueError("UNSUPPORTED_PROVIDER_HANDSHAKE")
    return status,local,pong,ack,receipt,[
        {"name":"CoTidal current status","path":str(STATUS),"sha256":status_hash},
        {"name":"CoTidal newest receipt","path":str(last_root / "99_RECEIPT.json"),"sha256":receipt_hash},
        {"name":"Qwen/Gemma local two-hop","path":str(LOCAL),"sha256":local_hash},
        {"name":"Remote observer PONG","path":str(PONG),"sha256":pong_hash},
        {"name":"Independent X2 receiver ACK","path":str(ACK),"sha256":ack_hash},
    ]

def payload(status, local, pong, ack, receipt, evidence):
    ts=tasks()
    observed=datetime.now(timezone.utc)
    t0=datetime.fromisoformat(status["last_run_utc"].replace("Z","+00:00"))
    age=int((observed-t0).total_seconds())
    state = "CURRENT_BOUNDED_RUN" if 0 <= age <= 1800 else "STALE_OR_CLOCK_SKEW"
    nodes=[
      {"id":"tidal","name":"CoTidal","subtitle":"Local bounded supervisor","state":state,
       "detail":f"{receipt['PHYSICAL_WIDTH']} physical lanes of capacity; {receipt['LOGICAL_WORK_ITEMS']} logical items; {receipt['LANES_PASS']}/{receipt['LANES_TOTAL']} lanes pass.  This is NOT 522 model sessions."},
      {"id":"coping","name":"CoPing","subtitle":"One-minute inbox processor","state":ts["CoPing_CopyBlock_InboxProcessor_1min_V05"]["state"],
       "detail":"Scheduled packet-stage processor. Its exit code does not prove cross-provider delivery."},
      {"id":"local","name":"Qwen ↔ Gemma","subtitle":"Two local model-family hops","state":"PASS_LOCAL_ONE_SHOT",
       "detail":"Two responses in one bounded Ollama loopback test; no hosted provider session involved."},
      {"id":"remote","name":"PONG + X2 ACK","subtitle":"Separate process readback","state":"EXACT_HASH_PASS",
       "detail":"Remote observer file and upstream CoTidal receipt both independently read and hashed by an X2 receiver. No future auto-handoff implied."},
      {"id":"cobar","name":"CoBar / CoOrb","subtitle":"Human-visible currentness","state":ts["CoBarCurrentnessProjection2Min"]["state"],
       "detail":"Task disabled at observation. No current live CoBar projection or independent human-view proof."}
    ]
    edges=[
      {"from":"tidal","to":"remote","kind":"OBSERVED_HISTORICAL","label":"Historical run receipt → observed return → local ACK"},
      {"from":"local","to":"local","kind":"OBSERVED_LOCAL","label":"Qwen output challenged by Gemma"},
      {"from":"coping","to":"cobar","kind":"MISSING","label":"No observed scheduled CoPing → CoBar delivery"},
      {"from":"remote","to":"cobar","kind":"MISSING","label":"No actual live CoBar pickup receipt"},
      {"from":"local","to":"remote","kind":"NOT_PROVEN","label":"Local models and hosted session bus not shown to interoperate"}
    ]
    requirements=[
      {"id":"recurring_autonomous_service","label":"Machine-owned recurring bounded supervisor","proven":ts["CoTidalSessionSupervisor10Min"]["state"]=="Ready" and state=="CURRENT_BOUNDED_RUN",
       "next":"Witness a second scheduled run after interruption and compare source/lease state."},
      {"id":"hosted_cross_vendor","label":"Real two-provider session handshake","proven":False,
       "next":"Qualify two authorized provider endpoints, then bind one consented message and separate receiver ACK."},
      {"id":"no_relay_pong","label":"Automatic CoPing → CoPong delivery, not a connector observation","proven":False,
       "next":"Prove one idempotent push-to-pull work object across independently identified workers."},
      {"id":"live_cobar","label":"Foreground readable CoBar/CoOrb currentness","proven":False,
       "next":"Read actual live window/effect receipt before enabling a previously disabled UI task."},
      {"id":"cross_restart","label":"Off-host restore and failover","proven":False,
       "next":"Verify an independent cold restore with distinct failure domain and no duplicate writer."}
    ]
    return {
      "schema":"CoAll.CoPingPong.CoMapOrbX2Snapshot.R1",
      "state":"LOCAL_PROOF_SNAPSHOT__NOT_ACTIVE_UI_SERVICE",
      "observed_utc":observed.isoformat(),
      "last_supervisor_run_utc":status["last_run_utc"],
      "supervisor_age_seconds":age,
      "task_observations":ts,
      "verified_objects":status["cumulative_verified_objects"],
      "unbound_seed_families":status["cumulative_seed_families_unbound"],
      "nodes":nodes,"edges":edges,
      "gaps":[{"id":x["id"],"question":"What evidence would establish: "+x["label"]+"?","next_proof":x["next"]} for x in requirements if not x["proven"]],
      "evidence":evidence,
      "authority":"READ_ONLY_OBSERVER",
      "effects":{"external_sends":0,"provider_session_mutations":0,"ui_automation":0,"task_mutations":0,"new_schedulers":0},
      "nonclaims":["TWO_MODELS_ONE_HOST_NE_CROSS_PROVIDER_INDEPENDENCE","RECEIVER_ACK_NE_AUTONOMOUS_RELAY","SCHEDULED_TASK_READY_NE_USER_VISIBLE_UX","SOURCE_HASH_NE_USER_BENEFIT","RICK_NOD_NE_RUNNING_WORKER","NO_COEX_OR_CANON"]
    }

TEMPLATE = r"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'">
<title>CoMap / CoOrb | X2 Proof-First Relay</title>
<style>
:root{color-scheme:dark;--bg:#090d16;--panel:#131e2f;--line:#344762;--text:#eef4ff;--muted:#a4b3ca;--violet:#b39bff;--teal:#84ebcd;--warn:#ffbd85}
*{box-sizing:border-box}html,body{margin:0;min-height:100%;background:radial-gradient(circle at 55% 0%,#172943 0%,var(--bg) 57%);color:var(--text);font:16px/1.48 system-ui,"Segoe UI",sans-serif}
header,footer{padding:18px max(18px,3vw);border-bottom:1px solid var(--line)}footer{border-top:1px solid var(--line);border-bottom:0;color:var(--muted);font-size:13px}
header{display:flex;align-items:flex-start;justify-content:space-between;gap:18px;flex-wrap:wrap}
h1{font-size:clamp(22px,3vw,35px);margin:0}h2{font-size:18px;margin:0 0 12px}h3{font-size:15px;margin:0 0 7px}p{margin:7px 0}
.small{font-size:13px;color:var(--muted)}.tag{letter-spacing:.1em;text-transform:uppercase;font-size:11px;color:var(--teal)}
main{max-width:1400px;margin:auto;padding:20px;display:grid;grid-template-columns:minmax(0,1.65fr) minmax(280px,1fr);gap:16px}
.panel{background:linear-gradient(160deg,#132137,#101726);border:1px solid var(--line);border-radius:18px;padding:18px;min-width:0}
button{cursor:pointer;font:inherit;padding:9px 13px;border-radius:10px;border:1px solid var(--line);background:#18273a;color:var(--text)}
button[aria-pressed=true]{border-color:var(--teal);background:#204338}button:focus-visible{outline:2px solid var(--teal);outline-offset:3px}
.controls{display:flex;gap:6px;align-items:center;flex-wrap:wrap}
.metrics{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:14px 0}
.metric{background:#111c2d;border:1px solid var(--line);padding:12px;border-radius:12px}
.metric b{font-size:21px;display:block}.metric span{font-size:12px;color:var(--muted)}
.orb{position:relative;min-height:390px;display:grid;align-content:center;justify-items:center;gap:12px}
.planet{width:190px;height:190px;border-radius:50%;display:grid;place-content:center;text-align:center;border:1px solid var(--violet);box-shadow:0 0 0 22px #b39bff12,0 0 0 58px #b39bff08,inset 0 0 50px #6039ad4a}
.planet strong{font-size:36px}.planet small{font-size:12px;color:var(--muted)}.warning{color:var(--warn)}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px}
.node{background:#19283b;border:1px solid var(--line);border-radius:13px;padding:14px;text-align:left;min-height:103px}
.node strong{display:block;color:var(--teal)}.node small{display:block;color:var(--muted);margin-top:6px}
.node[data-kind=held]{border-style:dashed;border-color:#886f62}
.detail{min-height:102px;border-left:3px solid var(--violet);padding:12px;background:#111b2d;margin-top:12px;border-radius:6px}
.relations{display:grid;gap:6px}.relation{font-size:13px;border-bottom:1px solid var(--line);padding:7px 0}.relation b{color:var(--violet)}.relation.missing b{color:var(--warn)}
.gap{padding:10px 0;border-bottom:1px solid var(--line)}.gap strong{font-size:14px}.gap p{font-size:13px;color:var(--muted)}
#textView{display:none;grid-column:1/-1}#textView ol{padding-left:22px}#textView li{margin:9px 0}
aside .panel+ .panel{margin-top:14px}
#mapView[hidden],#orbView[hidden],#textView[hidden]{display:none!important}
@media(max-width:900px){main{grid-template-columns:1fr}.metrics{grid-template-columns:repeat(3,1fr)}}
@media(max-width:490px){.cards{grid-template-columns:1fr}.metrics{grid-template-columns:1fr 1fr}.node{min-height:80px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style></head><body>
<header><div><div class="tag">CoCivium • X2 • source-bound glance</div><h1>CoPing ↔ CoPong <span style="color:var(--violet)">CoMap / CoOrb</span></h1><p class="small">Many observers, one elected writer. Missing edges stay visible.</p></div>
<div class="controls" aria-label="Choose view"><button data-view="map" aria-pressed="true">CoMap</button><button data-view="orb" aria-pressed="false">CoOrb</button><button data-view="text" aria-pressed="false">Text / evidence</button></div></header>
<main>
<section class="panel" id="mapView"><h2>What is actually connected?</h2><p class="small" id="observed"></p>
<div class="metrics"><div class="metric"><b id="proven">—</b><span>hash-checked source objects</span></div><div class="metric"><b id="gaps">—</b><span>unproven joins</span></div><div class="metric"><b id="families">—</b><span>unbound seed families</span></div></div>
<div class="cards" id="nodes"></div><div id="nodeDetail" class="detail" role="status" aria-live="polite">Select a node to inspect its evidence boundary.</div>
<h3 style="margin-top:24px">CoRelations</h3><div id="edges" class="relations"></div></section>
<section class="panel" id="orbView" hidden><h2>Quiet CoOrb</h2><div class="orb"><div class="planet"><strong id="orbNum">—</strong><small>source objects checked</small></div><p class="warning">True cross-provider autonomy: NOT VERIFIED</p><p class="small" id="orbAge"></p></div></section>
<aside><section class="panel"><h2>CoHereNow</h2><p><strong>Local supervisor:</strong> <span id="supervisor"></span></p><p><strong>CoPing:</strong> <span id="coping"></span></p><p><strong>Live CoBar:</strong> <span id="cobar"></span></p><p class="small">A scheduled task's existence and successful exit are not a user's on-screen experience.</p></section>
<section class="panel"><h2>What needs proving next?</h2><div id="gapList"></div></section></aside>
<section class="panel" id="textView" hidden><h2>Accessible text and provenance</h2><p id="disclosure"></p><h3>Source observations</h3><ol id="sourceList"></ol><h3>Limits</h3><ol id="nonclaims"></ol></section>
</main><footer>Read-only, point-in-time snapshot. No input capture, external network, model calls, scheduled mutation, or automatic provider-session control. A fresh observation needs a new qualified run. <span id="footerTime"></span></footer>
<script type="application/json" id="payload">__PAYLOAD__</script>
<script>
(() => {"use strict";
 const d=JSON.parse(document.getElementById("payload").textContent);
 const el=id=>document.getElementById(id);
 const line=(tag,txt,parent)=>{const x=document.createElement(tag);x.textContent=txt;parent.appendChild(x);return x};
 el("observed").textContent="Observed UTC: "+d.observed_utc+" • newest supervisor run: "+d.last_supervisor_run_utc;
 el("proven").textContent=d.evidence.length;
 el("gaps").textContent=d.gaps.length;el("families").textContent=d.unbound_seed_families;
 el("orbNum").textContent=d.evidence.length;el("orbAge").textContent="Source age at snapshot: "+d.supervisor_age_seconds+" seconds";
 el("footerTime").textContent="Snapshot: "+d.observed_utc;
 const t=d.task_observations;el("supervisor").textContent=t.CoTidalSessionSupervisor10Min.state;
 el("coping").textContent=t.CoPing_CopyBlock_InboxProcessor_1min_V05.state;
 el("cobar").textContent=t.CoBarCurrentnessProjection2Min.state;
 for(const n of d.nodes){const b=document.createElement("button");b.className="node";b.type="button";
  const held=/DISABLED|UNKNOWN|NOT|STALE/.test(n.state.toUpperCase());b.dataset.kind=held?"held":"observed";
  line("strong",n.name,b);line("small",n.state+" • "+n.subtitle,b);
  b.onclick=()=>{el("nodeDetail").textContent=n.name+": "+n.detail};el("nodes").appendChild(b)}
 for(const edge of d.edges){const p=document.createElement("div");p.className="relation "+(edge.kind==="MISSING"?"missing":"");line("b",edge.kind+" ",p);line("span",edge.label,p);el("edges").appendChild(p)}
 for(const gap of d.gaps){const x=document.createElement("div");x.className="gap";line("strong",gap.question,x);line("p",gap.next_proof,x);el("gapList").appendChild(x)}
 for(const source of d.evidence)line("li",source.name+" | SHA-256 "+source.sha256+" | "+source.path,el("sourceList"));
 for(const limit of d.nonclaims)line("li",limit,el("nonclaims"));
 el("disclosure").textContent="This is a snapshot, not a live autonomous bus. The CoOrb and CoMap views render one immutable source object.";
 document.querySelectorAll("[data-view]").forEach(b=>b.addEventListener("click",()=>{const mode=b.dataset.view;
  for(const x of document.querySelectorAll("[data-view]"))x.setAttribute("aria-pressed",String(x===b));
  el("mapView").hidden=mode!=="map";el("orbView").hidden=mode!=="orb";el("textView").hidden=mode!=="text";
 }));
})();
</script></body></html>"""

def main():
    args=validate()
    doc=payload(*args)
    encoded=json.dumps(doc,ensure_ascii=True,separators=(",",":"),sort_keys=True).replace("<",r"\u003c")
    page=TEMPLATE.replace("__PAYLOAD__",encoded)
    if "__PAYLOAD__" in page:
        raise ValueError("UNRESOLVED_TEMPLATE")
    at=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    target=ROOT / "runs" / at
    target.mkdir(parents=True,exist_ok=False)
    files={"snapshot.json":(json.dumps(doc,indent=2)+"\n").encode(),
           "index.html":page.encode("utf-8")}
    for name,raw in files.items():
        with (target/name).open("xb") as f:
            f.write(raw)
            f.flush();os.fsync(f.fileno())
    receipt={"schema":"CoAll.CoPingPong.CoOrbObserverReceipt.R1",
             "state":"PASS_IMMUTABLE_LOCAL_SNAPSHOT" if doc["task_observations"]["CoTidalSessionSupervisor10Min"]["state"]=="Ready" else "HOLD_SUPERVISOR_TASK_UNKNOWN",
             "observed_utc":doc["observed_utc"],"snapshot_sha256":hash_bytes(files["snapshot.json"]),
             "html_sha256":hash_bytes(files["index.html"]),
             "evidence_count":len(doc["evidence"]),"gap_count":len(doc["gaps"]),
             "render_route":str(target/"index.html"),"nonclaims":doc["nonclaims"],"new_scheduler":False}
    with (target/"receipt.json").open("x",encoding="utf-8") as f:
        json.dump(receipt,f,indent=2);f.write("\n")
    print(json.dumps({"state":receipt["state"],"render_route":receipt["render_route"],
                      "html_sha256":receipt["html_sha256"],"gaps":receipt["gap_count"],
                      "evidence":receipt["evidence_count"]},sort_keys=True))

if __name__=="__main__": main()
