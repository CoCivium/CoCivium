param([switch]$DryRun)
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$TaskName='CoGuardianTrayWatchdogR0'
$OldWrapper=Join-Path $PSScriptRoot 'CoGuardianPlusR7_R5.vbs'
$NewWrapper=Join-Path $PSScriptRoot 'CoGuardianPlusR7_R6.vbs'
$Combined=Join-Path $PSScriptRoot 'Invoke-CoGuardianAndR7_R6.ps1'
$Recovery=Join-Path $PSScriptRoot 'Invoke-CoBarR7Recovery_R3.ps1'
$Pins=@{
 OldWrapper='0c9cfd9bff91333b4ac1e416ab71151c8b4a813229d0026f907800314fbdaa1b'
 NewWrapper='dfd12854fb8001f5250892336bde622e516698a7aea04f138a3595bb2efdcaa3'
 Combined='a2648fa19294ea5ea98fd0a89b6f8a1b23f2ce02fe00f6f40e20c357bc125ef1'
 Recovery='6c4a1399882fcb23cd937edf2e4212f767c821a3a16a73a889723171213eec6f'
}
function Digest([string]$p){
 if(-not [IO.File]::Exists($p)){throw 'SOURCE_NOT_FOUND'}
 [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([IO.File]::ReadAllBytes($p))).ToLowerInvariant()
}
if((Digest $OldWrapper) -ne $Pins.OldWrapper -or (Digest $NewWrapper) -ne $Pins.NewWrapper -or
  (Digest $Combined) -ne $Pins.Combined -or (Digest $Recovery) -ne $Pins.Recovery){throw 'PIN_DRIFT'}
$task=Get-ScheduledTask -TaskName $TaskName -ErrorAction Stop
$oldAction=@($task.Actions)
$oldTriggers=@($task.Triggers)
if($oldAction.Count -ne 1 -or $oldTriggers.Count -ne 1 -or
   [string]$oldAction[0].Execute -ine 'wscript.exe' -or
   [string]$oldAction[0].Arguments -cne ('"'+$OldWrapper+'"') -or
   $oldTriggers[0].CimClass.CimClassName -ne 'MSFT_TaskTimeTrigger' -or
   $oldTriggers[0].Repetition.Interval -ne 'PT1M' -or
   [string]$task.Principal.LogonType -ne 'Interactive' -or
   [string]$task.Principal.UserId -ne 'Owner' -or
   [string]$task.Settings.MultipleInstances -ne 'IgnoreNew'){throw 'NOT_EXPECTED_EXISTING_TASK'}
[xml]$priorXml=Export-ScheduledTask -TaskName $TaskName -ErrorAction Stop
$login=New-ScheduledTaskTrigger -AtLogOn -User 'X2\Owner'
if($login.CimClass.CimClassName -ne 'MSFT_TaskLogonTrigger' -or $login.UserId -ne 'X2\Owner'){
 throw 'LOGON_TRIGGER_UNEXPECTED'
}
$doc=[ordered]@{
 schema='CoCivium.CoBarR7.ExistingGuardianTaskLogonBinding.R0'
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 state='PASS_LOGON_BIND_PREFLIGHT_NO_EFFECT'
 task=$TaskName
 previous_action='wscript.exe "'+$OldWrapper+'"'
 proposed_action='wscript.exe "'+$NewWrapper+'"'
 original_time_trigger='PT1M'
 proposed_logon_user='X2\Owner'
 source_sha256=$Pins
 new_tasks=0;new_schedulers=0
 task_xml_snapshot=$null;task_xml_snapshot_sha256=$null
 task_settings_changed=$false
 live_bar_changed=$false
 reboot_tested=$false
 actual_logon_tested=$false
 rollback='NOT_NEEDED'
}
if($DryRun){$doc|ConvertTo-Json -Depth 8 -Compress;exit 0}
$backup=Join-Path $PSScriptRoot ('task_before_logon_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')+'.xml')
$blob=[Text.Encoding]::UTF8.GetBytes($priorXml.OuterXml)
$f=[IO.File]::Open($backup,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try{$f.Write($blob,0,$blob.Length);$f.Flush($true)}finally{$f.Dispose()}
$doc.task_xml_snapshot=$backup
$doc.task_xml_snapshot_sha256=Digest $backup
$changed=$false
try{
 $newAction=New-ScheduledTaskAction -Execute 'wscript.exe' -Argument ('"'+$NewWrapper+'"')
 [void](Set-ScheduledTask -TaskName $TaskName -Action $newAction -Trigger @($oldTriggers[0],$login) -ErrorAction Stop)
 $changed=$true
 $check=Get-ScheduledTask -TaskName $TaskName -ErrorAction Stop
 $acts=@($check.Actions);$trigs=@($check.Triggers)
 if($acts.Count -ne 1 -or $acts[0].Execute -ine 'wscript.exe' -or
   [string]$acts[0].Arguments -cne ('"'+$NewWrapper+'"') -or $trigs.Count -ne 2){throw 'TASK_ACTION_OR_TRIGGER_NOT_READ_BACK'}
 if(@($trigs|Where-Object {$_.CimClass.CimClassName -eq 'MSFT_TaskTimeTrigger'}).Count -ne 1 -or
    @($trigs|Where-Object {$_.CimClass.CimClassName -eq 'MSFT_TaskLogonTrigger' -and $_.UserId -eq 'X2\Owner'}).Count -ne 1){
    throw 'TASK_TRIGGER_SET_UNEXPECTED'
 }
 $tt=@($trigs|Where-Object {$_.CimClass.CimClassName -eq 'MSFT_TaskTimeTrigger'})[0]
 if($tt.Repetition.Interval -ne $oldTriggers[0].Repetition.Interval -or
    $tt.StartBoundary -ne $oldTriggers[0].StartBoundary){throw 'ORIGINAL_TIME_TRIGGER_DRIFT'}
 if([string]$check.Principal.LogonType -ne [string]$task.Principal.LogonType -or
    [string]$check.Principal.UserId -ne [string]$task.Principal.UserId -or
    [string]$check.Settings.MultipleInstances -ne [string]$task.Settings.MultipleInstances){throw 'OWNER_SETTINGS_DRIFT'}
 # XML comparison of every setting/principal; not just selected fields.
 [xml]$afterXml=Export-ScheduledTask -TaskName $TaskName -ErrorAction Stop
 foreach($section in @('Principals','Settings')){
   $before=$priorXml.SelectSingleNode("//*[local-name()='"+$section+"']")
   $after=$afterXml.SelectSingleNode("//*[local-name()='"+$section+"']")
   if($null -eq $before -or $null -eq $after -or $before.InnerXml -cne $after.InnerXml){throw ('XML_'+$section+'_DRIFT')}
 }
 $doc.state='PASS_LOGON_TRIGGER_ADDED_TO_EXISTING_GUARDIAN_TASK'
 $doc.rollback='OLD_TASK_XML_SAVED_RESTORE_SCRIPT_REQUIRED_IF_NEXT_CHANGE'
}catch{
 $doc.state='HOLD_LOGON_TRIGGER_CUTOVER'
 $doc['error']=$_.Exception.Message
 if($changed){
  try{
   [void](Set-ScheduledTask -TaskName $TaskName -Action $oldAction[0] -Trigger $oldTriggers[0] -ErrorAction Stop)
   $restore=Get-ScheduledTask -TaskName $TaskName -ErrorAction Stop
   if(@($restore.Triggers).Count -eq 1 -and
     @($restore.Actions).Count -eq 1 -and
     [string]$restore.Actions[0].Arguments -ceq ('"'+$OldWrapper+'"')){
     $doc.rollback='ORIGINAL_TASK_ACTION_AND_TRIGGER_RESTORED'
   }else{$doc.rollback='HOLD_ROLLBACK_READBACK'}
  }catch{$doc.rollback='HOLD_ROLLBACK_FAILED_'+$_.Exception.Message}
 }
}
$out=Join-Path $PSScriptRoot ('logon_binding_receipt_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')+'.json')
$raw=[Text.Encoding]::UTF8.GetBytes(($doc|ConvertTo-Json -Depth 8)+[Environment]::NewLine)
$f=[IO.File]::Open($out,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try{$f.Write($raw,0,$raw.Length);$f.Flush($true)}finally{$f.Dispose()}
$doc|ConvertTo-Json -Depth 8 -Compress
if($doc.state -ne 'PASS_LOGON_TRIGGER_ADDED_TO_EXISTING_GUARDIAN_TASK'){exit 2}
