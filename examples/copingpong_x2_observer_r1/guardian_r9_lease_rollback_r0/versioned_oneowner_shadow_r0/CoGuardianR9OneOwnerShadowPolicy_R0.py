#!/usr/bin/env python3
"""CoGuardian R9 successor: pure owner/lease shadow decision, NOT an actuator.

No API for changing Task Scheduler, the CoBar process, Guardian, or Windows UX.
A policy verdict never grants lease issuance or permission for a live cutover.
"""
from dataclasses import dataclass
from enum import Enum
from datetime import datetime, timezone
from typing import Optional

class Verdict(str, Enum):
    HOLD_SOURCE_PIN_DRIFT="HOLD_SOURCE_PIN_DRIFT"
    HOLD_TASK_NOT_INCUMBENT="HOLD_TASK_NOT_INCUMBENT"
    HOLD_TASK_TRIGGERS_CHANGED="HOLD_TASK_TRIGGERS_CHANGED"
    HOLD_TASK_SETTINGS_CHANGED="HOLD_TASK_SETTINGS_CHANGED"
    HOLD_TASK_LAST_RUN_UNVERIFIED="HOLD_TASK_LAST_RUN_UNVERIFIED"
    HOLD_UNKNOWN_NATIVE_PROCESS="HOLD_UNKNOWN_NATIVE_PROCESS"
    HOLD_MULTIPLE_NATIVE_OWNERS="HOLD_MULTIPLE_NATIVE_OWNERS"
    HOLD_R7_PID_MISMATCH="HOLD_R7_PID_MISMATCH"
    HOLD_R7_HEARTBEAT_STALE="HOLD_R7_HEARTBEAT_STALE"
    HOLD_R7_NATIVE_UNQUALIFIED="HOLD_R7_NATIVE_UNQUALIFIED"
    HOLD_GUARDIAN_RECEIPT_STALE="HOLD_GUARDIAN_RECEIPT_STALE"
    HOLD_GUARDIAN_RECEIPT_FAILED="HOLD_GUARDIAN_RECEIPT_FAILED"
    HOLD_COTIME_ACK_UNPROVEN="HOLD_COTIME_ACK_UNPROVEN"
    HOLD_R9_NOT_ELECTED="HOLD_R9_NOT_ELECTED"
    HOLD_NO_OWNER_INTENTIONAL_EXIT="HOLD_NO_OWNER_INTENTIONAL_EXIT"
    HOLD_NO_OWNER_UNKNOWN_EXIT="HOLD_NO_OWNER_UNKNOWN_EXIT"
    HOLD_UNEXPECTED_R7_DEATH_NO_AUTHORITY="HOLD_UNEXPECTED_R7_DEATH_NO_AUTHORITY"
    HOLD_PRIOR_BOOT_UNKNOWN="HOLD_PRIOR_BOOT_UNKNOWN"
    HOLD_RELEASE_FENCE_NOT_VERIFIED="HOLD_RELEASE_FENCE_NOT_VERIFIED"
    HEALTHY_R7_NOOP_R9_RELEASE_HELD="HEALTHY_R7_NOOP_R9_RELEASE_HELD"

@dataclass(frozen=True)
class Inputs:
    source_pins_exact: bool = True
    task_action_incumbent: bool = True
    task_triggers_exact: bool = True
    task_settings_exact: bool = True
    task_last_result_zero: bool = True
    task_last_age_s: Optional[float] = 15
    native_paths: tuple[str,...] = ("R7",)
    unknown_native_paths_present: bool = False
    r7_pid_actual: Optional[int] = 59440
    r7_pid_status: Optional[int] = 59440
    r7_status_age_s: Optional[float] = 8
    r7_visible: bool = True
    r7_appbar_registered: bool = True
    r7_orb_visible: bool = True
    guardian_age_s: Optional[float] = 20
    guardian_receipt_pass: bool = True
    cotime_receiver_ack: str = "NOT_ESTABLISHED"
    last_exit_reason: Optional[str] = None
    last_exit_source: Optional[str] = None
    last_exit_matches_pid: bool = False
    prior_boot_verified: bool = False
    r9_fence_hold_exact: bool = True
    authorized_current_R9_lease: bool = False

def fresh_age(v:Optional[float], max_age:int)->bool:
    return (isinstance(v,(int,float)) and not isinstance(v,bool) and
            -20 <= v <= max_age and v == v)

def decide(e:Inputs)->Verdict:
    if not e.source_pins_exact: return Verdict.HOLD_SOURCE_PIN_DRIFT
    if not e.task_action_incumbent:return Verdict.HOLD_TASK_NOT_INCUMBENT
    if not e.task_triggers_exact:return Verdict.HOLD_TASK_TRIGGERS_CHANGED
    if not e.task_settings_exact:return Verdict.HOLD_TASK_SETTINGS_CHANGED
    if not e.task_last_result_zero or not fresh_age(e.task_last_age_s,180):
        return Verdict.HOLD_TASK_LAST_RUN_UNVERIFIED
    if e.unknown_native_paths_present or any(x not in ("R7","R9") for x in e.native_paths):
        return Verdict.HOLD_UNKNOWN_NATIVE_PROCESS
    if len(e.native_paths)>1:return Verdict.HOLD_MULTIPLE_NATIVE_OWNERS
    if e.native_paths == ("R9",):return Verdict.HOLD_R9_NOT_ELECTED
    if not e.r9_fence_hold_exact or e.authorized_current_R9_lease:
        return Verdict.HOLD_RELEASE_FENCE_NOT_VERIFIED
    if e.native_paths==("R7",):
        if e.r7_pid_actual is None or e.r7_pid_status != e.r7_pid_actual:
            return Verdict.HOLD_R7_PID_MISMATCH
        if not fresh_age(e.r7_status_age_s,95):return Verdict.HOLD_R7_HEARTBEAT_STALE
        if not (e.r7_visible and e.r7_appbar_registered and e.r7_orb_visible):
            return Verdict.HOLD_R7_NATIVE_UNQUALIFIED
        if not fresh_age(e.guardian_age_s,155):return Verdict.HOLD_GUARDIAN_RECEIPT_STALE
        if not e.guardian_receipt_pass:return Verdict.HOLD_GUARDIAN_RECEIPT_FAILED
        # R7 still has no independent CoTime receiver ACK; this may be a healthy
        # host, but is never a promoted R9 readiness or accepted work result.
        if e.cotime_receiver_ack != "NOT_ESTABLISHED":
            return Verdict.HOLD_COTIME_ACK_UNPROVEN
        return Verdict.HEALTHY_R7_NOOP_R9_RELEASE_HELD
    # With no actual native owner, source evidence alone must never auto-restart.
    if len(e.native_paths)==0:
        if e.last_exit_matches_pid and e.last_exit_reason in (
                "USER_EXIT","CONTROLLED_STOP","SMOKE_STOP","OS_SESSION_ENDING"):
            return Verdict.HOLD_NO_OWNER_INTENTIONAL_EXIT
        if e.last_exit_matches_pid and e.last_exit_reason == "UNCLASSIFIED_EXIT":
            return Verdict.HOLD_NO_OWNER_UNKNOWN_EXIT
        if e.prior_boot_verified:
            return Verdict.HOLD_UNEXPECTED_R7_DEATH_NO_AUTHORITY
        return Verdict.HOLD_PRIOR_BOOT_UNKNOWN
    return Verdict.HOLD_UNKNOWN_NATIVE_PROCESS
