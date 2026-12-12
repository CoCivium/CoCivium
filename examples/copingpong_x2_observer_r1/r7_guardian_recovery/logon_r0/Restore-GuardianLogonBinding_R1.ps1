param([switch]$DryRun)
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$TaskName='CoGuardianTrayWatchdogR0'
$Old=Join-Path $PSScriptRoot 'CoGuardianPlusR7_R5.vbs'
$Current=Join-Path $PSScriptRoot 'CoGuardianPlusR7_R6.vbs'
$Backup=Join-Path $PSScriptRoot 'task_before_logon_20261130T145145680Z.xml'
function Get-DigestExact([string]$path) {
 if(-not [IO.File]::Exists($path)){throw 'MISSING_PINNED_SOURCE'}
 return [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([IO.File]::ReadAllBytes($path))).ToLowerInvariant()
}
if((Get-DigestExact $Current) -ne 'dfd12854fb8001f5250892336bde622e516698a7aea04f138a3595bb2efdcaa3' -or
 (Get-DigestExact $Old) -ne '0c9cfd9bff91333b4ac1e416ab71151c8b4a813229d0026f907800314fbdaa1b' -or
 (Get-DigestExact $Backup) -ne 'f9c5e72080e855ff7d29567f39f147892df6eddbc35b485ce84eae2fdc44545f'){
 throw 'PIN_DRIFT_RESTORE_HELD'
}
$task=Get-ScheduledTask -TaskName $TaskName -ErrorAction Stop
$triggers=@($task.Triggers)
$actions=@($task.Actions)
if($triggers.Count -ne 2 -or $actions.Count -ne 1 -or
 $actions[0].Execute -ine 'wscript.exe' -or [string]$actions[0].Arguments -cne ('"'+$Current+'"') -or
 @($triggers|Where-Object{$_.CimClass.CimClassName -eq 'MSFT_TaskLogonTrigger' -and $_.UserId -eq 'X2\Owner'}).Count -ne 1 -or
 @($triggers|Where-Object{$_.CimClass.CimClassName -eq 'MSFT_TaskTimeTrigger' -and $_.Repetition.Interval -eq 'PT1M'}).Count -ne 1){
 throw 'NOT_CURRENT_SOURCE_AUTHORITY'
}
[xml]$before=Get-Content -LiteralPath $Backup -Raw
[xml]$nowXml=Export-ScheduledTask -TaskName $TaskName
foreach($section in @('Principals','Settings')){
 $prev=$before.SelectSingleNode("//*[local-name()='"+$section+"']")
 $current=$nowXml.SelectSingleNode("//*[local-name()='"+$section+"']")
 if($null -eq $prev -or $null -eq $current -or $prev.InnerXml -cne $current.InnerXml){throw ('TASK_'+$section+'_DRIFT')}
}
$original=@($task.Triggers | Where-Object {$_.CimClass.CimClassName -eq 'MSFT_TaskTimeTrigger'})
if(@($original).Count -ne 1){throw 'ORIGINAL_TIME_TRIGGER_MISSING'}
$one=@($original)[0]
$result=[ordered]@{
 schema='CoCivium.CoBarR7.LogonGuardianTaskRollback.R0'
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 state='PASS_ROLLBACK_PREFLIGHT_NO_EFFECT'
 task=$TaskName
 present_logon_trigger='X2\Owner'
 original_time_trigger=$one.Repetition.Interval
 existing_task_only=$true
 original_task_backup_sha256='f9c5e72080e855ff7d29567f39f147892df6eddbc35b485ce84eae2fdc44545f'
 effect='NONE'
}
if($DryRun){$result|ConvertTo-Json -Depth 6 -Compress;exit 0}
$oldAction=New-ScheduledTaskAction -Execute 'wscript.exe' -Argument ('"'+$Old+'"')
[void](Set-ScheduledTask -TaskName $TaskName -Action $oldAction -Trigger $one -ErrorAction Stop)
$recheck=Get-ScheduledTask -TaskName $TaskName -ErrorAction Stop
if(@($recheck.Triggers).Count -ne 1 -or $recheck.Triggers[0].CimClass.CimClassName -ne 'MSFT_TaskTimeTrigger' -or
 @($recheck.Actions).Count -ne 1 -or [string]$recheck.Actions[0].Arguments -cne ('"'+$Old+'"')){
 throw 'ROLLBACK_EFFECT_NOT_ACCEPTED'
}
$result.state='PASS_REMOVED_CANDIDATE_LOGON_TRIGGER_RESTORED_PREDECESSOR_TASK'
$result.effect='EXISTING_TASK_ACTION_AND_TRIGGERS_RESTORED'
$out=Join-Path $PSScriptRoot ('logon_rollback_receipt_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')+'.json')
[IO.File]::WriteAllText($out,($result|ConvertTo-Json -Depth 6)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
$result|ConvertTo-Json -Depth 6 -Compress
