#!/usr/bin/env python3
"""Independent CoPingPong same-host exact-byte + headless CoOrb QA. No source mutation."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import os
import subprocess
import tempfile
ROOT=Path(r"D:\CoCivium\CoFarm\CoPingPong_AutoPickup_20261130_R0")
EDGE=Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
def hashfile(p):return sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_bytes())
def check(b,name):
    if not b:raise ValueError(name)
def run():
    runs=sorted(x for x in (ROOT/"runs").iterdir() if x.is_dir())
    rr=runs[-1]
    r=load(rr/"run_receipt.json")
    v=load(rr/"verifier_receipt.json")
    replay=load(rr/"replay_suppressed.json")
    packet=load(rr/"inbox"/"message.json")
    response=load(rr/"outbox"/"pong_response.json")
    ack=load(rr/"outbox"/"pong_ack.json")
    send=load(rr/"sender_readproof.json")
    check(r["state"]=="PASS_BOUNDED_AUTOMATIC_LOCAL_RECEIVER_PICKUP","TRANSPORT_NOT_PASS")
    check(hashfile(rr/"verifier_receipt.json")==r["verifier_sha256"],"VERIFIER_SHA")
    check(hashfile(rr/"replay_suppressed.json")==r["replay_sha256"],"REPLAY_SHA")
    check(hashfile(rr/"CoOrb_proof.html")==r["render_sha256"],"RENDER_SHA")
    check(v["passed"]==v["total"]==13 and all(v["checks"].values()),"CHECKS_NOT_PASS")
    check(hashfile(rr/"inbox"/"message.json")==v["evidence_sha256"]["ping_envelope"],"ENVELOPE_SHA")
    check(hashfile(rr/"outbox"/"pong_ack.json")==v["evidence_sha256"]["pong_ack"],"ACK_SHA")
    check(hashfile(rr/"outbox"/"pong_response.json")==v["evidence_sha256"]["pong_response"],"RESP_SHA")
    check(hashfile(rr/"sender_readproof.json")==v["evidence_sha256"]["sender_readproof"],"SEND_SHA")
    check(replay["new_model_calls"]==0 and replay["effects"]==0,"REPLAY_EFFECT")
    check(ack["receiver_pid"]!=packet["sender_pid"],"NOT_SEPARATE_PROCESSES")
    check(send["ack_sha256"]==hashfile(rr/"outbox"/"pong_ack.json"),"SENDER_ACK_SHA")
    model_text=packet["content"]["qwen"]["text"]
    cap_reached=packet["content"]["qwen"]["eval_count"]>=95
    cutoff_heuristic=cap_reached and not model_text.rstrip().endswith((".","!","?","}","]"))
    quality="HOLD_POSSIBLY_TRUNCATED_QWEN_REPLY" if cutoff_heuristic else "NOT_SEMANTICALLY_QUALIFIED"
    qa={"schema":"CoAll.CoPingPong.LocalOrbIndependentQA.R1",
        "observed_utc":datetime.now(timezone.utc).isoformat(),
        "state":"PASS_LOCAL_TRANSPORT_AND_SOURCE_READBACK",
        "transport":"PASS_EXACT_SENDER_RECEIVER_ACK_REPLAY_TAMPER",
        "content_quality":quality,
        "ux_state":"UX_ACCEPTANCE_UNPROVEN",
        "evidence":{"run_sha256":hashfile(rr/"run_receipt.json"),
                    "verifier_sha256":hashfile(rr/"verifier_receipt.json"),
                    "ack_sha256":hashfile(rr/"outbox"/"pong_ack.json"),
                    "html_sha256":r["render_sha256"]},
        "observations":{"qwen_eval_count":packet["content"]["qwen"]["eval_count"],
                        "qwen_ends_with_sentence_terminator":not cutoff_heuristic,
                        "gemma_eval_count":response["answer"]["eval_count"]},
        "screenshots":{},"nonclaims":["VISUAL_RENDER_NE_LIVE_COBAR","SAME_X2_QA_NE_OFF_HOST_RECEIVER",
                                    "MODEL_OUTPUT_NE_READER_ACCEPTANCE","ONE_RUN_NE_ALWAYS_ON"]}
    if not EDGE.exists():qa["browser"]="NOT_INSTALLED"
    else:
        for name,width,height,scale in (("desktop_r1",1360,900,1),("narrow_width_500",500,960,1)):
            out=rr/("qa_"+name+".png")
            with tempfile.TemporaryDirectory(prefix="cocivium_autopickup_qa_") as profile:
                args=[str(EDGE),"--headless=new","--disable-gpu","--disable-extensions",
                      "--disable-background-networking","--hide-scrollbars",
                      "--no-first-run","--no-default-browser-check",
                      "--force-device-scale-factor="+str(scale),
                      "--window-size="+str(width)+","+str(height),
                      "--user-data-dir="+profile,
                      "--screenshot="+str(out),(rr/"CoOrb_proof.html").as_uri()]
                try:
                    proc=subprocess.run(args,timeout=35,capture_output=True)
                    raw=out.read_bytes() if out.exists() else b""
                    png=raw.startswith(b"\x89PNG\r\n\x1a\n")
                    dims=(int.from_bytes(raw[16:20],"big"),int.from_bytes(raw[20:24],"big")) if png else (0,0)
                    qa["screenshots"][name]={"png":png,"dimensions":dims,"sha256":hashfile(out) if png else None,"exit_code":proc.returncode}
                except Exception as ex:qa["screenshots"][name]={"error":type(ex).__name__}
    check(all(x.get("png") for x in qa["screenshots"].values()),"BROWSER_RENDER_FAILED")
    qa["state"]="PASS_LOCAL_TRANSPORT_AND_TWO_BROWSER_RENDERS__CONTENT_QUALITY_HELD"
    qa["responsive_evidence"]="DESKTOP_1360PX_AND_NARROW_500PX_LAYOUTS_VISUALLY_INSPECTABLE__NOT_USER_ACCEPTANCE"
    out=rr/"independent_qa_receipt_R1.json"
    with out.open("x",encoding="utf-8") as f:json.dump(qa,f,indent=2);f.write("\n")
    print(json.dumps({"state":qa["state"],"quality":quality,"screenshots":qa["screenshots"],
                      "qa_sha256":hashfile(out),"path":str(out)},sort_keys=True))
if __name__=="__main__":run()
