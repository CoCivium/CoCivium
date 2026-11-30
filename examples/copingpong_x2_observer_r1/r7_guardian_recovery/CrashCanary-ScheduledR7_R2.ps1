param([switch]$DryRun)
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$Root=$PSScriptRoot
$Task='CoGuardianTrayWatchdogR0'
$expectedArg='"'+(Join-Path $Root 'CoGuardianPlusR7_R4.vbs')+'"'
$Runner=Join-Path $Root 'Invoke-CoBarR7Recovery_R1.ps1'
$R7='D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7'
$Start=Join-Path $R7 'Start-CoDesktopR5_R7.ps1'
$Status=Join-Path $R7 'renderer_status.json'
$upstream='D:\CoCivium\CoFarm\CoObserve_IsolatedReceiver_20261130_R6\RECEIVER_ACK_R6.json'
function Get-CanaryDigest([string]$path){
 if(-not(Test-Path -LiteralPath $path)){throw 'MISSING_SOURCE'}
 return (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
}
function Owned([int]$who) {
 $p=Get-CimInstance Win32_Process -Filter ('ProcessId='+$who) -ErrorAction Stop
 return ($null -ne $p -and $p.Name -ieq 'pwsh.exe' -and $p.CommandLine -like ('*'+$Start+'*'))
}
function OtherBars {
 return @(
   Get-CimInstance Win32_Process -Filter "Name='pwsh.exe'" -ErrorAction Stop |
   Where-Object {$_.CommandLine -and $_.CommandLine -match 'Start-CoDesktopR5_R[0-9]+\.ps1'}
 )
}
function State([string]$p){
 if(-not(Test-Path -LiteralPath $p)){return $null}
 return Get-Content -LiteralPath $p -Raw | ConvertFrom-Json
}
function GoodLive([int]$who){
 if(-not (Owned $who)){return $false}
 $s=State $Status
 if($null -eq $s -or $s.pid -ne $who -or $s.bar_visible -ne $true -or
  $s.orb_visible -ne $true -or $s.appbar_registered -ne $true -or
  $s.coobserve_r6_state -ne 'PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER' -or
  $s.receiver_ack -ne 'NOT_ESTABLISHED'){return $false}
 $ack=Join-Path $R7 ('r5_r6_receiver_ack_'+[string]$who+'.json')
 if(-not(Test-Path -LiteralPath $ack)){return $false}
 $a=State $ack
 if($a.receiver_pid -ne $who -or
  $a.work_id -ne 'CoObserve.IsolatedReceiver.20261130.R6' -or
  $a.source_ack_sha256 -ne (Get-CanaryDigest $upstream) -or
  $s.coobserve_r6_ack_sha256 -ne (Get-CanaryDigest $ack)){return $false}
 return $true
}
$baseline=State $Status
if($null -eq $baseline -or $baseline.pid -ne 60000){throw 'BASELINE_R7_PID_NOT_MATCHED'}
if(-not(GoodLive 60000)){throw 'BASELINE_OWNER_NOT_QUALIFIED'}
if(@(OtherBars).Count -ne 1){throw 'EXISTING_DUPLICATE_OWNERS'}
$t=Get-ScheduledTask -TaskName $Task -ErrorAction Stop
$a=@($t.Actions)
if($a.Count -ne 1 -or [string]$a[0].Execute -ine 'wscript.exe' -or
 [string]$a[0].Arguments -cne $expectedArg){throw 'TASK_ACTION_NOT_BOUND_TO_APPROVED_WRAPPER'}
if([string]$t.Principal.LogonType -ne 'Interactive' -or [string]$t.Settings.MultipleInstances -ne 'IgnoreNew'){throw 'TASK_AUTHORITY_CHANGED'}
$last=State (Join-Path $R7 'last_exit.json')
if($null -ne $last -and $last.pid -eq 60000 -and $last.state -eq 'STOPPED'){throw 'CURRENT_OWNER_INTENTIONALLY_STOPPED'}
$startTick=Get-ScheduledTaskInfo -TaskName $Task
$lastRunUtc=$startTick.LastRunTime.ToUniversalTime()
$startUtc=[DateTimeOffset]::UtcNow
$beforeSha=Get-CanaryDigest (Join-Path $R7 'r5_r6_receiver_ack_60000.json')
$record=[ordered]@{
 schema='CoCivium.CoBarR7.GuardianScheduledCrashRecovery.R0'
 armed_utc=$startUtc.ToString('o')
 state='ARMED_ONE_SHOT_CRASH_PROBE'
 task=$Task;old_pid=60000
 old_ack_sha256=$beforeSha
 before_task_run_utc=$lastRunUtc.ToString('o')
 intended_effect='FORCE_TERMINATE_ONE_EXACT_ELECTED_NATIVE_R7_OWNER_FOR_LOCAL_RECOVERY_TEST'
 task_scope='EXISTING_OWNER_INTERACTIVE_ONE_MINUTE'
 actual_new_pid=$null;actual_new_ack_sha256=$null
 task_trigger_witness=$false
 guardian_wrapper_witness=$false
 receiver_readproof_witness=$false
 duplicate_owner_count=$null
 manual_fallback_used=$false
 new_tasks=0;new_schedulers=0;external_sends=0
 user_interaction_required=0
 error=$null
 nonclaims=@('BOUNDED_CRASH_CANARY_NE_REBOOT_RECOVERY',
 'SAME_HOST_NOT_OFFHOST','LOCAL_R7_HISTORY_NOT_LIVE_WORLD_FACTS',
 'NATIVE_RECEIPT_NOT_HUMAN_ACCEPTANCE','NO_COEX_CANON_PUBLIC_RELEASE')
}
if($DryRun){$record.state='PASS_CRASH_CANARY_PREFLIGHT_NO_EFFECT';$record|ConvertTo-Json -Depth 7 -Compress;exit 0}
$armedPath=Join-Path $Root ('armed_crash_probe_'+$startUtc.ToString('yyyyMMddTHHmmssfffffffZ')+'.json')
$armed=[Text.Encoding]::UTF8.GetBytes(($record|ConvertTo-Json -Depth 7)+[Environment]::NewLine)
$fs=[IO.File]::Open($armedPath,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try {$fs.Write($armed,0,$armed.Length);$fs.Flush($true)}finally{$fs.Dispose()}
# Bounded fault injection. NO Stop-CoDesktop helper: its clean exit would mask crash recovery.
Stop-Process -Id 60000 -Force -ErrorAction Stop
Start-Sleep -Milliseconds 300
if(Owned 60000){throw 'FORCED_TERMINATION_DID_NOT_EXIT'}
$done=$false
for($i=0;$i -lt 540;$i++){
 Start-Sleep -Milliseconds 200
 $info=Get-ScheduledTaskInfo -TaskName $Task -ErrorAction Stop
 $lastTick=[DateTimeOffset]$info.LastRunTime.ToUniversalTime()
 if($lastTick -gt $startUtc){$record.task_trigger_witness=$true}
 $wrapper=State (Join-Path $Root 'guardian_r7_task_status.json')
 if($null -ne $wrapper -and [DateTimeOffset]::Parse($wrapper.observed_utc) -gt $startUtc -and
    $wrapper.state -eq 'PASS_COMBINED_EXISTING_GUARDIAN_AND_R7' -and
    $wrapper.guardian -eq 'PASS_EXISTING_WATCHDOG_INVOCATION'){
    $record.guardian_wrapper_witness=$true
 }
 $s=State $Status
 if($null -eq $s -or [int]$s.pid -eq 60000 -or [int]$s.pid -le 0){continue}
 $who=[int]$s.pid
 if(GoodLive $who){
   $record.actual_new_pid=$who
   $record.actual_new_ack_sha256=Get-CanaryDigest (Join-Path $R7 ('r5_r6_receiver_ack_'+[string]$who+'.json'))
   $record.receiver_readproof_witness=$true
   $record.duplicate_owner_count=@(OtherBars).Count
   if($record.task_trigger_witness -and $record.guardian_wrapper_witness -and
     $record.duplicate_owner_count -eq 1){$done=$true;break}
 }
}
if($done){
 $record.state='PASS_EXISTING_WINDOWS_TASK_RECOVERED_UNEXPECTED_R7_EXIT'
}else{
 $record.state='HOLD_SCHEDULED_AUTO_RECOVERY'
 $record.error='Task trigger, Guardian wrapper, receiver ACK or one-owner verification absent within bounded window.'
 # Fail-safe recovery, but must never be reported as unattended.
 $record.manual_fallback_used=$true
 & 'C:\Program Files\PowerShell\7\pwsh.exe' -NoProfile -NonInteractive -File $Runner -Mode Act | Out-Null
 Start-Sleep -Seconds 2
 $s=State $Status
 if($null -ne $s -and (GoodLive ([int]$s.pid))){
   $record['fallback_restored_pid']=[int]$s.pid
 }else{$record['fallback_restored_pid']=$null}
}
$record['finished_utc']=[DateTimeOffset]::UtcNow.ToString('o')
$receipt=Join-Path $Root ('crash_recovery_receipt_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffffffZ')+'.json')
[IO.File]::WriteAllText($receipt,($record|ConvertTo-Json -Depth 7)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
$record['receipt']=$receipt
$record|ConvertTo-Json -Depth 7 -Compress
if(-not $done){exit 2}
