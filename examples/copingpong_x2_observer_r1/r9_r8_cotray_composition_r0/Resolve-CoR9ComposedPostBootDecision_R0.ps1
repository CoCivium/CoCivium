# Pure classification for a future versioned R8 receiver. NO OS process operations.
function Resolve-CoR9ComposedPostBootDecision {
 param([object]$Previous,[object]$LastExit,[object[]]$BarProcesses,
       [DateTimeOffset]$Now,[DateTimeOffset]$BootUtc,
       [string]$SourceWorkID='CoObserve.IsolatedReceiver.20261130.R6',
       [string]$ExpectedAckSha='84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a')
 if($BarProcesses.Count -gt 0){return 'HOLD_EXISTING_OR_COMPETING_OWNER'}
 if($null -eq $Previous){return 'HOLD_NO_PREVIOUS_OWNER'}
 if($Previous.schema -ne 'CoCivium.CoDesktop.RendererObservation.v1' -or [int]$Previous.pid -le 0){return 'HOLD_WRONG_PREVIOUS_OWNER'}
 try{$priorUtc=[DateTimeOffset]::Parse([string]$Previous.observed_at)}
 catch{return 'HOLD_UNREADABLE_PREVIOUS_TIME'}
 if($priorUtc -gt $Now.AddSeconds(30) -or $priorUtc -lt $Now.AddDays(-60) -or
   $BootUtc -gt $Now.AddSeconds(30) -or $BootUtc -lt $Now.AddDays(-60)){
   return 'HOLD_UNTRUSTWORTHY_TIME'
 }
 if($BootUtc -le $priorUtc.AddSeconds(1)){return 'HOLD_NO_POSTBOOT_TRANSITION'}
 if($Previous.coobserve_r6_state -ne 'PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER' -or
   $Previous.receiver_ack -ne 'NOT_ESTABLISHED' -or
   $Previous.bar_visible -ne $true -or $Previous.orb_visible -ne $true -or
   $Previous.appbar_registered -ne $true){return 'HOLD_PRIOR_RECEIVER_SEMANTICS'}
 # Explicitly supplied verified ACK evidence: no raw proximity-based "receipt = accepted" claims.
 if($Previous.source_work_id -ne $SourceWorkID -or
   $Previous.source_ack_sha256 -ne $ExpectedAckSha -or
   $Previous.receiver_receipt_match -ne $true){return 'HOLD_PRIOR_RECEIVER_ACK'}
 if($null -eq $LastExit){return 'ELIGIBLE_POSTBOOT_WITH_NO_CLEAN_EXIT'}
 if($LastExit.schema -ne 'CoCivium.CoDesktop.RendererExit.v1'){return 'HOLD_EXIT_SCHEMA_UNKNOWN'}
 if([int]$LastExit.pid -ne [int]$Previous.pid){return 'ELIGIBLE_POSTBOOT_WITH_UNRELATED_OLDER_EXIT'}
 if($LastExit.state -ne 'STOPPED'){return 'HOLD_EXIT_STATE_UNKNOWN'}
 if($LastExit.reason_source -ne 'NATIVE_R9_COMPOSED_EXIT_HANDLER'){return 'HOLD_EXIT_ORIGIN_UNKNOWN'}
 try{$exitTime=[DateTimeOffset]::Parse([string]$LastExit.observed_at)}
 catch{return 'HOLD_EXIT_TIME_UNREADABLE'}
 if($exitTime -lt $priorUtc.AddSeconds(-5) -or $exitTime -gt $BootUtc.AddMinutes(1)){
   return 'HOLD_EXIT_TIME_NOT_BOUND_TO_PRIOR_BOOT'
 }
 switch([string]$LastExit.exit_reason){
   'USER_EXIT' {return 'HOLD_USER_EXPLICITLY_STOPPED'}
   'CONTROLLED_STOP' {return 'HOLD_CONTROLLED_MAINTENANCE_STOP'}
   'SMOKE_STOP' {return 'HOLD_TEST_STOP'}
   'OS_SESSION_ENDING' {return 'ELIGIBLE_POSTBOOT_OS_SESSION_ENDED'}
   default {return 'HOLD_EXIT_REASON_AMBIGUOUS'}
 }
}
