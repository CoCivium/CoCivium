$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest

$Root=$PSScriptRoot
$TaskName='CoGuardianTrayWatchdogR0'
$GuardianRoot='D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0'
$BarRoot='D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7'
$CandidateRoot='D:\CoCivium\CoFarm\CoDesktop\CoBarR9_R8_CoTray_20261130_R0'
$PriorOriginalXml=Join-Path $GuardianRoot 'task_before_logon_20261130T145145680Z.xml'
$R9Fence='D:\CoCivium\CoFarm\CoDesktop\CoBarR9_OneOwnerHostCandidate_20261130_R0\R2_FinalCommitFence_20261130\RELEASE_FENCE_R2.json'
$R7Wrapper=Join-Path $GuardianRoot 'CoGuardianPlusR7_R6.vbs'
$R7Recovery=Join-Path $GuardianRoot 'Invoke-CoBarR7Recovery_R3.ps1'
$R9Starter=Join-Path $CandidateRoot 'Start-CoDesktopR5_R9_R8_CoTray_R0.ps1'
$R9Policy=Join-Path $CandidateRoot 'Resolve-CoR9ComposedPostBootDecision_R0.ps1'
$R7Status=Join-Path $BarRoot 'renderer_status.json'
$GuardianStatus=Join-Path $GuardianRoot 'guardian_r7_task_status.json'
$Expected=[ordered]@{
 R7Wrapper='dfd12854fb8001f5250892336bde622e516698a7aea04f138a3595bb2efdcaa3'
 R7Recovery='6c4a1399882fcb23cd937edf2e4212f767c821a3a16a73a889723171213eec6f'
 R9Starter='114104fadbc473ba83e6ff0063319a282e0080b66d071bc0b5eb4ee886ee932f'
 R9Policy='7fdd11ef4babc56bf12e2f4f510e0323457257759e829fd554bc9d2298e03cc3'
 OriginalXml='f9c5e72080e855ff7d29567f39f147892df6eddbc35b485ce84eae2fdc44545f'
}
function ExactHash([string]$p) {
 if(-not [IO.File]::Exists($p)){throw ('MISSING_PINNED_SOURCE '+$p)}
 [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([IO.File]::ReadAllBytes($p))).ToLowerInvariant()
}
function CompareSection($oldXml,$newXml,[string]$name) {
 $a=$oldXml.SelectSingleNode("//*[local-name()='"+$name+"']")
 $b=$newXml.SelectSingleNode("//*[local-name()='"+$name+"']")
 return ($null -ne $a -and $null -ne $b -and $a.InnerXml -ceq $b.InnerXml)
}
$now=[DateTimeOffset]::UtcNow
$checks=[ordered]@{}
$checks.r7_wrapper_exact=((ExactHash $R7Wrapper) -ceq $Expected.R7Wrapper)
$checks.r7_recovery_exact=((ExactHash $R7Recovery) -ceq $Expected.R7Recovery)
$checks.r9_starter_exact=((ExactHash $R9Starter) -ceq $Expected.R9Starter)
$checks.r9_exit_policy_exact=((ExactHash $R9Policy) -ceq $Expected.R9Policy)
$checks.pre_logon_task_xml_exact=((ExactHash $PriorOriginalXml) -ceq $Expected.OriginalXml)
$task=Get-ScheduledTask -TaskName $TaskName -ErrorAction Stop
$info=Get-ScheduledTaskInfo -TaskName $TaskName -ErrorAction Stop
[xml]$xml=Export-ScheduledTask -TaskName $TaskName -ErrorAction Stop
[xml]$before=Get-Content -LiteralPath $PriorOriginalXml -Raw
$checks.principals_unchanged=(CompareSection $before $xml 'Principals')
$checks.settings_unchanged=(CompareSection $before $xml 'Settings')
$checks.single_existing_action=(@($task.Actions).Count -eq 1)
$checks.current_action_is_pinned_R7=([string]$task.Actions[0].Execute -ieq 'wscript.exe' -and [string]$task.Actions[0].Arguments -ceq ('"'+$R7Wrapper+'"'))
$time=@($task.Triggers|Where-Object{$_.CimClass.CimClassName -eq 'MSFT_TaskTimeTrigger'})
$logon=@($task.Triggers|Where-Object{$_.CimClass.CimClassName -eq 'MSFT_TaskLogonTrigger'})
$checks.exact_two_existing_triggers=(@($task.Triggers).Count -eq 2 -and $time.Count -eq 1 -and $logon.Count -eq 1)
$checks.original_time_trigger_preserved=(CompareSection $before $xml 'TimeTrigger')
$checks.time_repeat_one_minute=($time.Count -eq 1 -and $time[0].Repetition.Interval -eq 'PT1M')
$checks.owner_logon_only=($logon.Count -eq 1 -and [string]$logon[0].UserId -ceq 'X2\Owner')
$checks.owner_interactive_limited=([string]$task.Principal.UserId -ceq 'Owner' -and
 [string]$task.Principal.LogonType -eq 'Interactive' -and [string]$task.Principal.RunLevel -eq 'Limited')
$checks.scheduler_ignores_competing_invocation=([string]$task.Settings.MultipleInstances -eq 'IgnoreNew')
$checks.recurrent_task_recent=($info.LastTaskResult -eq 0 -and
 ($now-[DateTimeOffset]::new($info.LastRunTime.ToUniversalTime())).TotalSeconds -ge -20 -and
 ($now-[DateTimeOffset]::new($info.LastRunTime.ToUniversalTime())).TotalSeconds -le 180)
$r7=Get-Content -LiteralPath $R7Status -Raw|ConvertFrom-Json
$g=Get-Content -LiteralPath $GuardianStatus -Raw|ConvertFrom-Json
$checks.r7_receipt_qualified=($r7.schema -eq 'CoCivium.CoDesktop.RendererObservation.v1' -and
 [int]$r7.pid -eq 59440 -and $r7.bar_visible -eq $true -and
 $r7.appbar_registered -eq $true -and $r7.orb_visible -eq $true -and
 $r7.receiver_ack -eq 'NOT_ESTABLISHED' -and
 $r7.coobserve_r6_state -eq 'PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER')
$checks.r7_receipt_recent=($null -ne $r7.observed_at -and
 ($now-[DateTimeOffset]::Parse([string]$r7.observed_at)).TotalSeconds -ge -20 -and
 ($now-[DateTimeOffset]::Parse([string]$r7.observed_at)).TotalSeconds -le 90)
$checks.guardian_receipt_current=($g.state -eq 'PASS_COMBINED_EXISTING_GUARDIAN_AND_R7' -and
 $g.r7 -eq 'PASS_SCOPED_RECOVERY_CHECK' -and $g.guardian -eq 'PASS_EXISTING_WATCHDOG_INVOCATION' -and
 ($now-[DateTimeOffset]::Parse([string]$g.observed_utc)).TotalSeconds -ge -20 -and
 ($now-[DateTimeOffset]::Parse([string]$g.observed_utc)).TotalSeconds -le 150)
$p=Get-CimInstance Win32_Process -Filter ('ProcessId='+[int]$r7.pid) -ErrorAction Stop
$checks.r7_pid_has_exact_launcher=($null -ne $p -and $p.Name -ieq 'pwsh.exe' -and
 $p.CommandLine -like '*Start-CoDesktopR5_R7.ps1*' -and $p.CommandLine -like '* -File *')
$procs=@(Get-CimInstance Win32_Process -Filter "Name='pwsh.exe'" -ErrorAction Stop|
 Where-Object{$_.CommandLine -and $_.CommandLine -match 'Start-CoDesktopR5_R[0-9].*\.ps1' -and
 $_.CommandLine -match '\s-File\s' -and $_.CommandLine -notmatch '\s-Command\s'}|
 Select-Object -ExpandProperty ProcessId)
$checks.exactly_one_native_owner=($procs.Count -eq 1 -and [int]$procs[0] -eq [int]$r7.pid)
$fence=Get-Content -LiteralPath $R9Fence -Raw|ConvertFrom-Json
$checks.historical_release_fence_present=($fence.schema -eq 'CoBar.R7ToR9.FinalMomentSourceFence.R2' -and
 $fence.state -eq 'HOLD_NO_LIVE_CUTOVER')
# Freeze exact task export into a no-clobber, private source-only file.
$raw=[Text.Encoding]::UTF8.GetBytes($xml.OuterXml)
$stamp=[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffffffZ')
$exportPath=Join-Path $Root ('GuardianTaskSnapshot_'+$stamp+'.xml')
$stream=[IO.File]::Open($exportPath,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try{$stream.Write($raw,0,$raw.Length);$stream.Flush($true)}finally{$stream.Dispose()}
$checks.task_snapshot_saved_private=((ExactHash $exportPath) -ceq
 [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($raw)).ToLowerInvariant())
$pass=@($checks.Values|Where-Object{$_ -eq $true}).Count
# Live gates are intentionally separate from source/currentness checks.
$liveGates=[ordered]@{
 guardian_R9_version_lease_issued=$false
 transactional_rollback_effect_tested=$false
 brief_closed_in_two_independent_samples=$false
 user_authorized_live_desktop_interruption=$false
 real_Windows_session_ending_tested=$false
}
$held=@($liveGates.Keys|Where-Object{$liveGates[$_] -ne $true})
$result=[ordered]@{
 schema='CoCivium.CoGuardian.R9LeaseRollback.NoEffectEvidence.R0'
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 state=if($pass -eq $checks.Count){'PASS_SOURCE_PREFLIGHT_WITH_RELEASE_HOLD'}else{'HOLD_SOURCE_OR_TASK_DRIFT'}
 source_checks_passed=$pass;source_checks_total=$checks.Count
 checks=$checks
 release_gates=$liveGates;release_holds=$held
 current_task=$TaskName;current_action='R7_WRAPPER_PINNED'
 current_triggers=@('EXISTING_TIME_PT1M','EXISTING_OWNER_LOGON')
 future_task_action='NOT_AUTHORIZED_AND_NOT_WRITTEN'
 private_snapshot_path=$exportPath
 private_snapshot_sha256=(ExactHash $exportPath)
 original_pre_logon_xml_sha256=$Expected.OriginalXml
 existing_R7_pid=$r7.pid;task_last_run_utc=$info.LastRunTime.ToUniversalTime().ToString('o')
 task_last_result=$info.LastTaskResult
 R9_composed_sha256=$Expected.R9Starter
 R9_policy_sha256=$Expected.R9Policy
 historical_release_fence='HOLD_NO_LIVE_CUTOVER'
 may_reconfigure_task=$false;may_stop_R7=$false;may_start_R9=$false
 no_scheduled_task_changes=$true;no_new_schedulers=$true;external_sends=0
 rollback_preparation='EXACT_XML_SNAPSHOT_SAVED; REHEARSAL_NOT_EXECUTED'
 nonclaims=@('LOCAL_IS_NOT_LANDED','VALIDATION_IS_NOT_ACCEPTANCE',
 'NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF',
 'NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE',
 'HASHING_IS_NOT_SEMANTIC_INGESTION',
 'DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY',
 'PINNED_XML_NE_ROLLBACK_EXECUTION','SOURCE_LEASE_PREFLIGHT_NE_LEASE_ISSUED')
}
$out=Join-Path $Root ('GUARDIAN_R9_PREFLIGHT_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffffffZ')+'.json')
$bytes=[Text.Encoding]::UTF8.GetBytes(($result|ConvertTo-Json -Depth 9)+[Environment]::NewLine)
$dest=[IO.File]::Open($out,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try{$dest.Write($bytes,0,$bytes.Length);$dest.Flush($true)}finally{$dest.Dispose()}
[pscustomobject]@{
 state=$result.state;passed=$pass;total=$checks.Count
 failed=@($checks.Keys|Where-Object{-not $checks[$_]})
 held=$held
 receipt=$out;private_xml_sha256=$result.private_snapshot_sha256
 task_mutations=0
}|ConvertTo-Json -Depth 6 -Compress
if($pass -ne $checks.Count){exit 2}
