param([switch]$InspectOnly)
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$TaskName='CoGuardianTrayWatchdogR0'
$Root=$PSScriptRoot
$Normalized=Join-Path $Root 'GuardianTaskRestoreUtf8_20261130T164102575206Z.xml'
$ExpectedHash='06cad508f350eb3fba3659d5faecaaf5d7c4e709ab25c38d5a6a7aed3c0d954b'
$ExpectedR7Wrapper='D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\CoGuardianPlusR7_R6.vbs'
$ExpectedR7Status='D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\renderer_status.json'
$RequiredSourceReceipt=Join-Path $Root 'NATIVE_INMEM_XML_QA_R2_20261130T1644226822845Z.json'
function Digest([string]$p){[Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([IO.File]::ReadAllBytes($p))).ToLowerInvariant()}
function CountTriggers([object]$task){@($task.Definition.Triggers.Count)[0]}
function AssertNoTask($folder,$name){
 try{$check=$folder.GetTask($name);if($null -ne $check){throw 'SANDBOX_TASK_PREEXISTS'}}catch{
   if($_.Exception.Message -eq 'SANDBOX_TASK_PREEXISTS'){throw}
   # Task not found HRESULT 0x80070002 is expected.
   if($_.Exception.HResult -ne -2147024894){throw}
 }
}
$record=[ordered]@{
 schema='CoCivium.CoGuardian.R9Rollback.DisposableTaskRehearsal.R0'
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 state='HOLD_NOT_ATTEMPTED'
 mode=if($InspectOnly){'INSPECT_ONLY'}else{'ISOLATED_DISABLED_TASK_REHEARSAL'}
 original_task=$TaskName
 isolated_task_name=$null
 isolated_task_created=$false
 isolated_task_disabled=$null
 isolated_task_deleted=$false
 replacement_from_normalized_XML_accepted=$false
 reversed_to_sandbox_baseline=$false
 incumbent_guardian_unchanged=$false
 incumbent_R7_unchanged=$false
 output_covers_real_R7_restart=$false
 test_action_exec_count=0
 no_scheduled_task_started_by_test=$true
 no_native_cobar_changes=$true
 no_existing_task_reconfigured=$true
 error=$null
 steps=@()
 nonclaims=@('DISPOSABLE_TASK_REHEARSAL_NE_LIVE_GUARDIAN_ROLLBACK',
             'SANDBOX_DISABLED_NOOP_ACTION_NE_REAL_RECOVERY_ACTION',
             'LOCAL_IS_NOT_LANDED','VALIDATION_IS_NOT_ACCEPTANCE',
             'NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF',
             'NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE',
             'HASHING_IS_NOT_SEMANTIC_INGESTION',
             'DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY')
}
$folder=$null;$shadowCreated=$false;$name=$null;$snapshotBefore=$null
try{
 if((Digest $Normalized) -cne $ExpectedHash){throw 'NORMALIZED_XML_SOURCE_DRIFT'}
 $qa=Get-Content -LiteralPath $RequiredSourceReceipt -Raw | ConvertFrom-Json
 if($qa.state -ne 'PASS_WINDOWS_IN_MEMORY_TASK_XML_PARSE_ONLY' -or [int]$qa.passed -ne 13){throw 'PREDECESSOR_NATIVE_XML_PROOF_MISSING'}
 $incumbent=Get-ScheduledTask -TaskName $TaskName -ErrorAction Stop
 $actions=@($incumbent.Actions)
 if($actions.Count -ne 1 -or $actions[0].Execute -ine 'wscript.exe' -or
    $actions[0].Arguments -cne ('"'+$ExpectedR7Wrapper+'"') -or
    @($incumbent.Triggers).Count -ne 2){throw 'INCUMBENT_GUARDIAN_TASK_IDENTITY_CHANGED'}
 $priorStatus=Get-Content -LiteralPath $ExpectedR7Status -Raw|ConvertFrom-Json
 if($priorStatus.pid -ne 59440 -or $priorStatus.bar_visible -ne $true){throw 'INCUMBENT_R7_NOT_QUALIFIED'}
 $age=([DateTimeOffset]::UtcNow-[DateTimeOffset]::Parse($priorStatus.observed_at)).TotalSeconds
 if($age -lt -15 -or $age -gt 100){throw 'INCUMBENT_R7_STATUS_STALE'}
 $snapshotBefore=Export-ScheduledTask -TaskName $TaskName -ErrorAction Stop
 $beforeHash=[Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([Text.Encoding]::UTF8.GetBytes($snapshotBefore))).ToLowerInvariant()
 $record['pre_task_snapshot_SHA256_UTF8']=$beforeHash
 $svc=New-Object -ComObject 'Schedule.Service'
 $svc.Connect()
 $folder=$svc.GetFolder('\')
 $name='CoCiviumRollbackSandbox_'+[guid]::NewGuid().ToString('N')
 $record.isolated_task_name=$name
 AssertNoTask $folder $name
 $record.steps+=@('PRECONDITIONS_PINNED','UNIQUE_SANDBOX_NAME_FREE')
 if($InspectOnly){
   $record.state='PASS_DISPOSABLE_TASK_PREFLIGHT_NO_EFFECT'
 }else{
   $a=$svc.NewTask(0)
   $a.RegistrationInfo.Description='CoCivium isolated rollback rehearsal; disabled, no triggers, harmless no-op action'
   $a.Principal.UserId='Owner'
   $a.Principal.LogonType=3
   $a.Settings.Enabled=$false
   $a.Settings.Hidden=$false
   $a.Settings.AllowDemandStart=$false
   $a.Settings.StartWhenAvailable=$false
   $act=$a.Actions.Create(0)
   $act.Path='C:\Windows\System32\cmd.exe'
   $act.Arguments='/c exit 0'
   $initial=$folder.RegisterTaskDefinition($name,$a,2,$null,$null,3,$null)
   $shadowCreated=$true
   $record.isolated_task_created=$true
   $record.steps+=@('SANDBOX_CREATED_DISABLED_NO_TRIGGERS')
   if($initial.Enabled){throw 'SANDBOX_TASK_NOT_DISABLED'}
   $baseline=$folder.GetTask($name).Definition.XmlText
   # Re-read the exact R7 task XML into an in-memory BSTR, then strip its
   # byte-encoding declaration.  The sandbox action is replaced with no-op.
   $xml=[IO.File]::ReadAllText($Normalized,[Text.UTF8Encoding]::new($false))
   $end=$xml.IndexOf('?>')
   if($end -le 0 -or $end -gt 200){throw 'INVALID_NORMALIZED_XML_DECLARATION'}
   $xml=$xml.Substring($end+2)
   $b=$svc.NewTask(0);$b.XmlText=$xml
   if($b.Triggers.Count -ne 2 -or $b.Actions.Count -ne 1){throw 'CANDIDATE_XML_STRUCTURE_CHANGED'}
   $b.Settings.Enabled=$false
   $b.Settings.AllowDemandStart=$false
   $b.Settings.Hidden=$false
   $b.Principal.UserId='Owner'
   $b.Principal.LogonType=3
   $b.Actions.Item(1).Path='C:\Windows\System32\cmd.exe'
   $b.Actions.Item(1).Arguments='/c exit 0'
   [void]$folder.RegisterTaskDefinition($name,$b,4,$null,$null,3,$null)
   $mid=$folder.GetTask($name)
   if($mid.Enabled -or $mid.Definition.Triggers.Count -ne 2 -or
      $mid.Definition.Actions.Item(1).Path -ine 'C:\Windows\System32\cmd.exe'){throw 'SANDBOX_UPDATE_NOT_READ_BACK'}
   $record.replacement_from_normalized_XML_accepted=$true
   $record.steps+=@('SANDBOX_UPDATED_FROM_SOURCE_XML_DISABLED_NOOP_ONLY')
   $restore=$svc.NewTask(0);$restore.XmlText=$baseline;$restore.Settings.Enabled=$false
   [void]$folder.RegisterTaskDefinition($name,$restore,4,$null,$null,3,$null)
   $after=$folder.GetTask($name)
   if($after.Enabled -or $after.Definition.Triggers.Count -ne 0 -or
      $after.Definition.Actions.Count -ne 1 -or
      $after.Definition.Actions.Item(1).Path -ine 'C:\Windows\System32\cmd.exe'){
     throw 'SANDBOX_ROLLBACK_TO_BASELINE_FAILED'
   }
   $record.reversed_to_sandbox_baseline=$true
   $record.steps+=@('SANDBOX_ROLLBACK_TO_DISABLED_BASELINE')
 }
}catch{
 $record.error=$_.Exception.Message
 if($record.state -eq 'HOLD_NOT_ATTEMPTED'){$record.state='HOLD_SANDBOX_REHEARSAL'}
}
finally{
 if($shadowCreated -and $null -ne $folder -and $null -ne $name){
   try{
     $folder.DeleteTask($name,0)
     AssertNoTask $folder $name
     $record.isolated_task_deleted=$true
     $record.steps+=@('SANDBOX_DELETED_CONFIRMED')
   }catch{
     $record.isolated_task_deleted=$false
     $record['cleanup_error']=$_.Exception.Message
     $record.state='HOLD_SANDBOX_CLEANUP_FAILED'
   }
 }
 try{
   $incumbent2=Get-ScheduledTask -TaskName $TaskName -ErrorAction Stop
   $afterXml=Export-ScheduledTask -TaskName $TaskName -ErrorAction Stop
   $afterHash=[Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([Text.Encoding]::UTF8.GetBytes($afterXml))).ToLowerInvariant()
   $record['post_task_snapshot_SHA256_UTF8']=$afterHash
   $record.incumbent_guardian_unchanged=($snapshotBefore -ceq $afterXml -and
     @($incumbent2.Actions).Count -eq 1 -and
     $incumbent2.Actions[0].Arguments -ceq ('"'+$ExpectedR7Wrapper+'"'))
   $nowR7=Get-Content -LiteralPath $ExpectedR7Status -Raw | ConvertFrom-Json
   $record.incumbent_R7_unchanged=($nowR7.pid -eq 59440 -and $nowR7.bar_visible -eq $true)
 }catch{
   $record['after_check_error']=$_.Exception.Message
 }
 if($record.state -ne 'HOLD_SANDBOX_CLEANUP_FAILED'){
   if($InspectOnly){
     if($record.state -eq 'PASS_DISPOSABLE_TASK_PREFLIGHT_NO_EFFECT' -and
       $record.incumbent_guardian_unchanged -and $record.incumbent_R7_unchanged){
       $record.state='PASS_DISPOSABLE_TASK_PREFLIGHT_NO_EFFECT'
     }else{$record.state='HOLD_DISPOSABLE_TASK_PREFLIGHT'}
   }elseif($record.isolated_task_created -and $record.replacement_from_normalized_XML_accepted -and
      $record.reversed_to_sandbox_baseline -and $record.isolated_task_deleted -and
      $record.incumbent_guardian_unchanged -and $record.incumbent_R7_unchanged){
      $record.state='PASS_ISOLATED_DISABLED_TASK_UPDATE_ROLLBACK_AND_CLEANUP'
   }else{$record.state='HOLD_DISPOSABLE_TASK_REHEARSAL'}
 }
 $record.observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 $data=[Text.Encoding]::UTF8.GetBytes(($record|ConvertTo-Json -Depth 8)+[Environment]::NewLine)
 $out=Join-Path $Root ('DISPOSABLE_REHEARSAL_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffffffZ')+'.json')
 $file=[IO.File]::Open($out,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
 try{$file.Write($data,0,$data.Length);$file.Flush($true)}finally{$file.Dispose()}
 [pscustomobject]@{state=$record.state;error=$record.error;created=$record.isolated_task_created;
   replacement=$record.replacement_from_normalized_XML_accepted;reverted=$record.reversed_to_sandbox_baseline;
   deleted=$record.isolated_task_deleted;guardian_unchanged=$record.incumbent_guardian_unchanged;
   R7_unchanged=$record.incumbent_R7_unchanged;receipt=$out}|ConvertTo-Json -Compress
}
if($record.state -notlike 'PASS_*'){exit 2}
