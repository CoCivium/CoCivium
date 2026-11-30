#!/usr/bin/env python3
"""X2 CoPingPong R0: one-shot automatic local receiver pickup, negative cases, and CoOrb glance.
No hosted vendor session, model downloads, external sends, scheduled tasks, UI hooks or source overwrite.
"""
from __future__ import annotations
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from urllib import request
import html
import json
import os
import subprocess
import sys
import time

ROOT = Path(r"D:\CoCivium\CoFarm\CoPingPong_AutoPickup_20261130_R0")
SOURCE = Path(r"D:\CoCivium\CoFarm\CoParallelModelBench_20261130_R1\QA_READBACK_R0.json")
API = "http://127.0.0.1:11434/api/generate"
SCHEMA = "CoAll.CoPingPong.IsolatedLocalAutoPickup.R0"

def utc(): return datetime.now(timezone.utc).isoformat()
def sha(blob): return sha256(blob).hexdigest()
def read(path):
    b=path.read_bytes()
    v=json.loads(b)
    if not isinstance(v,dict):raise ValueError("NOT_JSON_OBJECT")
    return v,sha(b)
def encode(v):
    return (json.dumps(v,sort_keys=True,indent=2,ensure_ascii=True)+"\n").encode("utf-8")
def exclusive(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    blob=data if isinstance(data,bytes) else encode(data)
    with path.open("xb") as out:
        out.write(blob);out.flush();os.fsync(out.fileno())
    return sha(blob)
def model(name,prompt,tokens):
    data=json.dumps({"model":name,"prompt":prompt,"stream":False,"think":False,
                     "keep_alive":0,"options":{"temperature":0,"num_ctx":1536,"num_predict":tokens}}).encode()
    req=request.Request(API,data=data,headers={"Content-Type":"application/json"},method="POST")
    t=time.monotonic()
    with request.urlopen(req,timeout=110) as resp: result=json.load(resp)
    output=result.get("response")
    if not result.get("done") or not isinstance(output,str) or not output.strip():
        raise ValueError("MODEL_DID_NOT_RETURN_TEXT")
    return {"model":name,"text":output.strip(),"text_sha256":sha(output.strip().encode()),
            "elapsed_ms":round((time.monotonic()-t)*1000,1),
            "eval_count":result.get("eval_count"),"load_duration_ns":result.get("load_duration")}
def check_packet(v,expected_source_hash,src_path):
    if v.get("schema")!=SCHEMA:raise ValueError("SCHEMA")
    if v.get("authority")!="LOCAL_SYNTHETIC_NO_EXTERNAL_EFFECT":raise ValueError("AUTHORITY")
    if v.get("destination")!="X2_Local_GemmaPong":raise ValueError("RECEIVER_ID")
    if v.get("source_sha256")!=expected_source_hash:raise ValueError("SOURCE_PIN_MISMATCH")
    if v.get("source_path")!=str(src_path):raise ValueError("SOURCE_PATH")
    if sha(src_path.read_bytes())!=expected_source_hash:raise ValueError("SOURCE_CHANGED")
    if v.get("content_sha256")!=sha(encode(v.get("content"))):raise ValueError("CONTENT_TAMPERED")
    if not isinstance(v.get("work_id"),str) or not v["work_id"].startswith("CoPingPong.X2.AutoPickup."):
        raise ValueError("WORK_ID")
    if v["content"].get("qwen",{}).get("text_sha256")!=sha(v["content"]["qwen"]["text"].encode()):
        raise ValueError("QWEN_TEXT_HASH")
    if len(v["content"]["qwen"]["text"])>2500:raise ValueError("OVERSIZED_SOURCE")
    return True
def sender(run,expected):
    result=model("qwen3:4b","/no_think\nPropose one reproducible test for an automatic local task pickup that does not need a human to copy messages. Mention separate receiver ACK and no hosted-session claim. Reply in 50 words maximum.",95)
    content={"question":"Can an isolated receiver automatically pick up and acknowledge a file-backed Qwen message?",
             "qwen":result,"limits":"PUBLIC_SAFE_SYNTHETIC_LOCAL"}
    packet={"schema":SCHEMA,"work_id":"CoPingPong.X2.AutoPickup."+run.name,
            "sender":"X2_Local_QwenPing","sender_pid":os.getpid(),"destination":"X2_Local_GemmaPong",
            "authority":"LOCAL_SYNTHETIC_NO_EXTERNAL_EFFECT","source_path":str(SOURCE),
            "source_sha256":expected,"created_utc":utc(),"content":content,
            "content_sha256":sha(encode(content))}
    check_packet(packet,expected,SOURCE)
    tmp=run/"inbox"/"message.staged"
    end=run/"inbox"/"message.json"
    exclusive(tmp,packet)
    if end.exists():raise ValueError("ALREADY_PUBLISHED")
    os.rename(tmp,end)
    print("PING_PUBLISHED "+sha(end.read_bytes()),flush=True)
    until=time.monotonic()+135
    while time.monotonic()<until:
        ackpath=run/"outbox"/"pong_ack.json"
        if ackpath.exists():
            ack,_=read(ackpath)
            if ack.get("work_id")!=packet["work_id"]:raise ValueError("ACK_WORK_ID")
            if ack.get("input_sha256")!=sha(end.read_bytes()):raise ValueError("ACK_INPUT_HASH")
            if ack.get("source_sha256")!=expected:raise ValueError("ACK_SOURCE_HASH")
            if ack.get("receiver_pid")==os.getpid():raise ValueError("SAME_PROCESS")
            response=response_path=run/"outbox"/"pong_response.json"
            if not response_path.exists():raise ValueError("ACK_NO_RESPONSE")
            response,resph=read(response_path)
            if ack.get("response_sha256")!=resph:raise ValueError("ACK_RESPONSE_HASH")
            if response.get("answer",{}).get("text_sha256")!=sha(response["answer"]["text"].encode()):
                raise ValueError("ANSWER_HASH")
            exclusive(run/"sender_readproof.json",{
                "schema":"CoAll.CoPingPong.SenderExactReadproof.R0","state":"PASS_SENDER_READS_PONG_ACK",
                "observed_utc":utc(),"work_id":packet["work_id"],"sender_pid":os.getpid(),
                "receiver_pid":ack["receiver_pid"],"input_sha256":ack["input_sha256"],
                "ack_sha256":sha(ackpath.read_bytes()),"response_sha256":resph,
                "no_human_relay":True,"new_schedulers":0})
            print("PING_ACK_READPROOF_PASS",flush=True);return
        time.sleep(.12)
    raise TimeoutError("PONG_ACK_NOT_RECEIVED")
def receiver(run,expected):
    until=time.monotonic()+145
    p=run/"inbox"/"message.json"
    while not p.exists() and time.monotonic()<until:time.sleep(.12)
    if not p.exists():raise TimeoutError("NO_PING_WORK_OBJECT")
    packet,ph=read(p)
    check_packet(packet,expected,SOURCE)
    ackpath=run/"outbox"/"pong_ack.json"
    if ackpath.exists():
        ack,_=read(ackpath)
        if ack.get("input_sha256")!=ph:raise ValueError("ACK_COLLISION")
        exclusive(run/"replay_suppressed.json",{"state":"PASS_DUPLICATE_SUPPRESSED","work_id":packet["work_id"],
                   "existing_ack_sha256":sha(ackpath.read_bytes()),"new_model_calls":0,"effects":0})
        print("REPLAY_SUPPRESSED",flush=True);return
    answer=model("gemma3:12b","Critique this local automatic pickup proposal in 70 words maximum. Name one essential missing proof of a truly independent cross-vendor handoff. Text: "+packet["content"]["qwen"]["text"],120)
    output={"schema":"CoAll.CoPingPong.LocalModelResponse.R0","work_id":packet["work_id"],
            "receiver":"X2_Local_GemmaPong","receiver_pid":os.getpid(),"observed_utc":utc(),
            "input_sha256":ph,"answer":answer}
    rh=exclusive(run/"outbox"/"pong_response.json",output)
    ack={"schema":"CoAll.CoPingPong.LocalReceiverAck.R0","state":"PASS_EXACT_RECEIVER_PICKUP",
         "work_id":packet["work_id"],"receiver":"X2_Local_GemmaPong","receiver_pid":os.getpid(),
         "observed_utc":utc(),"input_sha256":ph,"source_sha256":expected,"response_sha256":rh,
         "accepted_count":1,"external_effects":0,"hosted_provider_sessions":0}
    exclusive(ackpath,ack)
    print("PONG_AUTOPICKUP_AND_ACK_PASS",flush=True)
def verify(run,expected):
    packet,ph=read(run/"inbox"/"message.json")
    ack,ah=read(run/"outbox"/"pong_ack.json")
    response,rh=read(run/"outbox"/"pong_response.json")
    sender,sh=read(run/"sender_readproof.json")
    check_packet(packet,expected,SOURCE)
    checks={
        "ACK_EXACT_INPUT":ack["input_sha256"]==ph,
        "ACK_EXACT_SOURCE":ack["source_sha256"]==expected,
        "RESPONSE_EXACT":ack["response_sha256"]==rh,
        "SEPARATE_PROCESS":ack["receiver_pid"]!=packet["sender_pid"],
        "SENDER_READS_ACK":sender["ack_sha256"]==ah,
        "WORK_ID":packet["work_id"]==ack["work_id"]==response["work_id"]==sender["work_id"],
        "MODEL_FAMILIES":packet["content"]["qwen"]["model"]=="qwen3:4b" and response["answer"]["model"]=="gemma3:12b",
        "MODEL_OUTPUTS_HASHED":response["answer"]["text_sha256"]==sha(response["answer"]["text"].encode()),
        "SINGLE_ACCEPTED_RESULT":ack["accepted_count"]==1,
        "NO_EXTERNAL_EFFECTS":ack["external_effects"]==0,
        "NO_HOSTED_VENDOR_SESSION":ack["hosted_provider_sessions"]==0
    }
    bad=json.loads(json.dumps(packet))
    bad["content"]["question"]="tampered after content pin"
    tamper_rejected=False
    try:check_packet(bad,expected,SOURCE)
    except ValueError:tamper_rejected=True
    checks["TAMPER_REJECTED"]=tamper_rejected
    wrong=json.loads(json.dumps(packet));wrong["destination"]="wrong-receiver"
    wrong_rejected=False
    try:check_packet(wrong,expected,SOURCE)
    except ValueError:wrong_rejected=True
    checks["WRONG_RECEIVER_REJECTED"]=wrong_rejected
    if not all(checks.values()):raise ValueError("VERIFIER_CHECKS_FAILED:"+json.dumps(checks))
    exclusive(run/"verifier_receipt.json",{
        "schema":"CoAll.CoPingPong.IndependentSameHostVerifier.R0","state":"PASS_LOCAL_AUTO_PICKUP_WITH_RECEIVER_ACK",
        "observed_utc":utc(),"observer_pid":os.getpid(),
        "sender_pid":packet["sender_pid"],"receiver_pid":ack["receiver_pid"],
        "checks":checks,"passed":sum(checks.values()),"total":len(checks),
        "evidence_sha256":{"ping_envelope":ph,"pong_ack":ah,"pong_response":rh,
                           "sender_readproof":sh,"source":expected},
        "lifecycle":"PICKED_UP_LOCAL_BOUNDED_RECEIVER_ONLY",
        "nonclaims":["NOT_PERSISTENT_AUTOWAKE_AFTER_TOOL_SESSION","NOT_EXTERNAL_HOSTED_VENDOR_SESSIONS",
                     "NOT_SECOND_FAILURE_DOMAIN","NOT_FOREGROUND_COBAR","NOT_CANON_COEX"]})
    print("INDEPENDENT_VERIFIER_PASS",flush=True)
def replay(run,expected):
    receiver(run,expected)
    result,_=read(run/"replay_suppressed.json")
    if result.get("state")!="PASS_DUPLICATE_SUPPRESSED":raise ValueError("REPLAY_GATE")
def page(run):
    receipt,_=read(run/"verifier_receipt.json")
    ack,_=read(run/"outbox"/"pong_ack.json")
    e=lambda x:html.escape(str(x),quote=True)
    labels=[
       ("CoPing Qwen worker","Observed message produced in its own process"),
       ("CoPong Gemma worker","Message picked up without manual relay, separate process"),
       ("Receiver ACK","Exact input and response hashes matched"),
       ("Replay/tamper guard","Duplicate suppressed and tamper/wrong recipient rejected"),
       ("CoOrb foreground","HELD: local file view only, not bound to live desktop"),
       ("Provider independence","HELD: both models share one X2/Ollama host")
    ]
    cards="".join("<article><b>"+e(a)+"</b><p>"+e(b)+"</p></article>" for a,b in labels)
    markup=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'">
<title>CoPing ↔ CoPong | CoOrb X2 proof</title><style>
:root{{color-scheme:dark}}body{{margin:0;background:#0b1020;color:#e7f2ff;font:16px/1.5 system-ui,sans-serif}}
main{{max-width:960px;margin:auto;padding:24px}}h1{{font-size:clamp(24px,5vw,34px);margin:6px 0}}h2{{font-size:18px}}.tiny{{color:#a8b9da;font-size:13px}}.state{{color:#84e4ca;font-weight:700}}
.grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:20px}}article{{border:1px solid #364661;border-radius:16px;padding:18px;background:#162137;min-width:0;overflow-wrap:anywhere}}
article p{{font-size:14px;color:#b0c2d9}}footer{{margin-top:24px;color:#a8b9da;font-size:13px}}@media(max-width:650px){{.grid{{grid-template-columns:1fr}}}}
</style></head><body><main><div class="tiny">CoCivium / X2 / one-shot source-bound proof</div>
<h1>CoPing ↔ CoPong</h1><p class="state">{e(receipt["state"])}</p>
<p>Two distinct local processes; Qwen message → Gemma response → receiver ACK → sender readback. No human copied a message during this run.</p>
<div class="grid">{cards}</div><footer>Observed {e(receipt["observed_utc"])} UTC. Work identity {e(ack["work_id"])}. This is not an always-on service or independent hosted-vendor session bus. No new scheduler, public send, desktop control, or claim of CoEx/canon.</footer>
</main></body></html>"""
    exclusive(run/"CoOrb_proof.html",markup.encode())
def orchestrate():
    s=SOURCE.read_bytes();src_sha=sha(s)
    source_obj=json.loads(s)
    if source_obj.get("state")!="PASS_INDEPENDENT_SAME_HOST_READBACK_2_RUNS":
        raise ValueError("UNQUALIFIED_SOURCE")
    stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    run=ROOT/"runs"/stamp
    run.mkdir(parents=True,exist_ok=False)
    script=str(Path(__file__).resolve())
    def spawn(role):
        out=(run/(role+".stdout.log")).open("xb");err=(run/(role+".stderr.log")).open("xb")
        p=subprocess.Popen([sys.executable,"-B",script,"--role",role,"--run",str(run),"--sha",src_sha],
                           stdin=subprocess.DEVNULL,stdout=out,stderr=err)
        out.close();err.close();return p
    begin=time.monotonic()
    processes={}
    try:
        processes["receiver"]=spawn("receiver")
        time.sleep(.18)
        processes["sender"]=spawn("sender")
        # Each worker runs in its own process; the parent does not relay content.
        for role in ("sender","receiver"):
            rc=processes[role].wait(timeout=200)
            if rc!=0:raise RuntimeError(role+"_EXIT_"+str(rc))
        for role in ("verify","replay"):
            processes[role]=spawn(role)
            rc=processes[role].wait(timeout=25)
            if rc!=0:raise RuntimeError(role+"_EXIT_"+str(rc))
        page(run)
        verifier,vh=read(run/"verifier_receipt.json")
        replay_obj,replay_sha=read(run/"replay_suppressed.json")
        summary={"schema":"CoAll.CoPingPong.AutoPickupRunReceipt.R0",
            "state":"PASS_BOUNDED_AUTOMATIC_LOCAL_RECEIVER_PICKUP",
            "observed_utc":utc(),"work_id":"CoPingPong.X2.AutoPickup."+stamp,
            "duration_seconds":round(time.monotonic()-begin,2),
            "source_sha256":src_sha,"verifier_sha256":vh,"replay_sha256":replay_sha,
            "check_count":verifier["passed"],"render_sha256":sha((run/"CoOrb_proof.html").read_bytes()),
            "separate_processes":{"receiver_pid":processes["receiver"].pid,"sender_pid":processes["sender"].pid,
                                  "verify_pid":processes["verify"].pid,"replay_pid":processes["replay"].pid},
            "new_schedulers":0,"external_sends":0,"hosted_provider_sessions":0,
            "manual_relay_during_run":0,"live_CoBar_receiver_ack":False,
            "cross_host_receiver_ack":False,"sustained_unattended_runtime":False,
            "nonclaims":["AUTO_PICKUP_WHILE_WORKER_RUNNING_NE_UNATTENDED_PERSISTENT_WAKE",
                         "ONE_HOST_OLLAMA_NE_TWO_HOSTED_VENDOR_SESSIONS",
                         "LOCAL_RECEIVER_ACK_NE_COBAR_INTEGRATION","NO_COEX_CANON_PUBLIC_RELEASE"]}
        exclusive(run/"run_receipt.json",summary)
        print(json.dumps({"state":summary["state"],"run_root":str(run),
                          "checks":summary["check_count"],"duration_seconds":summary["duration_seconds"],
                          "html_sha256":summary["render_sha256"],"new_schedulers":0},sort_keys=True),flush=True)
    except Exception as ex:
        for p in processes.values():
            if p.poll() is None:
                p.terminate()
                try:p.wait(timeout=3)
                except subprocess.TimeoutExpired:p.kill()
        hold={"schema":"CoAll.CoPingPong.AutoPickupRunReceipt.R0","state":"HOLD_LOCAL_AUTOPICKUP",
              "observed_utc":utc(),"error":type(ex).__name__+":"+str(ex)[:200],
              "new_schedulers":0,"external_sends":0,"hosted_provider_sessions":0}
        exclusive(run/"hold_receipt.json",hold)
        print(json.dumps({"state":hold["state"],"error":hold["error"],"run_root":str(run)}),flush=True)
        raise
def main():
    args=sys.argv[1:]
    if not args:orchestrate();return
    if len(args)!=6 or args[0]!="--role" or args[2]!="--run" or args[4]!="--sha":
        raise ValueError("EXPECTED --role NAME --run PATH --sha DIGEST")
    role=args[1];run=Path(args[3]);expected=args[5]
    if run.parent.resolve()!=(ROOT/"runs").resolve():raise ValueError("RUN_OUTSIDE_DEDICATED_ROOT")
    if len(expected)!=64:raise ValueError("INVALID_DIGEST")
    if role=="sender":sender(run,expected)
    elif role=="receiver":receiver(run,expected)
    elif role=="verify":verify(run,expected)
    elif role=="replay":replay(run,expected)
    else:raise ValueError("INVALID_ROLE")
if __name__=="__main__":main()
