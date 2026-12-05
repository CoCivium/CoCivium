#!/usr/bin/env python3
"""Independent X2 staged R5-R6 WorkPad QA, no live UI or scheduler change."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import json, os, subprocess, sys

ROOT=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoBarR5_CoObserveR6_ShadowAdmission_20261130_R0")
LIVE=Path(r"D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_WorkPad_Candidate_R0")
RECEIVER=Path(r"D:\CoCivium\CoFarm\CoObserve_IsolatedReceiver_20261130_R6")
def digest(p):return sha256(p.read_bytes()).hexdigest()
def verify(ok,code):
    if not ok:raise ValueError(code)
def main():
    record={"schema":"CoCivium.CoBarR5.CoObserveR6.StagedNativeReadback.R0",
            "observed_utc":datetime.now(timezone.utc).isoformat(),
            "state":"HOLD_STAGED_READBACK",
            "live_runtime_mutation":False,"source_mutation":False,
            "new_schedulers":0,"external_sends":0,
            "actual_live_R5_receives_R6":False,
            "human_ux_accepted":False,
            "nonclaims":["STAGED_NATIVE_TEST_NE_LIVE_CO_BAR_ADOPTION",
                         "R6_ISOLATED_ACK_NE_R5_RECEIVER_ACK",
                         "LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
                         "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
                         "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
                         "HASHING_IS_NOT_SEMANTIC_INGESTION",
                         "DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY"]}
    try:
        r2=LIVE/"CoBarWorkPadR2.ps1"
        live_starter=LIVE/"Start-CoDesktopR5_R2.ps1"
        r4=LIVE/"CoBarWorkPadR4.ps1"
        r4start=LIVE/"Start-CoDesktopR5_R4.ps1"
        adapter=ROOT/"CoR6ShadowAdapterR1.ps1"
        ack=RECEIVER/"RECEIVER_ACK_R6.json"
        verify(digest(r2)=="efa8ac15d39f0623a2af7162add5a733476d2d9cd1b6d98a0873ec3ce2f49e07","LIVE_MODULE_SHA_CHANGED")
        verify(digest(live_starter)=="a81e2ee54dad2924524635f6cf026d2915bf9b1bf34ddf113ef3c2b16bf40d9d","LIVE_STARTER_SHA_CHANGED")
        verify(digest(ack)=="84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a","R6_ACK_SHA_CHANGED")
        status=json.loads((LIVE/"renderer_status.json").read_text(encoding="utf-8"))
        pid=int(status["pid"])
        verify(status.get("receiver_ack")=="NOT_ESTABLISHED","LIVE_ACK_NOT_HELD")
        cmd=subprocess.run(["pwsh","-NoProfile","-NonInteractive","-Command",
          "(Get-CimInstance Win32_Process -Filter 'ProcessId="+str(pid)+"').CommandLine"],
          capture_output=True,text=True,timeout=20)
        verify(cmd.returncode==0 and "Start-CoDesktopR5_R2.ps1" in cmd.stdout,"LIVE_PROCESS_CHANGED")
        t=subprocess.run(["pwsh","-NoProfile","-NonInteractive","-STA","-File",str(r4start),"-WorkPadTestOnly"],
          capture_output=True,text=True,timeout=30)
        verify(t.returncode==0,"NATIVE_TEST_EXIT_"+str(t.returncode))
        test=json.loads(t.stdout)
        verify(test.get("count")==14 and test.get("passed")==14,"NOT_ALL_NATIVE_TESTS")
        verify(all(test["checks"].values()),"NATIVE_TEST_FALSE_CHECKS")
        verify(test["checks"].get("actual_observe_click") is True,"OBSERVE_CLICK_NOT_TESTED")
        verify(test["live_bar_mutated"] is False and test["new_worker"] is False and test["new_scheduler"] is False,"EFFECT_BOUNDARY")
        after=json.loads((LIVE/"renderer_status.json").read_text(encoding="utf-8"))
        verify(int(after["pid"])==pid and after["receiver_ack"]=="NOT_ESTABLISHED","LIVE_OWNER_CHANGED_DURING_QA")
        record["state"]="PASS_R5_R6_STAGED_NATIVE_SOURCE_READBACK__LIVE_ADOPTION_HELD"
        record["live_owner_pid_observed"]=pid
        record["native_staged_tests"]={"passed":test["passed"],"total":test["count"],"actual_observe_click":True}
        record["sha256"]={p.name:digest(p) for p in [r2,live_starter,r4,r4start,adapter,ack]}
        record["remaining_gate"]="Authorized single-owner R5 cutover with preflight, rollback, live native UI exact display and separate receiver ACK"
    except Exception as e:
        record["error"]=type(e).__name__+":"+str(e)[:240]
    raw=(json.dumps(record,sort_keys=True,indent=2)+"\n").encode()
    out=ROOT/("StagedNativeReadback_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
    with out.open("xb") as h:h.write(raw);h.flush();os.fsync(h.fileno())
    print(json.dumps({"state":record["state"],"receipt":str(out),"sha256":sha256(raw).hexdigest(),
                      "owner_pid":record.get("live_owner_pid_observed"),
                      "native_tests":record.get("native_staged_tests"),"error":record.get("error")}))
    if record["state"].startswith("HOLD"):sys.exit(2)
if __name__=="__main__":main()
