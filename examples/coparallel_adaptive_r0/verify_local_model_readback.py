#!/usr/bin/env python3
"""Independent same-X2 readback of two serial-vs-parallel local-model receipts."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, statistics
ROOT=Path(r"D:\CoCivium\CoFarm")
RUNS=[
(ROOT/r"CoParallelModelBench_20261130_R0", "20261130T113336521216Z", 115),
(ROOT/r"CoParallelModelBench_20261130_R1", "20261130T113529849602Z", 320)]
def digest(data):return hashlib.sha256(data).hexdigest()
def must(cond,label):
    if not cond:raise AssertionError(label)
out={"schema":"CoAll.CoParallel.LocalModelIndependentReadback.R0",
     "observed_utc":datetime.now(timezone.utc).isoformat(),"state":"HOLD",
     "receiver":"X2 independent Python process; same physical host",
     "verified_runs":[],"negative_controls":[],"nonclaims":[
      "LOCAL_X2_READBACK_NE_OFF_HOST_ACK","TWO_MODEL_FAMILIES_NE_HOSTED_PROVIDER_HANDSHAKE",
      "INFERENCE_SPEED_NE_VERIFIED_USEFULNESS","NO_LIVE_COBAR_OR_CROSS_PROVIDER_AUTONOMY"]}
for basedir,stamp,predict in RUNS:
    run=basedir/"runs"/stamp
    r=json.loads((run/"receipt.json").read_text(encoding="utf-8"))
    raw=(run/"benchmark.json").read_bytes()
    data=json.loads(raw)
    must(r["state"]==data["state"]=="PASS_MATCHED_LOCAL_INFERENCE_TRIALS","STATE_NOT_PASS")
    must(r["benchmark_sha256"]==digest(raw),"BENCHMARK_HASH")
    must(r["script_sha256"]==digest((basedir/"benchmark.py").read_bytes()),"SCRIPT_HASH")
    must(data["num_predict"]==predict,"PREDICT_TARGET")
    must(len(data["comparisons"])==2,"MATCHED_TRIAL_COUNT")
    must(len(data["stages"])==4,"STAGE_COUNT")
    must(all(s["all_pass"] and len(s["results"])==2 for s in data["stages"]),"MODEL_STAGE_NOT_PASS")
    must({s["kind"] for s in data["stages"]}=={"serial","parallel"},"MISSING_MODE")
    must(all(v==0 for v in r["effects"].values()),"EFFECTS_NOT_ZERO")
    must(r["hosted_vendor_receiver_ack"] is False,"UNEXPECTED_VENDOR_ACK")
    eval_counts=[z["eval_count"] for s in data["stages"] for z in s["results"]]
    if predict==320:must(min(eval_counts)>=300,"LONG_OUTPUT_NOT_REACHED")
    serial=[x["serial_ms"] for x in data["comparisons"]]
    parallel=[x["parallel_ms"] for x in data["comparisons"]]
    ratio=round(statistics.mean(serial)/statistics.mean(parallel),4)
    out["verified_runs"].append({"source":str(run),"benchmark_sha256":r["benchmark_sha256"],
       "script_sha256":r["script_sha256"],"predict_limit":predict,
       "avg_serial_ms":round(statistics.mean(serial),2),
       "avg_parallel_ms":round(statistics.mean(parallel),2),
       "ratio_serial_over_parallel":ratio,"completion_count":len(eval_counts),
       "min_eval_count":min(eval_counts)})
    out["negative_controls"].append({"test":"tampered_benchmark_bytes_"+str(predict),
       "correctly_rejected":digest(raw+b'X')!=r["benchmark_sha256"]})
must(all(x["correctly_rejected"] for x in out["negative_controls"]),"TAMPER_NOT_DETECTED")
out["state"]="PASS_INDEPENDENT_SAME_HOST_READBACK_2_RUNS"
dest=ROOT/r"CoParallelModelBench_20261130_R1\QA_READBACK_R0.json"
payload=(json.dumps(out,indent=2)+"\n").encode("utf-8")
with dest.open("xb") as f:
    f.write(payload);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":out["state"],"receipt_sha256":digest(payload),"runs":out["verified_runs"],
                  "qa_path":str(dest)},sort_keys=True))
