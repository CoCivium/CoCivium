#!/usr/bin/env python3
"""Pure synthetic negative controls for Guardian one-owner shadow successor."""
from pathlib import Path
from dataclasses import replace
from datetime import datetime,timezone
from hashlib import sha256
import sys,importlib.util,json,os
root=Path(__file__).resolve().parent
p=root/"CoGuardianR9OneOwnerShadowPolicy_R0.py"
s=importlib.util.spec_from_file_location("guard_shadow_pure",p)
m=importlib.util.module_from_spec(s);sys.modules[s.name]=m;s.loader.exec_module(m)
V=m.Verdict
b=m.Inputs()
tests={}
def exp(name,inp,want):
    actual=m.decide(inp)
    tests[name]={"ok":actual==want,"want":want.value,"got":actual.value}
exp("actual_R7_healthy_is_noop_not_R9_promotion",b,V.HEALTHY_R7_NOOP_R9_RELEASE_HELD)
for field,w in {
 "source_pins_exact":V.HOLD_SOURCE_PIN_DRIFT,
 "task_action_incumbent":V.HOLD_TASK_NOT_INCUMBENT,
 "task_triggers_exact":V.HOLD_TASK_TRIGGERS_CHANGED,
 "task_settings_exact":V.HOLD_TASK_SETTINGS_CHANGED,
 "task_last_result_zero":V.HOLD_TASK_LAST_RUN_UNVERIFIED,
 "r7_visible":V.HOLD_R7_NATIVE_UNQUALIFIED,
 "r7_appbar_registered":V.HOLD_R7_NATIVE_UNQUALIFIED,
 "r7_orb_visible":V.HOLD_R7_NATIVE_UNQUALIFIED,
 "guardian_receipt_pass":V.HOLD_GUARDIAN_RECEIPT_FAILED,
 "r9_fence_hold_exact":V.HOLD_RELEASE_FENCE_NOT_VERIFIED
}.items():
    exp("fail_closed_"+field,replace(b,**{field:False}),w)
exp("suspicious_r9_lease_with_r7_still_elected",replace(b,authorized_current_R9_lease=True),V.HOLD_RELEASE_FENCE_NOT_VERIFIED)
for val in (None,-21,181,99999,float("nan")):
    exp("task_timing_invalid_"+str(val),replace(b,task_last_age_s=val),V.HOLD_TASK_LAST_RUN_UNVERIFIED)
for val in (None,-21,96,6000,float("nan")):
    exp("R7_heartbeat_invalid_"+str(val),replace(b,r7_status_age_s=val),V.HOLD_R7_HEARTBEAT_STALE)
for val in (None,-21,156,9999,float("nan")):
    exp("Guardian_heartbeat_invalid_"+str(val),replace(b,guardian_age_s=val),V.HOLD_GUARDIAN_RECEIPT_STALE)
for val in (None,59441,0):
    exp("R7_PID_mismatch_"+str(val),replace(b,r7_pid_status=val),V.HOLD_R7_PID_MISMATCH)
exp("actual_pid_missing",replace(b,r7_pid_actual=None),V.HOLD_R7_PID_MISMATCH)
for val in ("ESTABLISHED","UNKNOWN",None,"", "TRUE"):
    exp("unproven_cotime_ack_"+str(val),replace(b,cotime_receiver_ack=val),V.HOLD_COTIME_ACK_UNPROVEN)
exp("R9_process_not_elected",replace(b,native_paths=("R9",)),V.HOLD_R9_NOT_ELECTED)
exp("dual_R7_R9_processes",replace(b,native_paths=("R7","R9")),V.HOLD_MULTIPLE_NATIVE_OWNERS)
exp("dual_R7_processes",replace(b,native_paths=("R7","R7")),V.HOLD_MULTIPLE_NATIVE_OWNERS)
exp("unknown_candidate_source",replace(b,native_paths=("OTHER",)),V.HOLD_UNKNOWN_NATIVE_PROCESS)
exp("unclassified_process_present",replace(b,unknown_native_paths_present=True),V.HOLD_UNKNOWN_NATIVE_PROCESS)
exp("zero_owner_no_receipt",replace(b,native_paths=()),V.HOLD_PRIOR_BOOT_UNKNOWN)
for value in ("USER_EXIT","CONTROLLED_STOP","SMOKE_STOP","OS_SESSION_ENDING"):
    exp("zero_owner_intentional_"+value,replace(b,native_paths=(),last_exit_reason=value,last_exit_matches_pid=True),V.HOLD_NO_OWNER_INTENTIONAL_EXIT)
exp("zero_owner_unclassified_exit",replace(b,native_paths=(),last_exit_reason="UNCLASSIFIED_EXIT",last_exit_matches_pid=True),V.HOLD_NO_OWNER_UNKNOWN_EXIT)
exp("zero_owner_unmatched_exit",replace(b,native_paths=(),last_exit_reason="USER_EXIT",last_exit_matches_pid=False),V.HOLD_PRIOR_BOOT_UNKNOWN)
exp("zero_owner_verified_prior_boot_still_no_start",replace(b,native_paths=(),prior_boot_verified=True),V.HOLD_UNEXPECTED_R7_DEATH_NO_AUTHORITY)
exp("future_native_R7_15_seconds_is_not_disallowed",replace(b,r7_status_age_s=-15),V.HEALTHY_R7_NOOP_R9_RELEASE_HELD)
exp("future_task_run_15_seconds_is_not_disallowed",replace(b,task_last_age_s=-15),V.HEALTHY_R7_NOOP_R9_RELEASE_HELD)
exp("source_failure_precedes_owner_shortcut",replace(b,source_pins_exact=False,native_paths=()),V.HOLD_SOURCE_PIN_DRIFT)
exp("task_drift_precedes_owner_shortcut",replace(b,task_action_incumbent=False,native_paths=("R9",)),V.HOLD_TASK_NOT_INCUMBENT)
exp("untrusted_native_process_precedes_R9",replace(b,unknown_native_paths_present=True,native_paths=("R9",)),V.HOLD_UNKNOWN_NATIVE_PROCESS)
passed=sum(int(r["ok"]) for r in tests.values())
receipt={
"schema":"CoCivium.CoGuardian.R9OneOwnerShadowPolicy.SyntheticQA.R0",
"observed_utc":datetime.now(timezone.utc).isoformat(),
"state":"PASS_PURE_ONE_OWNER_POLICY_NEGATIVE_CONTROLS" if passed==len(tests) else "HOLD_PURE_ONE_OWNER_POLICY_TESTS",
"passed":passed,"total":len(tests),"cases":tests,
"source_sha256":sha256(p.read_bytes()).hexdigest(),
"live_task_changed":False,"native_process_started":False,
"no_auto_restart":True,"no_lease_issued":True,"external_send":0,
"nonclaims":["SYNTHETIC_TEST_NE_RUNNING_WATCHDOG","NO_AUTORESTART_OR_TASK_ELECTION",
"LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE","NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
"NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
"HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY"]}
raw=(json.dumps(receipt,sort_keys=True,indent=2)+"\n").encode()
dst=root/("R9_OWNER_SHADOW_QA_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with dst.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":receipt["state"],"passed":passed,"total":len(tests),
"sha256":sha256(raw).hexdigest(),"path":str(dst),"failed":[k for k,v in tests.items() if not v["ok"]]}))
if passed!=len(tests):sys.exit(2)
