#!/usr/bin/env python3
"""Deterministic Guardian R9 lease/rollback gates, no task or process effects."""
from pathlib import Path
from datetime import datetime,timezone
from dataclasses import replace
from hashlib import sha256
import importlib.util, json, sys, os

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("guardianpolicy",ROOT/"CoGuardianR9LeasePolicy_R0.py")
m=importlib.util.module_from_spec(spec);sys.modules[spec.name]=m;spec.loader.exec_module(m)
D=m.Decision
def full_lease():
    return m.Evidence(
       r9_candidate_receiver_ack=True,guardian_R9_versioned_lease_receipt=True,
       rollback_transaction_rehearsed=True,rollback_effect_receipt_exact=True,
       two_independent_idle_samples=True,user_explicit_interruption_authority=True,
       final_recheck_no_drift=True,other_release_gates_clear=True)
def full_rollback():
    return replace(full_lease(),candidate_action_is_current=True,candidate_owner_exact=True,
        transaction_workid_exact=True,r7_last_exit_typed=True)
checks={}
def expect(name,got,wanted):
    checks[name]={"pass":got==wanted,"expected":wanted.value,"actual":got.value}
expect("observed_current_source_only",m.prepare_lease(m.actual_no_effect_state()),D.HOLD_NOINTEGRATED_RECEIVER)
expect("counterfactual_all_gates_only_eligible_for_separate_actuator",
       m.prepare_lease(full_lease()),D.ELIGIBLE_FOR_SEPARATELY_AUTHORIZED_ACTUATOR_ONLY)
for key,hold in {
    "exact_r7_pins":D.HOLD_SOURCE_PINS,
    "exact_r9_composed_pins":D.HOLD_SOURCE_PINS,
    "existing_task_identity":D.HOLD_ORIGINAL_TASK,
    "existing_R7_action":D.HOLD_ORIGINAL_TASK,
    "original_time_and_logon_triggers":D.HOLD_TASK_CONFIGURATION,
    "principal_and_settings_unchanged":D.HOLD_TASK_CONFIGURATION,
    "private_XML_snapshot_exact":D.HOLD_TASK_CONFIGURATION,
    "one_R7_owner":D.HOLD_ELECTION_COLLISION,
    "guardian_healthy_and_recent":D.HOLD_GUARDIAN_NOT_CURRENT,
    "status_current":D.HOLD_GUARDIAN_NOT_CURRENT,
    "r9_candidate_receiver_ack":D.HOLD_NOINTEGRATED_RECEIVER,
    "guardian_R9_versioned_lease_receipt":D.HOLD_NOINTEGRATED_RECEIVER,
    "rollback_transaction_rehearsed":D.HOLD_ROLLBACK_NOT_QUALIFIED,
    "rollback_effect_receipt_exact":D.HOLD_ROLLBACK_NOT_QUALIFIED,
    "two_independent_idle_samples":D.HOLD_IDLE_NOT_QUALIFIED,
    "user_explicit_interruption_authority":D.HOLD_USER_AUTHORITY,
    "final_recheck_no_drift":D.HOLD_NONCURRENT_RECHECK,
    "other_release_gates_clear":D.HOLD_OTHER_LIVE_RELEASE_GATE
}.items():
    expect("lease_refuses_without_"+key,m.prepare_lease(replace(full_lease(),**{key:False})),hold)
for key in ["competing_native_owner","candidate_is_running"]:
    expect("lease_refuses_"+key,m.prepare_lease(replace(full_lease(),**{key:True})),D.HOLD_ELECTION_COLLISION)
expect("rollback_before_candidate_is_bound",m.rollback_lease(m.actual_no_effect_state()),D.HOLD_ROLLBACK_TASK_NOT_CANDIDATE)
expect("counterfactual_all_rollback_gates_only_eligible_separate_actuator",
       m.rollback_lease(full_rollback()),D.ELIGIBLE_FOR_SEPARATELY_AUTHORIZED_ROLLBACK_ACTUATOR_ONLY)
for key,hold in {
    "private_XML_snapshot_exact":D.HOLD_ROLLBACK_XML_MISSING,
    "principal_and_settings_unchanged":D.HOLD_ROLLBACK_XML_MISSING,
    "original_time_and_logon_triggers":D.HOLD_ROLLBACK_XML_MISSING,
    "exact_r7_pins":D.HOLD_SOURCE_PINS,
    "exact_r9_composed_pins":D.HOLD_SOURCE_PINS,
    "existing_task_identity":D.HOLD_ROLLBACK_TASK_NOT_CANDIDATE,
    "candidate_action_is_current":D.HOLD_ROLLBACK_TASK_NOT_CANDIDATE,
    "candidate_owner_exact":D.HOLD_ROLLBACK_CANDIDATE_OWNER_COLLISION,
    "transaction_workid_exact":D.HOLD_ROLLBACK_UNKNOWN_TRANSACTION,
    "rollback_transaction_rehearsed":D.HOLD_ROLLBACK_UNKNOWN_TRANSACTION,
    "r7_last_exit_typed":D.HOLD_ROLLBACK_RECEIVER_UNPROVEN,
    "rollback_effect_receipt_exact":D.HOLD_ROLLBACK_RECEIVER_UNPROVEN,
    "final_recheck_no_drift":D.HOLD_NONCURRENT_RECHECK
}.items():
    expect("rollback_refuses_without_"+key,m.rollback_lease(replace(full_rollback(),**{key:False})),hold)
expect("rollback_refuses_competing_owner",m.rollback_lease(replace(full_rollback(),competing_native_owner=True)),D.HOLD_ROLLBACK_CANDIDATE_OWNER_COLLISION)
n=len(checks);passed=sum(1 for x in checks.values() if x["pass"])
r={"schema":"CoCivium.CoGuardian.R9LeaseRollback.PureDecisionQA.R0",
 "observed_utc":datetime.now(timezone.utc).isoformat(),
 "state":"PASS_PURE_LEASE_ROLLBACK_NEGATIVE_CONTROLS" if n==passed else "HOLD_PURE_LEASE_ROLLBACK_NEGATIVE_CONTROLS",
 "passed":passed,"total":n,"checks":checks,
 "actual_TaskScheduler_action_mutated":False,"actual_R7_process_mutated":False,
 "actual_rollback_executed":False,"user_authority_inferred":False,
 "R9_lease_issued":False,"new_scheduler":0,"external_sends":0,
 "counterfactual_ELIGIBLE":"DOES_NOT_GRANT_ANY_PERMISSION_OR_CAUSE_EFFECT",
 "nonclaims":["LOCAL_IS_NOT_LANDED","VALIDATION_IS_NOT_ACCEPTANCE",
    "NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
    "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
    "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY",
    "SYNTHETIC_ELIGIBILITY_NE_LIVE_AUTHORITY","PREPARED_XML_NE_TRANSACTIONAL_ROLLBACK"] }
raw=(json.dumps(r,sort_keys=True,indent=2)+"\n").encode()
path=ROOT/("LEASE_ROLLBACK_POLICY_QA_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with path.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":r["state"],"passed":passed,"total":n,
    "failed":[key for key,v in checks.items() if not v["pass"]],
    "receipt":str(path),"sha256":sha256(raw).hexdigest()}))
if passed!=n:sys.exit(2)
