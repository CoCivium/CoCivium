$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$root=$PSScriptRoot
$taskName='CoGuardianTrayWatchdogR0'
$backup=Join-Path $root 'task_before_logon_20261130T145145680Z.xml'
$task=Get-ScheduledTask -TaskName $taskName -ErrorAction Stop
$info=Get-ScheduledTaskInfo -TaskName $taskName
[xml]$old=Get-Content -LiteralPath $backup -Raw
[xml]$cur=Export-ScheduledTask -TaskName $taskName
function Part($xml,[string]$name){
 $n=$xml.SelectSingleNode("//*[local-name()='"+$name+"']")
 if($null -eq $n){return $null}
 return $n.InnerXml
}
function Digest($p) {
 (Get-FileHash -LiteralPath $p -Algorithm SHA256 -ErrorAction Stop).Hash.ToLowerInvariant()
}
$checks=[ordered]@{}
$checks.original_time_trigger_xml_unchanged=((Part $old 'TimeTrigger') -ceq (Part $cur 'TimeTrigger'))
$checks.principal_xml_unchanged=((Part $old 'Principals') -ceq (Part $cur 'Principals'))
$checks.settings_xml_unchanged=((Part $old 'Settings') -ceq (Part $cur 'Settings'))
$trigger=@($task.Triggers)
$checks.trigger_count_exact=($trigger.Count -eq 2)
$checks.time_trigger_count=(@($trigger|Where-Object{$_.CimClass.CimClassName -eq 'MSFT_TaskTimeTrigger'}).Count -eq 1)
$checks.logon_trigger_count=(@($trigger|Where-Object{$_.CimClass.CimClassName -eq 'MSFT_TaskLogonTrigger' -and $_.UserId -eq 'X2\Owner'}).Count -eq 1)
$checks.same_existing_task_identity=([string]$taskName -eq 'CoGuardianTrayWatchdogR0' -and $task.Principal.UserId -eq 'Owner')
$checks.only_one_action=(@($task.Actions).Count -eq 1)
$checks.r6_wrapper_action=([string]$task.Actions[0].Arguments -ceq ('"'+(Join-Path $root 'CoGuardianPlusR7_R6.vbs')+'"'))
$checks.wrapper_sha256=((Digest (Join-Path $root 'CoGuardianPlusR7_R6.vbs')) -eq 'dfd12854fb8001f5250892336bde622e516698a7aea04f138a3595bb2efdcaa3')
$checks.recovery_sha256=((Digest (Join-Path $root 'Invoke-CoBarR7Recovery_R3.ps1')) -eq '6c4a1399882fcb23cd937edf2e4212f767c821a3a16a73a889723171213eec6f')
$checks.backup_sha256=((Digest $backup) -eq 'f9c5e72080e855ff7d29567f39f147892df6eddbc35b485ce84eae2fdc44545f')
$checks.last_scheduled_result=($info.LastTaskResult -eq 0 -and $info.LastRunTime.ToUniversalTime() -gt [datetime]'2026-11-30T14:51:45Z')
$status=Get-Content -LiteralPath (Join-Path $root 'guardian_r7_task_status.json') -Raw|ConvertFrom-Json
$checks.same_effect_worker_ack=($status.state -eq 'PASS_COMBINED_EXISTING_GUARDIAN_AND_R7' -and $status.guardian -eq 'PASS_EXISTING_WATCHDOG_INVOCATION' -and $status.r7 -eq 'PASS_SCOPED_RECOVERY_CHECK' -and $status.r7_helper_sha256 -eq '6c4a1399882fcb23cd937edf2e4212f767c821a3a16a73a889723171213eec6f')
$native=Get-Content -LiteralPath 'D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\renderer_status.json' -Raw|ConvertFrom-Json
$bars=@(Get-CimInstance Win32_Process -Filter "Name='pwsh.exe'" |Where-Object{$_.CommandLine -and $_.CommandLine -match 'Start-CoDesktopR5_R[0-9]+\.ps1'})
$checks.one_native_bar_only=($bars.Count -eq 1 -and $bars[0].ProcessId -eq $native.pid -and $native.pid -eq 59440)
$checks.native_receiver_ack_boundary=($native.coobserve_r6_state -eq 'PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER' -and $native.receiver_ack -eq 'NOT_ESTABLISHED' -and $native.coobserve_r6_ack_sha256 -eq 'b4ba1a64d3242e30a2aae1c95eb035186dcc57541d79386bf8498440284ff735')
$boot=(Get-CimInstance Win32_OperatingSystem).LastBootUpTime.ToUniversalTime()
$checks.no_fake_actual_reboot=($boot -lt [datetime]'2026-11-30T14:00:00Z')
$pass=@($checks.Values|Where-Object{$_ -eq $true}).Count
$receipt=[ordered]@{
 schema='CoCivium.CoBarR7.GuardianLogonBindingIndependentReadback.R0'
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 state=if($pass -eq $checks.Count){'PASS_LOGON_BINDING_AND_RECURRENT_GUARDIAN_R7_NOOP'}else{'HOLD_LOGON_BINDING_AUDIT'}
 passed=$pass;total=$checks.Count;checks=$checks
 current_bar_pid=$native.pid
 reboot_not_executed=$true;logon_not_executed=$true
 logon_trigger_registered=$true
 new_tasks=0;external_sends=0
 original_task_xml_sha256=(Digest $backup)
 real_os_boot_utc=$boot.ToString('o')
 user_acceptance='NOT_TESTED'
 nonclaims=@('LOGON_TRIGGER_REGISTERED_NE_LOGON_OBSERVED','BOOT_POLICY_SYNTHETIC_PASS_NE_COLD_REBOOT_PASS',
 'LOCAL_IS_NOT_LANDED','VALIDATION_IS_NOT_ACCEPTANCE','NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF',
 'NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE','HASHING_IS_NOT_SEMANTIC_INGESTION',
 'DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY')
}
$out=Join-Path $root ('IndependentLogonBinding_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')+'.json')
$raw=($receipt|ConvertTo-Json -Depth 8)+[Environment]::NewLine
[IO.File]::WriteAllText($out,$raw,[Text.UTF8Encoding]::new($false))
[pscustomobject]@{state=$receipt.state;passed=$pass;total=$checks.Count;file=$out;failed=@($checks.Keys|Where-Object{$checks[$_] -ne $true})}|ConvertTo-Json -Depth 5 -Compress
if($pass -ne $checks.Count){exit 2}
