$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
. "$PSScriptRoot\Resolve-CoR9ComposedPostBootDecision_R0.ps1"
$now=[DateTimeOffset]::UtcNow
$boot=$now.AddMinutes(-30)
$previous=[pscustomobject]@{
 schema='CoCivium.CoDesktop.RendererObservation.v1'
 pid=59440;observed_at=$now.AddHours(-3).ToString('o')
 bar_visible=$true;orb_visible=$true;appbar_registered=$true
 coobserve_r6_state='PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER'
 receiver_ack='NOT_ESTABLISHED';source_work_id='CoObserve.IsolatedReceiver.20261130.R6'
 source_ack_sha256='84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a'
 receiver_receipt_match=$true
}
$exit=[pscustomobject]@{
 schema='CoCivium.CoDesktop.RendererExit.v1'
 pid=59440;state='STOPPED';observed_at=$now.AddHours(-2).ToString('o')
 exit_reason='OS_SESSION_ENDING';reason_source='NATIVE_R9_COMPOSED_EXIT_HANDLER'
}
function Clone($o) {return ($o|ConvertTo-Json -Depth 6|ConvertFrom-Json)}
function Decide($p,$x,[object[]]$owners=@(),[DateTimeOffset]$b=$boot) {
 return Resolve-CoR9ComposedPostBootDecision -Previous $p -LastExit $x -BarProcesses $owners -Now $now -BootUtc $b
}
$checks=[ordered]@{}
$checks.valid_os_session_end=((Decide $previous $exit) -eq 'ELIGIBLE_POSTBOOT_OS_SESSION_ENDED')
$checks.no_exit_receipt=((Decide $previous $null) -eq 'ELIGIBLE_POSTBOOT_WITH_NO_CLEAN_EXIT')
$wrong=Clone $exit;$wrong.pid=19004
$checks.unrelated_old_exit=((Decide $previous $wrong) -eq 'ELIGIBLE_POSTBOOT_WITH_UNRELATED_OLDER_EXIT')
foreach($reason in @('USER_EXIT','CONTROLLED_STOP','SMOKE_STOP','UNCLASSIFIED_EXIT')){
 $x=Clone $exit;$x.exit_reason=$reason
 $expected=switch($reason){'USER_EXIT' {'HOLD_USER_EXPLICITLY_STOPPED'} 'CONTROLLED_STOP' {'HOLD_CONTROLLED_MAINTENANCE_STOP'} 'SMOKE_STOP' {'HOLD_TEST_STOP'} 'UNCLASSIFIED_EXIT' {'HOLD_EXIT_REASON_AMBIGUOUS'}}
 $checks["intent_"+$reason]=((Decide $previous $x) -eq $expected)
}
$checks.owner_collision=((Decide $previous $exit @([pscustomobject]@{ProcessId=59440})) -eq 'HOLD_EXISTING_OR_COMPETING_OWNER')
$checks.two_owners_collision=((Decide $previous $exit @([pscustomobject]@{ProcessId=59440},[pscustomobject]@{ProcessId=50000})) -eq 'HOLD_EXISTING_OR_COMPETING_OWNER')
$checks.missing_previous=((Decide $null $exit) -eq 'HOLD_NO_PREVIOUS_OWNER')
$p=Clone $previous;$p.pid=0
$checks.invalid_pid=((Decide $p $exit) -eq 'HOLD_WRONG_PREVIOUS_OWNER')
$p=Clone $previous;$p.schema='OTHER'
$checks.invalid_schema=((Decide $p $exit) -eq 'HOLD_WRONG_PREVIOUS_OWNER')
$p=Clone $previous;$p.observed_at='bad'
$checks.invalid_prior_timestamp=((Decide $p $exit) -eq 'HOLD_UNREADABLE_PREVIOUS_TIME')
$p=Clone $previous;$p.observed_at=$now.AddDays(-70).ToString('o')
$checks.ancient_prior=((Decide $p $exit) -eq 'HOLD_UNTRUSTWORTHY_TIME')
$p=Clone $previous;$p.observed_at=$now.AddDays(1).ToString('o')
$checks.future_prior=((Decide $p $exit) -eq 'HOLD_UNTRUSTWORTHY_TIME')
$checks.same_boot_not_eligible=((Decide $previous $exit @() $now.AddHours(-4)) -eq 'HOLD_NO_POSTBOOT_TRANSITION')
$p=Clone $previous;$p.receiver_ack='ESTABLISHED'
$checks.coTime_ack_unexpected=((Decide $p $exit) -eq 'HOLD_PRIOR_RECEIVER_SEMANTICS')
$p=Clone $previous;$p.bar_visible=$false
$checks.bar_hidden=((Decide $p $exit) -eq 'HOLD_PRIOR_RECEIVER_SEMANTICS')
$p=Clone $previous;$p.source_ack_sha256='bad'
$checks.bad_upstream_sha=((Decide $p $exit) -eq 'HOLD_PRIOR_RECEIVER_ACK')
$p=Clone $previous;$p.receiver_receipt_match=$false
$checks.no_exact_receiver_readproof=((Decide $p $exit) -eq 'HOLD_PRIOR_RECEIVER_ACK')
$p=Clone $previous;$p.source_work_id='Other.WorkID'
$checks.wrong_workid=((Decide $p $exit) -eq 'HOLD_PRIOR_RECEIVER_ACK')
$x=Clone $exit;$x.schema='UNKNOWN'
$checks.exit_schema_unknown=((Decide $previous $x) -eq 'HOLD_EXIT_SCHEMA_UNKNOWN')
$x=Clone $exit;$x.state='HALTED'
$checks.exit_state_unknown=((Decide $previous $x) -eq 'HOLD_EXIT_STATE_UNKNOWN')
$x=Clone $exit;$x.reason_source='text-only'
$checks.untrusted_exit_reason=((Decide $previous $x) -eq 'HOLD_EXIT_ORIGIN_UNKNOWN')
$x=Clone $exit;$x.observed_at='bad'
$checks.exit_date_unreadable=((Decide $previous $x) -eq 'HOLD_EXIT_TIME_UNREADABLE')
$x=Clone $exit;$x.observed_at=$now.AddHours(-4).ToString('o')
$checks.exit_before_prior=((Decide $previous $x) -eq 'HOLD_EXIT_TIME_NOT_BOUND_TO_PRIOR_BOOT')
$x=Clone $exit;$x.observed_at=$now.ToString('o')
$checks.exit_after_boot=((Decide $previous $x) -eq 'HOLD_EXIT_TIME_NOT_BOUND_TO_PRIOR_BOOT')
$x=Clone $exit;$x.exit_reason='OS_SESSION_ENDING';$x.reason_source='NOT_PROVEN'
$checks.os_claim_with_no_origin=((Decide $previous $x) -eq 'HOLD_EXIT_ORIGIN_UNKNOWN')
$checks.future_boot_time=((Decide $previous $exit @() $now.AddDays(1)) -eq 'HOLD_UNTRUSTWORTHY_TIME')
$checks.ancient_boot_time=((Decide $previous $exit @() $now.AddDays(-70)) -eq 'HOLD_UNTRUSTWORTHY_TIME')
$live=Get-CimInstance Win32_Process -Filter 'ProcessId=59440'
$checks.incumbent_alive=($null -ne $live -and $live.CommandLine -like '*Start-CoDesktopR5_R7.ps1*')
$checks.no_live_R8_owner=(@(Get-CimInstance Win32_Process -Filter "Name='pwsh.exe'"|Where-Object {$_.CommandLine -like '*Start-CoDesktopR5_R9_R8_CoTray_R0.ps1*'}).Count -eq 0)
$pass=@($checks.Values|Where-Object{$_ -eq $true}).Count
$record=[ordered]@{
 schema='CoCivium.CoBarR9.R8Intent.ComposedDecisionQA.R0'
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 state=if($pass -eq $checks.Count){'PASS_R9_COMPOSED_EXIT_INTENT_POLICY_SYNTHETIC'}else{'HOLD_R9_COMPOSED_EXIT_INTENT_POLICY'}
 passed=$pass;total=$checks.Count;checks=$checks
 native_R9_deployed=$false;Windows_logon_replayed=$false;Windows_reboot_tested=$false
 new_task=0;external_sends=0;running_R7_mutated=$false
 note='Classification only. Does not authenticate real Windows event or prove R8 native handler runs at shutdown.'
 nonclaims=@('SYNTHETIC_EXIT_CLASSIFICATION_NE_ACTUAL_BOOT','WINDOWS_EVENT_HANDLER_SOURCE_NE_REAL_EVENT_RECEIPT',
 'EXPLICIT_STOP_INTENT_NE_SOURCE_AUTHORITY','LOCAL_IS_NOT_LANDED','VALIDATION_IS_NOT_ACCEPTANCE',
 'NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF','NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE',
 'HASHING_IS_NOT_SEMANTIC_INGESTION','DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY')
}
$dest=Join-Path $PSScriptRoot ('R9CompositePolicyQA_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssffffZ')+'.json')
[IO.File]::WriteAllText($dest,($record|ConvertTo-Json -Depth 8)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
[pscustomobject]@{state=$record.state;passed=$pass;total=$checks.Count;failed=@($checks.Keys|Where-Object {$checks[$_] -ne $true});receipt=$dest}|ConvertTo-Json -Depth 6 -Compress
if($pass -ne $checks.Count){exit 2}
