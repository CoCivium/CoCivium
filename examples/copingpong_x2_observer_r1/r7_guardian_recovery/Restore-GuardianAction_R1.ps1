param([switch]$DryRun)
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$task='CoGuardianTrayWatchdogR0'
$old='D:\CoCivium\CoFarm\CoDesktop\CoGuardianTray_R0_20261114\CoGuardianWatchdog_R0.vbs'
$new=Join-Path $PSScriptRoot 'CoGuardianPlusR7_R5.vbs'
$oldDigest='fb6b0b7725b7497d3dc042cf7ca04eb14b0e735169e303649cac096f475f532b'
$newDigest='0c9cfd9bff91333b4ac1e416ab71151c8b4a813229d0026f907800314fbdaa1b'
function D([string]$p){
 if(-not(Test-Path -LiteralPath $p)){throw 'MISSING'}
 (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()
}
# Exact preflight. Do not clobber an independently changed action.
if((D $old) -ne $oldDigest -or (D $new) -ne $newDigest){throw 'SOURCE_DRIFT'}
$t=Get-ScheduledTask -TaskName $task -ErrorAction Stop
$a=@($t.Actions)
if($a.Count -ne 1 -or [string]$a[0].Execute -ine 'wscript.exe' -or
 [string]$a[0].Arguments -cne ('"'+$new+'"')){throw 'NOT_CURRENTLY_OWNED_WRAPPER'}
if([string]$t.Principal.LogonType -ne 'Interactive' -or
 [string]$t.Settings.MultipleInstances -ne 'IgnoreNew'){throw 'AUTHORITY_DRIFT'}
if($DryRun){
 [pscustomobject]@{state='PASS_ROLLBACK_PREFLIGHT_NO_EFFECT';task=$task;
   original_action='wscript.exe '+$old;wrapper_action='wscript.exe "'+$new+'"';
   new_tasks=0;effects=0}|ConvertTo-Json -Compress
 exit 0
}
$newAction=New-ScheduledTaskAction -Execute 'wscript.exe' -Argument $old
[void](Set-ScheduledTask -TaskName $task -Action $newAction -ErrorAction Stop)
$after=Get-ScheduledTask -TaskName $task -ErrorAction Stop
$check=@($after.Actions)
if($check.Count -ne 1 -or [string]$check[0].Execute -ine 'wscript.exe' -or
 [string]$check[0].Arguments -cne $old){throw 'ROLLBACK_NOT_VERIFIED'}
$receipt=[ordered]@{schema='CoCivium.CoGuardian.R7.ActionRollback.R1';
 utc=[DateTimeOffset]::UtcNow.ToString('o');state='PASS_PRIOR_WATCHDOG_TASK_ACTION_RESTORED';
 task=$task;new_task=0;new_scheduler=0;
 prior_abi_sha256=$oldDigest;wrapper_sha256=$newDigest}
$dest=Join-Path $PSScriptRoot ('rollback_receipt_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')+'.json')
[IO.File]::WriteAllText($dest,($receipt|ConvertTo-Json -Depth 6)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
$receipt|ConvertTo-Json -Compress
