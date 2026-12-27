#!/usr/bin/env python3
"""CoParallelProof R0: four independent, read-only CoFarm checks.
No scheduler, network access, model calls, device UI, or changes to source.
Creates a fresh immutable receipt and an accessible source-bound HTML glance.
"""
from __future__ import annotations
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
import hashlib, html, json, os, subprocess, time

ROOT = Path(r"D:\CoCivium\CoFarm")
HERE = ROOT / "CoParallelProof_20261129_R0"
SUP = ROOT / r"CoPrime260903-S1\CoTidalSupervisor\v0_4\state\STATUS.json"
LOCAL = ROOT / r"CoPingPong_NoTouch_20261129_R0\CoPingPong_NoTouch_20261129_R0_receipt.json"
PONG = ROOT / r"CoPingPongRemoteReadback_20261129_R0\PONG_REMOTE_OBSERVER_R0.json"
ACK = ROOT / r"CoPingPongRemoteReadback_20261129_R0\ACK_X2_RECEIVER_R0.json"
ORB = ROOT / r"CoPingPong_CoOrb_Observer_20261129_R1\runs\20261129T210633635238Z"
RECOG = ROOT / "CoRecognition_ContextualFade_20261129_R0"

def sha(blob): return hashlib.sha256(blob).hexdigest()
def read_json(path):
    blob=path.read_bytes()
    data=json.loads(blob)
    if not isinstance(data,dict): raise ValueError("NOT_OBJECT")
    return data,sha(blob)
def checked(c, reason):
    if not c: raise ValueError(reason)
def lane_supervisor():
    x,h=read_json(SUP)
    root=Path(x["last_run_root"])
    permitted=ROOT/r"CoPrime260903-S1\CoTidalSupervisor\v0_4\runs"
    checked(str(root).lower().startswith(str(permitted).lower()+"\\"),"OUTSIDE_RUN_ROOT")
    r,rh=read_json(root/"99_RECEIPT.json")
    checked(rh.lower()==x["last_receipt_sha256"].lower(),"SUPERVISOR_RECEIPT_HASH_MISMATCH")
    checked(r["STATE"]=="PASS_COTIDAL_V04_BOUNDED_PARALLEL_EXECUTION_FANIN","SUPERVISOR_STATE")
    checked(r["PHYSICAL_WIDTH"]==x["physical_width"],"WORKER_WIDTH_DRIFT")
    checked(r["LANES_PASS"]==x["lanes_pass"],"LANES_DRIFT")
    at=datetime.fromisoformat(x["last_run_utc"].replace("Z","+00:00"))
    age=(datetime.now(timezone.utc)-at).total_seconds()
    checked(0<=age<=1800,"SOURCE_STALE_OR_CLOCK_SKEW")
    return {"evidence":[{"source":str(SUP),"sha256":h},{"source":str(root/"99_RECEIPT.json"),"sha256":rh}],
            "observed":{"latest_run_utc":x["last_run_utc"],"physical_width":x["physical_width"],
                        "logical_work_items":x["logical_work_items"],"pass_lanes":x["lanes_pass"],
                        "unbound_seed_families":x["cumulative_seed_families_unbound"]},
            "nonclaim":"LOGICAL_WORK_ITEMS_NE_LIVE_MODEL_SESSIONS"}
def lane_local_models():
    x,h=read_json(LOCAL)
    checked(x["state"]=="PASS_LOCAL_DIFFERENT_MODEL_FAMILIES_TWO_HOPS","NOT_LOCAL_TWO_HOP_PASS")
    checked(x.get("network_boundary")=="127.0.0.1:11434","REMOTE_BOUNDARY")
    checked(x.get("no_human_input") is True,"NO_TOUCH_UNPROVEN")
    hops=x["hops"]
    checked(len(hops)==2,"HOP_COUNT")
    checked(len(set(z["model_family"] for z in hops))==2,"MODEL_FAMILY_COUNT")
    for z in hops:checked(sha(z["output"].encode("utf-8"))==z["output_sha256"],"OUTPUT_SHA_MISMATCH")
    return {"evidence":[{"source":str(LOCAL),"sha256":h}],
            "observed":{"models":[z["model"] for z in hops],"elapsed_ms":[z["elapsed_ms"] for z in hops],
                        "provider_sessions":0},
            "nonclaim":"TWO_LOCAL_MODEL_FAMILIES_NE_INDEPENDENT_HOSTED_PROVIDERS"}
def lane_remote_receiver():
    pong,ph=read_json(PONG)
    ack,ah=read_json(ACK)
    checked(ack["state"]=="EXACT_TWO_OBJECT_LOCAL_READBACK_PASS","ACK_STATE")
    checked(ack["input_return_sha256"].lower()==ph,"PONG_HASH")
    src=Path(ack["upstream_ping_path"])
    allowed=ROOT/r"CoPrime260903-S1\CoTidalSupervisor\v0_4\runs"
    checked(str(src).lower().startswith(str(allowed).lower()+"\\"),"SOURCE_OUTSIDE_ROOT")
    upstream_hash=sha(src.read_bytes())
    checked(upstream_hash==ack["upstream_ping_sha256"].lower(),"UPSTREAM_HASH")
    checked(upstream_hash==pong["ping"]["sha256"].lower(),"PING_CHAIN")
    checked(pong["boundaries"].get("active_cross_vendor_AI_session_handshake") is False,"UNSUPPORTED_PROVIDER_HANDSHAKE")
    return {"evidence":[{"source":str(PONG),"sha256":ph},{"source":str(ACK),"sha256":ah},
                       {"source":str(src),"sha256":upstream_hash}],
            "observed":{"ack_state":ack["state"],"receiver":"X2 separate Python verification process"},
            "nonclaim":"EXACT_LOCAL_READBACK_NE_AUTONOMOUS_PROVIDER_ROUTING"}
def lane_ux_regressions():
    qa,qh=read_json(ORB/"qa_receipt.json")
    snap,sh=read_json(ORB/"snapshot.json")
    checked(qa["source_snapshot_sha256"]==sh,"COORB_SNAPSHOT_HASH")
    checked(qa["state"]=="PASS_STRUCTURE_AND_TWO_LOCAL_HEADLESS_RENDERS","COORB_QA_STATE")
    checked(len(snap["gaps"])>=4,"MISSING_GAP_VISIBILITY")
    file=RECOG/"test_policy.py"
    checked(file.exists(),"RECOGNITION_TEST_SOURCE_MISSING")
    p=subprocess.run(["python","-B","-m","unittest","discover","-s",str(RECOG),"-p","test_policy.py","-q"],
                     capture_output=True,text=True,timeout=15,check=False)
    checked(p.returncode==0 and "Ran 12 tests" in p.stderr,"RECOGNITION_TESTS_FAIL")
    return {"evidence":[{"source":str(ORB/"qa_receipt.json"),"sha256":qh},
                        {"source":str(ORB/"snapshot.json"),"sha256":sh},
                        {"source":str(file),"sha256":sha(file.read_bytes())}],
            "observed":{"CoOrb_headless_renders":2,"CoRecognition_tests":12,
                        "native_CoBar_tested":False},
            "nonclaim":"SYNTHETIC_TESTS_NE_HUMAN_UI_ACCEPTANCE"}
LANES=[("supervisor",lane_supervisor),("local_models",lane_local_models),
       ("remote_receiver",lane_remote_receiver),("ux_regressions",lane_ux_regressions)]
def run_one(name,func):
    t=time.perf_counter()
    try:
        result=func();state="PASS"
    except Exception as exc:
        result={"error":type(exc).__name__+":"+str(exc)[:120],
                "evidence":[],"observed":{},"nonclaim":"FAIL_CLOSED_NO_PROMOTION"}
        state="HOLD"
    return {"name":name,"state":state,"elapsed_ms":round(1000*(time.perf_counter()-t),2),**result}
def execute(width):
    start=time.perf_counter()
    if width==1: rows=[run_one(name,fn) for name,fn in LANES]
    else:
        with ThreadPoolExecutor(max_workers=width) as ex:
            futures=[ex.submit(run_one,name,fn) for name,fn in LANES]
            rows=[f.result() for f in futures]
    return rows,round((time.perf_counter()-start)*1000,2)
def view(obj):
    def esc(x):return html.escape(str(x),quote=True)
    bits=[]
    for r in obj["lanes"]:
        name=esc(r["name"].replace("_"," ").title())
        state=esc(r["state"]);met=esc(json.dumps(r["observed"],ensure_ascii=False))
        bits.append(f"<section class='card'><h2>{name}</h2><strong>{state}</strong><p>{met}</p>"
                    f"<small>{esc(r['nonclaim'])}</small></section>")
    cards="\n".join(bits)
    t=esc(obj["observed_utc"])
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'">
<title>CoParallel | X2 proof wave</title><style>
:root{{color-scheme:dark}}body{{margin:0;background:#0b1120;color:#eaf1ff;font:16px/1.45 system-ui,sans-serif}}
header,main,footer{{max-width:1100px;margin:auto;padding:20px}}h1{{margin:0;font-size:clamp(24px,5vw,36px)}}
.rail{{color:#bba1fa}}.metrics,.cards{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}
.card,.metric{{background:#172338;border:1px solid #40506c;border-radius:15px;padding:15px;overflow-wrap:anywhere}}
.metric b{{font-size:28px;display:block;color:#85e4c9}}.metric span,small{{color:#abc0d6}}h2{{font-size:17px}}
footer{{color:#abc0d6;font-size:13px}}@media(max-width:640px){{.cards,.metrics{{grid-template-columns:1fr}}}}
</style><header><div class="rail">CoCivium / CoParallel / X2</div><h1>Many checks. One evidence view.</h1>
<p>Snapshot observed {t}. Four independent checks were run without a human relay.</p></header>
<main><div class="metrics"><div class="metric"><b>{obj['passed']}/4</b><span>qualified checks</span></div>
<div class="metric"><b>{obj['parallel_ms']} ms</b><span>one concurrent pass, wall time</span></div>
<div class="metric"><b>{obj['sequential_ms']} ms</b><span>one serial baseline, wall time</span></div>
<div class="metric"><b>{obj['comparative_ratio']}</b><span>measured ratio, small sample only</span></div></div>
<h2>CoHereNow</h2><div class="cards">{cards}</div><p>CoNext: automatic cross-provider handoff and human-visible foreground pickup remain HELD.</p></main>
<footer>No credentials, network sends, task mutations, UI takeover or claim of cross-provider autonomy.
This is a time-stamped source check, not an always-on service.</footer></html>"""
def main():
    sequential,ts=execute(1)
    parallel,tp=execute(4)
    # Same result classes, never count two reads as two distinct effect receipts.
    checked([x["state"] for x in sequential]==[x["state"] for x in parallel],"PARALLEL_RESULT_DIVERGENCE")
    for a,b in zip(sequential,parallel):
        checked([v["sha256"] for v in a["evidence"]]==[v["sha256"] for v in b["evidence"]],
                "SOURCE_CHANGED_DURING_PARALLEL_COMPARISON")
    doc={"schema":"CoAll.CoParallel.ProofWave.R0","observed_utc":datetime.now(timezone.utc).isoformat(),
         "scope":"BOUNDED_READ_ONLY_X2","concurrency":4,
         "passed":sum(x["state"]=="PASS" for x in parallel),
         "held":sum(x["state"]=="HOLD" for x in parallel),
         "sequential_ms":ts,"parallel_ms":tp,
         "comparative_ratio":round(ts/tp,2) if tp else None,
         "comparability":"SMALL_SINGLE_RUN_NE_RELIABLE_THROUGHPUT_BENCHMARK",
         "lanes":parallel,
         "effects":{"new_schedulers":0,"provider_sends":0,"task_mutations":0,
                    "browser_input":0,"CoAll_canon_promotions":0},
         "lifecycle":"VERIFIED_LOCAL_ONLY",
         "nonclaims":["PARALLEL_LOGICAL_WORK_NE_MULTIPLE_PROVIDER_SESSIONS",
                      "LOCAL_HASH_NE_OFF_HOST_LANDING","TEST_PASS_NE_RECEIVER_ACCEPTANCE",
                      "VALIDATION_IS_NOT_ACCEPTANCE","NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
                      "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
                      "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY"]}
    if doc["held"]: doc["state"]="HOLD_SOME_LANES"
    else:doc["state"]="PASS_FOUR_INDEPENDENT_READ_ONLY_LANES"
    stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    out=HERE/"runs"/stamp
    out.mkdir(parents=True,exist_ok=False)
    payload=json.dumps(doc,indent=2,ensure_ascii=False,sort_keys=True).encode()+b"\n"
    html_bytes=view(doc).encode()
    for name,b in [("source_snapshot.json",payload),("index.html",html_bytes)]:
        with (out/name).open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
    rec={"schema":"CoAll.CoParallel.ProofWaveReceipt.R0","state":doc["state"],
         "source_snapshot_sha256":sha(payload),"html_sha256":sha(html_bytes),
         "source_script_sha256":sha(Path(__file__).read_bytes()),
         "observed_utc":doc["observed_utc"],"output_dir":str(out),
         "passed":doc["passed"],"held":doc["held"],
         "sequential_ms":ts,"parallel_ms":tp,"speed_ratio_one_trial":doc["comparative_ratio"],
         "reader_ack":False,"coex":False}
    with (out/"receipt.json").open("x",encoding="utf-8") as f:json.dump(rec,f,indent=2);f.write("\n")
    print(json.dumps(rec,sort_keys=True))
    if doc["held"]:raise SystemExit(2)

if __name__=="__main__":main()
