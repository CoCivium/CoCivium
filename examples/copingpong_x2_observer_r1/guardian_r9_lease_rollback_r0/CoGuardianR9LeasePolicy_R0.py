#!/usr/bin/env python3
"""Pure CoGuardianR9 lease and exact rollback decision states. No Windows API use.

This module may only recommend separately authorized effectuation. It cannot issue
leases, mutate scheduled tasks, kill/start native owners, or infer user consent.
"""
from dataclasses import dataclass, replace
from enum import Enum
from typing import Optional

class Decision(str,Enum):
    HOLD_SOURCE_PINS="HOLD_SOURCE_PINS"
    HOLD_ORIGINAL_TASK="HOLD_ORIGINAL_TASK"
    HOLD_TASK_CONFIGURATION="HOLD_TASK_CONFIGURATION"
    HOLD_ELECTION_COLLISION="HOLD_ELECTION_COLLISION"
    HOLD_GUARDIAN_NOT_CURRENT="HOLD_GUARDIAN_NOT_CURRENT"
    HOLD_NOINTEGRATED_RECEIVER="HOLD_NOINTEGRATED_RECEIVER"
    HOLD_ROLLBACK_NOT_QUALIFIED="HOLD_ROLLBACK_NOT_QUALIFIED"
    HOLD_IDLE_NOT_QUALIFIED="HOLD_IDLE_NOT_QUALIFIED"
    HOLD_USER_AUTHORITY="HOLD_USER_AUTHORITY"
    HOLD_NONCURRENT_RECHECK="HOLD_NONCURRENT_RECHECK"
    HOLD_OTHER_LIVE_RELEASE_GATE="HOLD_OTHER_LIVE_RELEASE_GATE"
    ELIGIBLE_FOR_SEPARATELY_AUTHORIZED_ACTUATOR_ONLY="ELIGIBLE_FOR_SEPARATELY_AUTHORIZED_ACTUATOR_ONLY"
    HOLD_ROLLBACK_XML_MISSING="HOLD_ROLLBACK_XML_MISSING"
    HOLD_ROLLBACK_TASK_NOT_CANDIDATE="HOLD_ROLLBACK_TASK_NOT_CANDIDATE"
    HOLD_ROLLBACK_CANDIDATE_OWNER_COLLISION="HOLD_ROLLBACK_CANDIDATE_OWNER_COLLISION"
    HOLD_ROLLBACK_UNKNOWN_TRANSACTION="HOLD_ROLLBACK_UNKNOWN_TRANSACTION"
    HOLD_ROLLBACK_RECEIVER_UNPROVEN="HOLD_ROLLBACK_RECEIVER_UNPROVEN"
    ELIGIBLE_FOR_SEPARATELY_AUTHORIZED_ROLLBACK_ACTUATOR_ONLY="ELIGIBLE_FOR_SEPARATELY_AUTHORIZED_ROLLBACK_ACTUATOR_ONLY"

@dataclass(frozen=True)
class Evidence:
    exact_r7_pins:bool=True
    exact_r9_composed_pins:bool=True
    existing_task_identity:bool=True
    existing_R7_action:bool=True
    original_time_and_logon_triggers:bool=True
    principal_and_settings_unchanged:bool=True
    private_XML_snapshot_exact:bool=True
    one_R7_owner:bool=True
    competing_native_owner:bool=False
    guardian_healthy_and_recent:bool=True
    status_current:bool=True
    r9_candidate_receiver_ack:bool=False
    guardian_R9_versioned_lease_receipt:bool=False
    rollback_transaction_rehearsed:bool=False
    rollback_effect_receipt_exact:bool=False
    two_independent_idle_samples:bool=False
    user_explicit_interruption_authority:bool=False
    final_recheck_no_drift:bool=False
    other_release_gates_clear:bool=False
    candidate_is_running:bool=False
    candidate_action_is_current:bool=False
    transaction_workid_exact:bool=False
    candidate_owner_exact:bool=False
    r7_last_exit_typed:bool=False

def prepare_lease(e:Evidence)->Decision:
    if not(e.exact_r7_pins and e.exact_r9_composed_pins):return Decision.HOLD_SOURCE_PINS
    if not(e.existing_task_identity and e.existing_R7_action):return Decision.HOLD_ORIGINAL_TASK
    if not(e.original_time_and_logon_triggers and e.principal_and_settings_unchanged and e.private_XML_snapshot_exact):
        return Decision.HOLD_TASK_CONFIGURATION
    if not e.one_R7_owner or e.competing_native_owner or e.candidate_is_running:return Decision.HOLD_ELECTION_COLLISION
    if not e.guardian_healthy_and_recent or not e.status_current:return Decision.HOLD_GUARDIAN_NOT_CURRENT
    if not(e.r9_candidate_receiver_ack and e.guardian_R9_versioned_lease_receipt):
        return Decision.HOLD_NOINTEGRATED_RECEIVER
    if not(e.rollback_transaction_rehearsed and e.rollback_effect_receipt_exact):
        return Decision.HOLD_ROLLBACK_NOT_QUALIFIED
    if not e.two_independent_idle_samples:return Decision.HOLD_IDLE_NOT_QUALIFIED
    if not e.user_explicit_interruption_authority:return Decision.HOLD_USER_AUTHORITY
    if not e.final_recheck_no_drift:return Decision.HOLD_NONCURRENT_RECHECK
    if not e.other_release_gates_clear:return Decision.HOLD_OTHER_LIVE_RELEASE_GATE
    # This is NOT a permit token. The elected actuator independently rechecks.
    return Decision.ELIGIBLE_FOR_SEPARATELY_AUTHORIZED_ACTUATOR_ONLY

def rollback_lease(e:Evidence)->Decision:
    if not (e.private_XML_snapshot_exact and e.principal_and_settings_unchanged and
            e.original_time_and_logon_triggers):return Decision.HOLD_ROLLBACK_XML_MISSING
    if not(e.exact_r7_pins and e.exact_r9_composed_pins):return Decision.HOLD_SOURCE_PINS
    if not(e.existing_task_identity and e.candidate_action_is_current):
        return Decision.HOLD_ROLLBACK_TASK_NOT_CANDIDATE
    if e.competing_native_owner or not e.candidate_owner_exact:
        return Decision.HOLD_ROLLBACK_CANDIDATE_OWNER_COLLISION
    if not(e.transaction_workid_exact and e.rollback_transaction_rehearsed):
        return Decision.HOLD_ROLLBACK_UNKNOWN_TRANSACTION
    if not e.r7_last_exit_typed or not e.rollback_effect_receipt_exact:
        return Decision.HOLD_ROLLBACK_RECEIVER_UNPROVEN
    if not e.final_recheck_no_drift:return Decision.HOLD_NONCURRENT_RECHECK
    return Decision.ELIGIBLE_FOR_SEPARATELY_AUTHORIZED_ROLLBACK_ACTUATOR_ONLY

def actual_no_effect_state()->Evidence:
    # Explicit observed boundary 2026-11-30 16:39 UTC. This fixture is NOT
    # a currentness reader; future runs must reconstruct live evidence.
    return Evidence()
