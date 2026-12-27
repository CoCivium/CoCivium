$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$task='CoGuardianTrayWatchdogR0'
$root=$PSScriptRoot
$old=Join-Path $root 'CoGuardianPlusR7_R4.vbs'
$new=Join-Path $root 'CoGuardianPlusR7_R5.vbs'
function D([string]$p){
 (Get-FileHash -LiteralPath $p -Algorithm SHA256 -ErrorAction Stop).Hash.ToLowerInvariant()
}
if((D $old) -ne '996d82070a907e233001e272e7e34beba45c15ae2dd3eba9ea430d55291987f6' -or
 (D $new) -ne '0c9cfd9bff91333b4ac1e416ab71151c8b4a813229d0026f907800314fbdaa1b' -or
 (D (Join-Path $root 'Invoke-CoGuardianAndR7_R5.ps1')) -ne 'dceb30cfaf337cf2d7acbce4506b5e76c505a0284aac1dae3832221db2c02380'){throw 'SOURCE_PIN_CHANGED'}
$t=Get-ScheduledTask -TaskName $task -ErrorAction Stop
$a=@($t.Actions)
if($a.Count -ne 1 -or [string]$a[0].Execute -ine 'wscript.exe' -or
 [string]$a[0].Arguments -cne ('"'+$old+'"') -or
 [string]$t.Principal.LogonType -ne 'Interactive' -or
 [string]$t.Settings.MultipleInstances -ne 'IgnoreNew'){throw 'NOT_CURRENT_R4_WRAPPER'}
$backup=Join-Path $root ('task_before_r5_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssffffZ')+'.xml')
[IO.File]::WriteAllText($backup,(Export-ScheduledTask -TaskName $task),[Text.UTF8Encoding]::new($false))
$state='HOLD_R5_TASK_BIND'
$reversion='NOT_NEEDED'
try {
 $action=New-ScheduledTaskAction -Execute 'wscript.exe' -Argument ('"'+$new+'"')
 [void](Set-ScheduledTask -TaskName $task -Action $action -ErrorAction Stop)
 $after=Get-ScheduledTask -TaskName $task -ErrorAction Stop
 $b=@($after.Actions)
 if($b.Count -ne 1 -or [string]$b[0].Arguments -cne ('"'+$new+'"') -or
  [string]$b[0].Execute -ine 'wscript.exe'){throw 'TASK_READBACK_NOT_R5'}
 $state='PASS_REBOUND_EXISTING_GUARDIAN_TASK_TO_CORRECTED_R5'
}catch{
 $reason=$_.Exception.Message
 $cur=Get-ScheduledTask -TaskName $task -ErrorAction SilentlyContinue
 if($cur -and [string](@($cur.Actions)[0].Arguments) -ceq ('"'+$new+'"')){
  $restore=New-ScheduledTaskAction -Execute 'wscript.exe' -Argument ('"'+$old+'"')
  [void](Set-ScheduledTask -TaskName $task -Action $restore -ErrorAction Stop)
  $reversion='RESTORED_PREVIOUS_R4_TASK_ACTION'
 }
}
$receipt=[ordered]@{schema='CoCivium.CoGuardian.R7.CorrectedTaskAction.R1';
 state=$state;utc=[DateTimeOffset]::UtcNow.ToString('o');task=$task;
 backup=$backup;backup_sha256=(D $backup);old_wrapper_sha256=(D $old);
 new_wrapper_sha256=(D $new);reversion=$reversion;new_task=0;new_scheduler=0;
 note='Previous R4 recovery failed safely on zero-element Get-BarProcesses; R5 uses R2 helper with array coercion.'}
$path=Join-Path $root ('task_rebind_r5_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssffffZ')+'.json')
[IO.File]::WriteAllText($path,($receipt|ConvertTo-Json -Depth 7)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
$receipt|ConvertTo-Json -Depth 7 -Compress
if($state -ne 'PASS_REBOUND_EXISTING_GUARDIAN_TASK_TO_CORRECTED_R5'){exit 2}
