$ErrorActionPreference='Stop'
$src=Join-Path $PSScriptRoot 'Invoke-CoBarR7Recovery_R1.ps1'
$raw=Get-Content -LiteralPath $src -Raw
$anchor='$record=[ordered]@{'
$pos=$raw.IndexOf($anchor,[StringComparison]::Ordinal)
if($pos -lt 1000){throw 'SOURCE_LAYOUT_MISSING'}
$first=$raw.IndexOf('function Hash(')
if($first -lt 100){throw 'MISSING_HELPER_FUNCTIONS'}
$definitions=$raw.Substring($first,$pos-$first)
$Start='D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\Start-CoDesktopR5_R7.ps1'
# Load pure definitions only; no mainline worker action.
Invoke-Expression $definitions
$now=[DateTimeOffset]::UtcNow
function Example([int]$age=20,[int]$pidNumber=60000){
 [pscustomobject]@{schema='CoCivium.CoDesktop.RendererObservation.v1';pid=$pidNumber;
 observed_at=$now.AddSeconds(-$age).ToString('o');bar_visible=$true;orb_visible=$true;
 appbar_registered=$true;receiver_ack='NOT_ESTABLISHED';
 coobserve_r6_state='PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER'}
}
$hosted=[pscustomobject]@{ProcessId=60000;CommandLine=('pwsh -File '+$Start);SessionId=1}
$oldHost=[pscustomobject]@{ProcessId=59999;CommandLine='pwsh -File D:\CoCivium\old\Start-CoDesktopR5_R6.ps1';SessionId=1}
$exit=[pscustomobject]@{schema='CoCivium.CoDesktop.RendererExit.v1';pid=60000;state='STOPPED'}
$checks=[ordered]@{}
$checks.healthy_noop=((Decision (Example) @($hosted) $null $now) -eq 'NOOP_HEALTHY_ELECTED_R7')
$checks.duplicate_hosts_hold=((Decision (Example) @($hosted,$oldHost) $null $now) -eq 'HOLD_MULTIPLE_NATIVE_BAR_PROCESSES')
$checks.older_host_hold=((Decision (Example) @($oldHost) $null $now) -eq 'HOLD_OTHER_COBAR_VERSION_RUNNING')
$checks.healthy_stale_hold=((Decision (Example 180) @($hosted) $null $now) -eq 'HOLD_RUNNING_PROCESS_STATUS_STALE')
$checks.healthy_wrong_pid_hold=((Decision (Example 1 29999) @($hosted) $null $now) -eq 'HOLD_RUNNING_PROCESS_STATUS_PID_MISMATCH')
$checks.missing_predecessor_hold=((Decision $null @() $null $now) -eq 'HOLD_NO_PREDECESSOR_STATUS')
$checks.intentional_exit_hold=((Decision (Example) @() $exit $now) -eq 'HOLD_INTENTIONAL_OR_CLEAN_EXIT')
$checks.stale_dead_hold=((Decision (Example 701) @() $null $now) -eq 'HOLD_STALE_OR_FUTURE_PREDECESSOR')
$checks.future_dead_hold=((Decision (Example -80) @() $null $now) -eq 'HOLD_STALE_OR_FUTURE_PREDECESSOR')
$checks.unexpected_recent_eligible=((Decision (Example 51) @() $null $now) -eq 'ELIGIBLE_UNEXPECTED_R7_EXIT')
$checks.mismatched_old_exit_eligible=((Decision (Example 51) @() ([pscustomobject]@{schema='CoCivium.CoDesktop.RendererExit.v1';pid=19004;state='STOPPED'}) $now) -eq 'ELIGIBLE_UNEXPECTED_R7_EXIT')
$b=Example;$b.coobserve_r6_state='HOLD_SOURCE'
$checks.semantic_hold=((Decision $b @() $null $now) -eq 'HOLD_UNKNOWN_PREDECESSOR_SEMANTIC_STATE')
$pass=@($checks.Values|Where-Object {$_ -eq $true}).Count
$receipt=[ordered]@{schema='CoCivium.CoBarR7.GuardianRecoveryDecisionUnitQA.R1';
 state=if($pass -eq $checks.Count){'PASS_GUARDIAN_DECISION_NEGATIVE_CONTROLS'}else{'HOLD_GUARDIAN_DECISION'};
 tested_utc=[DateTimeOffset]::UtcNow.ToString('o');passed=$pass;total=$checks.Count;checks=$checks;
 real_os_process_killed=$false;live_r7_modified=$false;scheduled_task_modified=$false;
 nonclaims=@('SYNTHETIC_DECISION_TEST_NE_ACTUAL_FAILURE_RECOVERY','ONE_PROCESS_NE_UI_ACCEPTANCE')}
$dest=Join-Path $PSScriptRoot ('decision_qa_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')+'.json')
[IO.File]::WriteAllText($dest,($receipt|ConvertTo-Json -Depth 8)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
[pscustomobject]@{state=$receipt.state;pass=$pass;total=$checks.Count;receipt=$dest}|ConvertTo-Json -Compress
if($pass -ne $checks.Count){exit 2}
