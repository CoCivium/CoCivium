$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$Root=$PSScriptRoot
$Norm=Join-Path $Root 'GuardianTaskRestoreUtf8_20261130T164102575206Z.xml'
$Pins=[ordered]@{
 normalized_sha256='06cad508f350eb3fba3659d5faecaaf5d7c4e709ab25c38d5a6a7aed3c0d954b'
 original_sha256='86a20f809b1f3b3f1638283bdf7e2790f19de003b2811fa1f60b113573981a5e'
}
function Get-ExactDigest($p){
  [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([IO.File]::ReadAllBytes($p))).ToLowerInvariant()
}
$checks=[ordered]@{}
$checks.normalized_source_pin=((Get-ExactDigest $Norm) -ceq $Pins.normalized_sha256)
[xml]$normalized=Get-Content -LiteralPath $Norm -Raw -Encoding utf8
$checks.xml_parser_valid=($normalized.DocumentElement.LocalName -eq 'Task')
$record=[ordered]@{
 schema='CoCivium.CoGuardian.R9LeaseRollback.NativeInMemoryXMLQualification.R2'
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 state='HOLD_NATIVE_TASK_XML_IMPORT'
 checks=$checks
 registered_task='NONE'
 task_scheduler_task_mutation=$false
 no_task_registration_api_called=$true
 COM_method='Schedule.Service.NewTask(0) then taskDefinition.XmlText assignment only'
 no_scheduled_task_created=$true
 live_Guardian_task_unchanged='MUST_RECHECK'
 direct_native_restore='NOT_EXECUTED'
 external_sends=0
 error=$null
 nonclaims=@('IN_MEMORY_XML_PARSE_NE_LIVE_TASK_RESTORE',
 'LOCAL_IS_NOT_LANDED','VALIDATION_IS_NOT_ACCEPTANCE',
 'NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF',
 'NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE',
 'HASHING_IS_NOT_SEMANTIC_INGESTION','DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY')
}
try{
 if(-not $checks.normalized_source_pin){throw 'RESTORE_XML_HASH_DRIFT'}
 $svc=New-Object -ComObject 'Schedule.Service'
 $svc.Connect()
 $definition=$svc.NewTask(0)
 if($null -eq $definition){throw 'TASK_DEFINITION_NOT_CREATED'}
 $txt=[IO.File]::ReadAllText($Norm,[Text.UTF8Encoding]::new($false))
 if($txt.StartsWith('<?xml')){
    $pos=$txt.IndexOf('?>')
    if($pos -lt 0 -or $pos -gt 200){throw 'INVALID_XML_DECLARATION'}
    $txt=$txt.Substring($pos+2) # COM takes Unicode BSTR; omit byte-encoding declaration in-memory only
 }

 $definition.XmlText=$txt
 $checks.windows_in_memory_task_XML_accepted=($null -ne $definition.XmlText)
 $checks.exact_one_action=([int]$definition.Actions.Count -eq 1)
 $checks.exact_two_triggers=([int]$definition.Triggers.Count -eq 2)
 $checks.action_type_exec=([int]$definition.Actions.Item(1).Type -eq 0)
 $checks.action_pinned_existing_guardian=([string]$definition.Actions.Item(1).Path -ieq 'wscript.exe' -and
      [string]$definition.Actions.Item(1).Arguments -match 'CoGuardianPlusR7_R6.vbs')
 $checks.same_interactive_owner=([string]$definition.Principal.UserId -eq 'Owner')
 [xml]$roundtrip=$definition.XmlText
 foreach($section in @('Principals','Settings','TimeTrigger','LogonTrigger','Actions')){
   $a=$normalized.SelectSingleNode("//*[local-name()='"+$section+"']")
   $b=$roundtrip.SelectSingleNode("//*[local-name()='"+$section+"']")
   $checks["roundtrip_"+$section]=($null -ne $a -and $null -ne $b)
 }
 if(@($checks.Values|Where-Object{$_ -ne $true}).Count -eq 0){
   $record.state='PASS_WINDOWS_IN_MEMORY_TASK_XML_PARSE_ONLY'
 }else{$record.state='HOLD_NATIVE_TASK_XML_ROUNDTRIP'}
}catch{
 $record.error=$_.Exception.Message
}
$record.checks=$checks
$record.passed=@($checks.Values|Where-Object{$_ -eq $true}).Count
$record.total=$checks.Count
$r=[Text.Encoding]::UTF8.GetBytes(($record|ConvertTo-Json -Depth 9)+[Environment]::NewLine)
$out=Join-Path $Root ('NATIVE_INMEM_XML_QA_R2_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffffffZ')+'.json')
$f=[IO.File]::Open($out,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try{$f.Write($r,0,$r.Length);$f.Flush($true)}finally{$f.Dispose()}
[pscustomobject]@{state=$record.state;passed=$record.passed;total=$record.total;error=$record.error;
 receipt=$out;scheduled_task_changes=0}|ConvertTo-Json -Compress
if($record.state -ne 'PASS_WINDOWS_IN_MEMORY_TASK_XML_PARSE_ONLY'){exit 2}
