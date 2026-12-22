param([ValidateSet('Inspect','Act')][string]$Mode='Inspect')
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$Root=$PSScriptRoot
$R7='D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7'
$Start=Join-Path $R7 'Start-CoDesktopR5_R7.ps1'
$Module=Join-Path $R7 'CoBarWorkPadR7.ps1'
$Helper=Join-Path $R7 'CoAutoObserveR7.ps1'
$Status=Join-Path $R7 'renderer_status.json'
$Exit=Join-Path $R7 'last_exit.json'
$Upstream='D:\CoCivium\CoFarm\CoObserve_IsolatedReceiver_20261130_R6\RECEIVER_ACK_R6.json'
$Pins=@{
 Start='f0a36b87eb129dca05790412b1272399d4c16cad5a0a796844f4d9c78be99e23'
 Module='4ce25aa75c9a34fe4c209625d7504e329f809bc23c1b04c0d1345b9d36a16bf5'
 Helper='71f266997be9c1dbea89e4f90b2ff8950334e4ce06f2e98051c54635b79a73f9'
 Upstream='84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a'
}
$Sources=@{Start=$Start;Module=$Module;Helper=$Helper;Upstream=$Upstream}
$Pwsh='C:\Program Files\PowerShell\7\pwsh.exe'
$Lock=Join-Path $Root 'recovery_election.lock'
$Events=Join-Path $Root 'events'
function Hash([string]$p){
 if(-not [IO.File]::Exists($p)){throw 'MISSING_SOURCE'}
 [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([IO.File]::ReadAllBytes($p))).ToLowerInvariant()
}
function SourcePinsPass{
 foreach($k in $Pins.Keys){if((Hash $Sources[$k]) -cne $Pins[$k]){throw ('SOURCE_PIN_DRIFT_'+$k)}}
}
function IsExactOwner([int]$procid,[string]$path){
 $p=Get-CimInstance Win32_Process -Filter ('ProcessId='+$procid) -ErrorAction Stop
 return ($null -ne $p -and $p.Name -ieq 'pwsh.exe' -and $p.CommandLine -like ('*'+$path+'*'))
}
function Get-BarProcesses {
 @(
 Get-CimInstance Win32_Process -Filter "Name='pwsh.exe'" -ErrorAction Stop |
  Where-Object {$_.CommandLine -and $_.CommandLine -match '(?i)Start-CoDesktopR5_R[0-9]+\.ps1'} |
  Select-Object ProcessId,CommandLine,SessionId
 )
}
function Get-State([string]$path) {
 if(-not [IO.File]::Exists($path)){return $null}
 try{return Get-Content -LiteralPath $path -Raw -ErrorAction Stop|ConvertFrom-Json}catch{return $null}
}
function Decision([object]$inputState,[object[]]$barProcs,[object]$exitState,[DateTimeOffset]$now) {
 if($barProcs.Count -gt 1){return 'HOLD_MULTIPLE_NATIVE_BAR_PROCESSES'}
 if($barProcs.Count -eq 1){
   if(-not ($barProcs[0].CommandLine -like ('*'+$Start+'*'))){return 'HOLD_OTHER_COBAR_VERSION_RUNNING'}
   if($null -eq $inputState){return 'HOLD_RUNNING_PROCESS_STATUS_MISSING'}
   if([int]$inputState.pid -ne [int]$barProcs[0].ProcessId){return 'HOLD_RUNNING_PROCESS_STATUS_PID_MISMATCH'}
   try{$age=($now-[DateTimeOffset]::Parse([string]$inputState.observed_at)).TotalSeconds}
   catch{return 'HOLD_RUNNING_PROCESS_BAD_TIMESTAMP'}
   if($age -lt -30 -or $age -gt 150){return 'HOLD_RUNNING_PROCESS_STATUS_STALE'}
   if($inputState.schema -ne 'CoCivium.CoDesktop.RendererObservation.v1' -or
       $inputState.bar_visible -ne $true -or $inputState.orb_visible -ne $true -or
       $inputState.appbar_registered -ne $true){return 'HOLD_RUNNING_PROCESS_NATIVE_HEALTH_NOT_VERIFIED'}
   if($inputState.coobserve_r6_state -ne 'PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER' -or
       $inputState.receiver_ack -ne 'NOT_ESTABLISHED'){return 'HOLD_RUNNING_PROCESS_ACK_BOUNDARY'}
   return 'NOOP_HEALTHY_ELECTED_R7'
 }
 if($null -eq $inputState){return 'HOLD_NO_PREDECESSOR_STATUS'}
 if($inputState.schema -ne 'CoCivium.CoDesktop.RendererObservation.v1'){return 'HOLD_BAD_PREDECESSOR_SCHEMA'}
 if([int]$inputState.pid -le 0){return 'HOLD_NO_PREDECESSOR_PID'}
 if($null -ne $exitState -and $exitState.schema -eq 'CoCivium.CoDesktop.RendererExit.v1' -and
   $exitState.state -eq 'STOPPED' -and [int]$exitState.pid -eq [int]$inputState.pid){
   return 'HOLD_INTENTIONAL_OR_CLEAN_EXIT'
 }
 try {$age=($now-[DateTimeOffset]::Parse([string]$inputState.observed_at)).TotalSeconds}
 catch{return 'HOLD_BAD_PREDECESSOR_TIMESTAMP'}
 if($age -lt -30 -or $age -gt 600){return 'HOLD_STALE_OR_FUTURE_PREDECESSOR'}
 if($inputState.receiver_ack -ne 'NOT_ESTABLISHED' -or
     $inputState.coobserve_r6_state -ne 'PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER'){
   return 'HOLD_UNKNOWN_PREDECESSOR_SEMANTIC_STATE'
 }
 if($inputState.bar_visible -ne $true -or $inputState.orb_visible -ne $true -or
    $inputState.appbar_registered -ne $true){return 'HOLD_PREDECESSOR_UI_NOT_KNOWN'}
 return 'ELIGIBLE_UNEXPECTED_R7_EXIT'
}

# Distinct logon/post-reboot eligibility: only use the OS boot epoch when
# the last exact R7 observation belongs to a previous Windows boot.
# This branch never reinterprets an intentional native exit as a crash.
function DecisionPostBoot([object]$prior,[object[]]$barProcs,[object]$exitState,
                          [DateTimeOffset]$now,[DateTimeOffset]$bootUtc,
                          [string]$exactR7Root,[string]$upstreamHash) {
 if($barProcs.Count -ne 0){return 'NOT_POSTBOOT_OWNER_PRESENT'}
 if($null -eq $prior){return 'HOLD_BOOT_NO_PREDECESSOR_STATUS'}
 if($prior.schema -ne 'CoCivium.CoDesktop.RendererObservation.v1' -or [int]$prior.pid -le 0){
   return 'HOLD_BOOT_BAD_PREDECESSOR_IDENTITY'
 }
 try {$priorTime=[DateTimeOffset]::Parse([string]$prior.observed_at)}
 catch {return 'HOLD_BOOT_PREDECESSOR_TIME_UNREADABLE'}
 if($bootUtc -gt $now.AddSeconds(15) -or $bootUtc -lt $now.AddDays(-60)){
   return 'HOLD_BOOT_TIME_UNTRUSTWORTHY'
 }
 if($priorTime -gt $now.AddSeconds(15) -or $priorTime -lt $now.AddDays(-60)){
   return 'HOLD_BOOT_PREDECESSOR_TIME_UNTRUSTWORTHY'
 }
 if($bootUtc -le $priorTime.AddSeconds(1)){return 'NOT_POSTBOOT_PREVIOUS_OBSERVATION_THIS_BOOT'}
 if($null -ne $exitState -and $exitState.schema -eq 'CoCivium.CoDesktop.RendererExit.v1' -and
    $exitState.state -eq 'STOPPED' -and [int]$exitState.pid -eq [int]$prior.pid){
   return 'HOLD_BOOT_INTENTIONAL_OR_CLEAN_PREDECESSOR_EXIT'
 }
 if($prior.bar_visible -ne $true -or $prior.orb_visible -ne $true -or
    $prior.appbar_registered -ne $true -or
    $prior.coobserve_r6_state -ne 'PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER' -or
    $prior.receiver_ack -ne 'NOT_ESTABLISHED'){
   return 'HOLD_BOOT_PREDECESSOR_NOT_QUALIFIED'
 }
 $p=Join-Path $exactR7Root ('r5_r6_receiver_ack_'+[string]$prior.pid+'.json')
 if(-not [IO.File]::Exists($p)){return 'HOLD_BOOT_PREDECESSOR_RECEIPT_MISSING'}
 try{
   $ack=Get-Content -LiteralPath $p -Raw | ConvertFrom-Json
   $ackHash=Hash $p
   if($ack.receiver_pid -ne [int]$prior.pid -or
      $ack.work_id -ne 'CoObserve.IsolatedReceiver.20261130.R6' -or
      $ack.source_ack_sha256 -ne $upstreamHash -or
      $ack.local_pickup_state -ne 'R5_NATIVE_WORKPAD_EXACT_SOURCE_READPROOF' -or
      $prior.coobserve_r6_ack_sha256 -ne $ackHash){return 'HOLD_BOOT_PREDECESSOR_RECEIPT_DRIFT'}
 }catch{return 'HOLD_BOOT_PREDECESSOR_RECEIPT_UNREADABLE'}
 return 'ELIGIBLE_POSTBOOT_R7_OWNER_ELECTION'
}

function ScopedReceipt([System.Collections.Specialized.OrderedDictionary]$value){
 if(-not(Test-Path $Events)){[void][IO.Directory]::CreateDirectory($Events)}
 $p=Join-Path $Events ('event_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffffffZ')+'_'+[guid]::NewGuid().ToString('N')+'.json')
 $value['schema']='CoCivium.CoBarR7.GuardianRecoveryEvent.R0'
 $value['utc']=[DateTimeOffset]::UtcNow.ToString('o')
 $raw=[Text.Encoding]::UTF8.GetBytes(($value|ConvertTo-Json -Depth 9)+[Environment]::NewLine)
 $f=[IO.File]::Open($p,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
 try{$f.Write($raw,0,$raw.Length);$f.Flush($true)}finally{$f.Dispose()}
 return [pscustomobject]@{path=$p;sha256=[Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($raw)).ToLowerInvariant()}
}
$record=[ordered]@{mode=$Mode;state='HOLD_NOT_EXECUTED';decision=$null;original_pid=$null;
  launched_pid=$null;old_ack_sha256=$null;new_ack_sha256=$null;
  live_ack_verified=$false;new_scheduler=0;new_task=0;external_send=0;
  duplicate_owners=0;user_intent_override=$false;effect='NONE';error=$null;
  nonclaims=@('ONE_HOST_NE_CROSS_PROVIDER','NO_COLD_BOOT_PROOF','NO_CROSS_VENDOR_SESSION_ACCESS',
      'LOCAL_IS_NOT_LANDED','VALIDATION_IS_NOT_ACCEPTANCE','NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF',
      'NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE','HASHING_IS_NOT_SEMANTIC_INGESTION',
      'DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY')}
$f=$null
try {
 SourcePinsPass
 if(-not [IO.File]::Exists($Status)){throw 'NO_R7_STATUS'}
 $f=[IO.File]::Open($Lock,[IO.FileMode]::OpenOrCreate,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None)
 $previous=Get-State $Status
 $exitState=Get-State $Exit
 $bars=@(Get-BarProcesses)
 $decision=Decision -inputState $previous -barProcs $bars -exitState $exitState -now ([DateTimeOffset]::UtcNow)
 $bootUtc=[DateTimeOffset]::Parse((Get-CimInstance Win32_OperatingSystem -ErrorAction Stop).LastBootUpTime.ToUniversalTime().ToString('o'))
 $postBoot=DecisionPostBoot -prior $previous -barProcs $bars -exitState $exitState -now ([DateTimeOffset]::UtcNow) -bootUtc $bootUtc -exactR7Root $R7 -upstreamHash $Pins.Upstream
 $record['boot_utc']=$bootUtc.ToString('o')
 $record['postboot_decision']=$postBoot
 if($postBoot -eq 'ELIGIBLE_POSTBOOT_R7_OWNER_ELECTION'){
   $decision=$postBoot
 }
 $record.decision=$decision;$record.original_pid=$previous.pid
 $record.duplicate_owners=$bars.Count
 if($decision -eq 'NOOP_HEALTHY_ELECTED_R7'){
   $record.state='PASS_HEALTHY_NOOP'
 }elseif($decision -in @('ELIGIBLE_UNEXPECTED_R7_EXIT','ELIGIBLE_POSTBOOT_R7_OWNER_ELECTION')){
   if($Mode -eq 'Inspect'){
     $record.state='ELIGIBLE_SHADOW_ONLY'
   }else{
     $interactive=(Get-Process -Name explorer -ErrorAction SilentlyContinue |
       Where-Object {$_.SessionId -eq (Get-Process -Id $PID).SessionId} | Select-Object -First 1)
     if($null -eq $interactive){throw 'NO_INTERACTIVE_EXPLORER_SAME_SESSION'}
     if(Get-CimInstance Win32_Process -Filter ('ProcessId='+[int]$previous.pid) -ErrorAction Stop){
       throw 'PREVIOUS_PID_REUSED_OR_STILL_PRESENT'
     }
     if(@(Get-BarProcesses).Count -gt 0){throw 'NEW_NATIVE_BAR_OWNER_DURING_ELECTION'}
     # One elected start; never start a competing scheduler or alter existing tasks here.
     $child=Start-Process -FilePath $Pwsh -ArgumentList @('-NoProfile','-STA','-WindowStyle','Hidden',
       '-File',$Start) -PassThru -WindowStyle Hidden
     $record.launched_pid=[int]$child.Id
     $record.effect='ONE_NATIVE_COBAR_START'
     $qualified=$false
     for($i=0;$i -lt 150;$i++){
       Start-Sleep -Milliseconds 200
       if(-not (IsExactOwner ([int]$child.Id) $Start)){break}
       $cur=Get-State $Status
       if($null -eq $cur -or [int]$cur.pid -ne [int]$child.Id){continue}
       $ackpath=Join-Path $R7 ('r5_r6_receiver_ack_'+[string]$child.Id+'.json')
       if(-not(Test-Path $ackpath)){continue}
       $ack=Get-State $ackpath
       if($null -eq $ack){continue}
       if($ack.receiver_pid -ne [int]$child.Id -or
          $ack.source_ack_sha256 -ne $Pins.Upstream -or
          $ack.work_id -ne 'CoObserve.IsolatedReceiver.20261130.R6'){continue}
       $ah=Hash $ackpath
       if($cur.coobserve_r6_ack_sha256 -ne $ah -or
          $cur.coobserve_r6_state -ne 'PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER' -or
          $cur.bar_visible -ne $true -or $cur.orb_visible -ne $true -or
          $cur.appbar_registered -ne $true -or $cur.receiver_ack -ne 'NOT_ESTABLISHED'){continue}
       $record.new_ack_sha256=$ah;$qualified=$true;break
     }
     if(-not $qualified){
       if(IsExactOwner ([int]$child.Id) $Start){Stop-Process -Id $child.Id -Force -ErrorAction SilentlyContinue}
       throw 'LAUNCHED_R7_NOT_QUALIFIED_AND_STOPPED'
     }
     $record.live_ack_verified=$true
     $record.state=if($decision -eq 'ELIGIBLE_POSTBOOT_R7_OWNER_ELECTION'){'PASS_POSTBOOT_R7_PROCESS_REHYDRATED'}else{'PASS_UNEXPECTED_R7_PROCESS_RECOVERED'}
   }
 }else{
   $record.state=$decision
 }
}catch{
 $record.state='HOLD_ELECTION_FAILURE'
 $record.error=$_.Exception.Message
}finally{
 if($null -ne $f){$f.Dispose()}
}
# No-op events do not create more files every minute; unexpected recoveries and holds do.
if($record.state -notin @('PASS_HEALTHY_NOOP','ELIGIBLE_SHADOW_ONLY')){
 try {$receipt=ScopedReceipt $record;$record['receipt_path']=$receipt.path;$record['receipt_sha256']=$receipt.sha256}
 catch {$record.state='HOLD_RECEIPT_WRITE_FAILED';$record.error=$_.Exception.Message}
}
$record|ConvertTo-Json -Depth 6 -Compress
if($record.state -match '^HOLD_'){exit 2}else{exit 0}
