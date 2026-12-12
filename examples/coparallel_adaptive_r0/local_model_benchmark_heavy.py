#!/usr/bin/env python3
"""CoParallel model benchmark R0: two warm local models, bounded serial vs concurrent inference.
No hosted-provider traffic, model pulls, new schedulers, source overwrite, UI or platform mutation.
This is a manual one-shot benchmark; never claim that it proves sustained autonomy.
"""
from __future__ import annotations
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib import request
from urllib.error import HTTPError, URLError
from hashlib import sha256
import json, os, sys, time, threading

ROOT=Path(r"D:\CoCivium\CoFarm\CoParallelModelBench_20261130_R1")
BASE="http://127.0.0.1:11434"
MODELS=("qwen3:4b","gemma3:12b")
TASKS={
"qwen3:4b":("Write twelve distinct, concrete test cases for a "
 "synthetic workflow that resumes after a worker crash without duplicate "
 "external effects. For each case describe setup, stimulus, expected observation and falsifier."),
"gemma3:12b":("Write twelve distinct adversarial test cases challenging a claim that two "
 "locally hosted model families prove vendor-independent autonomous agent "
 "coordination. For each case specify a counterexample, observable failure and exact receiver proof.")
}
MAX_SECONDS=180.0
PER_REQUEST_SECONDS=75.0
MAX_PREDICT=320

def digest(b):return sha256(b).hexdigest()
def utc():return datetime.now(timezone.utc).isoformat()
def http_get(path, timeout=7):
    with request.urlopen(BASE+path,timeout=timeout) as resp:
        return json.load(resp)
def query(model,prompt,predict):
    start=time.perf_counter()
    payload=json.dumps({"model":model,"prompt":prompt,"stream":False,"think":False,
                        "keep_alive":"6m","options":{"temperature":0,"num_ctx":1536,"num_predict":predict}}).encode()
    req=request.Request(BASE+"/api/generate",data=payload,headers={"Content-Type":"application/json"},method="POST")
    try:
        with request.urlopen(req,timeout=PER_REQUEST_SECONDS) as res: obj=json.load(res)
        output=obj.get("response")
        if not obj.get("done") or not isinstance(output,str) or not output.strip():
            raise RuntimeError("INCOMPLETE_OR_EMPTY")
        return {"model":model,"state":"PASS","elapsed_ms":round((time.perf_counter()-start)*1000,2),
                "output_sha256":digest(output.encode()),"output_chars":len(output),
                "eval_count":obj.get("eval_count"),"eval_duration_ns":obj.get("eval_duration"),
                "load_duration_ns":obj.get("load_duration"),
                "prompt_eval_count":obj.get("prompt_eval_count"),
                "total_duration_ns":obj.get("total_duration")}
    except Exception as err:
        return {"model":model,"state":"HOLD","elapsed_ms":round((time.perf_counter()-start)*1000,2),
                "error":type(err).__name__+":"+str(err)[:160]}
def stage(kind,iteration):
    t0=time.perf_counter()
    if kind=="serial":
        items=[query(m,TASKS[m],MAX_PREDICT) for m in MODELS]
    else:
        with ThreadPoolExecutor(max_workers=2) as exe:
            futures=[exe.submit(query,m,TASKS[m],MAX_PREDICT) for m in MODELS]
            items=[f.result() for f in futures]
    return {"kind":kind,"trial":iteration,"wall_ms":round((time.perf_counter()-t0)*1000,2),
            "results":items,
            "all_pass":all(x["state"]=="PASS" for x in items)}
def write_exclusive(path, raw):
    with path.open("xb") as f:
        f.write(raw)
        f.flush();os.fsync(f.fileno())
def main():
    start=time.perf_counter()
    stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    out=ROOT/"runs"/stamp
    out.mkdir(parents=True,exist_ok=False)
    record={"schema":"CoAll.CoParallel.LocalInferenceBenchmark.R0","started_utc":utc(),
            "state":"RUNNING","scope":"X2_TWO_LOCAL_MODEL_FAMILIES__LOOPBACK_ONLY",
            "host":"X2","model_names":list(MODELS),"request_timeout_s":PER_REQUEST_SECONDS,
            "total_elapsed_budget_s":MAX_SECONDS,"num_predict":MAX_PREDICT,
            "prompt_sha256":{m:digest(TASKS[m].encode()) for m in MODELS},
            "observations":[],"preflight":{},"warmup":[],"stages":[],
            "effects":{"external_sends":0,"scheduler_mutations":0,"hosted_provider_session_mutations":0,
                       "user_input":0,"model_downloads":0},
            "nonclaims":["LOCAL_MODEL_FAMILIES_NE_INDEPENDENT_HOSTED_PROVIDER_SESSIONS",
                         "BENCHMARK_NE_AUTONOMOUS_AGENT_RELAY","MODEL_OUTPUT_NE_RECEIVER_ACCEPTANCE",
                         "BENCHMARK_TIME_NE_USEFULNESS","ONE_SHOT_NE_SUSTAINED_AUTONOMY",
                         "NO_CANON_COEX_INTEGRATION_OR_PUBLIC_RELEASE"]}
    try:
        available=http_get("/api/tags")
        names={a["name"]:a for a in available.get("models",[])}
        missing=[m for m in MODELS if m not in names]
        if missing:raise ValueError("MODELS_NOT_INSTALLED:"+",".join(missing))
        model_gb=round(sum(names[m]["size"] for m in MODELS)/1e9,2)
        record["preflight"]={"models_installed":True,"model_disk_sizes_gb":model_gb,
                              "initial_loaded_names":[x.get("name") for x in http_get("/api/ps").get("models",[])]}
        if model_gb>14:raise ValueError("MODEL_DISK_SIZE_BUDGET")
        if any(n not in MODELS for n in record["preflight"]["initial_loaded_names"]):
            raise ValueError("HOST_HAS_UNRELATED_ACTIVE_MODEL__DONT_COMPETE")
        for model in MODELS:
            r=query(model,"Reply with exactly: ready",15)
            record["warmup"].append(r)
            print(json.dumps({"warmup":model,"state":r["state"],"ms":r["elapsed_ms"]}),flush=True)
            if r["state"]!="PASS":raise ValueError("WARMUP_FAILED:"+model)
            if time.perf_counter()-start>MAX_SECONDS-60:
                raise TimeoutError("TOTAL_BUDGET_DURING_WARMUP")
        # Counterbalance ordering to reduce simple warm-cache/order bias.
        for index,kinds in enumerate((("serial","parallel"),("parallel","serial")),1):
            for kind in kinds:
                if time.perf_counter()-start>MAX_SECONDS-55:
                    record["observations"].append("TIME_BUDGET_STOP_BEFORE_"+kind)
                    break
                s=stage(kind,index);record["stages"].append(s)
                print(json.dumps({"trial":index,"kind":kind,"wall_ms":s["wall_ms"],
                                  "pass":s["all_pass"]}),flush=True)
                if not s["all_pass"]:raise ValueError("STAGE_NOT_ALL_PASS")
        comparisons=[]
        for i in (1,2):
            a=next((x for x in record["stages"] if x["trial"]==i and x["kind"]=="serial"),None)
            b=next((x for x in record["stages"] if x["trial"]==i and x["kind"]=="parallel"),None)
            if a and b:
                comparisons.append({"trial":i,"serial_ms":a["wall_ms"],"parallel_ms":b["wall_ms"],
                                    "serial_over_parallel":round(a["wall_ms"]/b["wall_ms"],3)})
        record["comparisons"]=comparisons
        if not comparisons:raise ValueError("NO_MATCHED_TRIAL")
        record["state"]="PASS_MATCHED_LOCAL_INFERENCE_TRIALS" if len(comparisons)==2 else "PARTIAL_MATCHED_TRIAL_LOCAL_INFERENCE"
    except Exception as err:
        record["state"]="HOLD_BOUNDED_BENCHMARK"
        record["error"]=type(err).__name__+":"+str(err)[:220]
    finally:
        record["completed_utc"]=utc()
        record["elapsed_seconds"]=round(time.perf_counter()-start,3)
        blob=(json.dumps(record,indent=2,sort_keys=True)+"\n").encode()
        write_exclusive(out/"benchmark.json",blob)
        receipt={"schema":"CoAll.CoParallel.LocalInferenceBenchmarkReceipt.R0",
                 "state":record["state"],"benchmark_sha256":digest(blob),
                 "script_sha256":digest(Path(__file__).read_bytes()),
                 "observed_utc":record["completed_utc"],
                 "elapsed_seconds":record["elapsed_seconds"],
                 "comparisons":record.get("comparisons",[]),
                 "effects":record["effects"],"location":str(out),
                 "hosted_vendor_receiver_ack":False}
        write_exclusive(out/"receipt.json",(json.dumps(receipt,indent=2)+"\n").encode())
        print(json.dumps({"state":record["state"],"elapsed_seconds":record["elapsed_seconds"],
                          "comparisons":record.get("comparisons",[]),"receipt":str(out/"receipt.json"),
                          "error":record.get("error")}),flush=True)
        if record["state"].startswith("HOLD"):sys.exit(2)
if __name__=="__main__":main()
