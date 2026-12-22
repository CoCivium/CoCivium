param([switch]$DryRun)
$ErrorActionPreference='Stop'
$oldRoot='D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_ObserveR6_R4'
$root=$PSScriptRoot
$oldStart=Join-Path $oldRoot 'Start-CoDesktopR5_R6.ps1'
$oldStop=Join-Path $oldRoot 'Stop-CoDesktopR5_R6.ps1'
$newStart=Join-Path $root 'Start-CoDesktopR5_R7.ps1'
$newStop=Join-Path $root 'Stop-CoDesktopR5_R7.ps1'
$nativeUIA=Join-Path $root 'Test-R5LiveObserveR7_R1.ps1'
$oldStatus=Join-Path $oldRoot 'renderer_status.json'
$newStatus=Join-Path $root 'renderer_status.json'
$pwsh='C:\Program Files\PowerShell\7\pwsh.exe'
# Generated exact pins in source predecessor are rechecked; not inferred from filenames.
$expected=@{
 'oldStart'='024a7c7249f66acec7bc31b78f706443552d4d15424d7e64462ebaed4dec21dd'
 'oldModule'='4ce25aa75c9a34fe4c209625d7504e329f809bc23c1b04c0d1345b9d36a16bf5'
 'oldStop'='447e58091115eea0626c5a6d2934ce1d5566e71fc07dbd81326010f404f5a1e4'
 'newStart'='f0a36b87eb129dca05790412b1272399d4c16cad5a0a796844f4d9c78be99e23'
 'newModule'='4ce25aa75c9a34fe4c209625d7504e329f809bc23c1b04c0d1345b9d36a16bf5'
 'newStop'='9ccd59472527731b56134cc35c7ac904bb35db4ad7a922996f797da482cf124c'
 'helper'='71f266997be9c1dbea89e4f90b2ff8950334e4ce06f2e98051c54635b79a73f9'
 'nativeUIA'='c9a4c37c7abf9f39a7c1c8afc680565445d1a4d66aa974ba5def591c97095db1'
}
$paths=@{
 'oldStart'=$oldStart
 'oldModule'=(Join-Path $oldRoot 'CoBarWorkPadR6.ps1')
 'oldStop'=$oldStop
 'newStart'=$newStart
 'newModule'=(Join-Path $root 'CoBarWorkPadR7.ps1')
 'newStop'=$newStop
 'helper'=(Join-Path $root 'CoAutoObserveR7.ps1')
 'nativeUIA'=$nativeUIA
}
function Get-Digest([string]$path){
 if(-not [IO.File]::Exists($path)){throw 'MISSING_FILE'}
 return [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([IO.File]::ReadAllBytes($path))).ToLowerInvariant()
}
function Assert-SourcePins {
 foreach($key in $expected.Keys) {
  if((Get-Digest $paths[$key]) -cne $expected[$key]){throw ('SOURCE_DRIFT_'+$key)}
 }
}
function ProcessOwned([int]$procId,[string]$starter){
 $p=Get-CimInstance Win32_Process -Filter ('ProcessId='+$procId)
 return ($null -ne $p -and $p.CommandLine.Contains($starter))
}
function WaitExited([int]$procId,[int]$sec){
 for($i=0;$i -lt $sec*5;$i++){
  if(-not (Get-Process -Id $procId -ErrorAction SilentlyContinue)){return $true}
  Start-Sleep -Milliseconds 200
 }
 return $false
}
function Get-FreshHost([string]$path,[int]$procId,[string]$starter,[int]$sec){
 for($i=0;$i -lt $sec*5;$i++){
  if(-not (ProcessOwned $procId $starter)){throw 'HOST_NOT_RUNNING'}
  if(Test-Path -LiteralPath $path) {
   try {
    $s=Get-Content -LiteralPath $path -Raw|ConvertFrom-Json
    $age=([DateTimeOffset]::UtcNow-[DateTimeOffset]::Parse([string]$s.observed_at)).TotalSeconds
    if($s.schema -eq 'CoCivium.CoDesktop.RendererObservation.v1' -and $s.pid -eq $procId -and
       $s.bar_visible -eq $true -and $s.orb_visible -eq $true -and
       $s.appbar_registered -eq $true -and $s.receiver_ack -eq 'NOT_ESTABLISHED' -and
       $age -ge -30 -and $age -lt 65){return $s}
   } catch {}
  }
  Start-Sleep -Milliseconds 200
 }
 throw 'NO_FRESH_HOST'
}
function Invoke-HostStart([string]$path,[bool]$showBrief){
 $args=@('-NoProfile','-STA','-WindowStyle','Hidden','-File',$path)
 if($showBrief){$args+='-ShowBrief'}
 return Start-Process -FilePath $pwsh -ArgumentList $args -PassThru -WindowStyle Hidden
}
function Invoke-StopHelper([string]$path){
 $p=Start-Process -FilePath $pwsh -ArgumentList @('-NoProfile','-STA','-File',$path) -PassThru -WindowStyle Hidden
 if(-not $p.WaitForExit(18000)){throw 'STOP_HELPER_TIMEOUT'}
 if($p.ExitCode -ne 0){throw ('STOP_HELPER_EXIT_'+$p.ExitCode)}
}
function Get-NewAutoReceipt([int]$procId,[int]$sec){
 for($i=0;$i -lt $sec*5;$i++){
  $s=Get-FreshHost $newStatus $procId $newStart 1
  if($s.coobserve_r6_state -eq 'PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER' -and
     $s.coobserve_r6_ack_sha256 -and $s.coobserve_r6_human_input -eq 0 -and
     $s.coobserve_r6_new_schedulers -eq 0) {
    $ackPath=Join-Path $root ('r5_r6_receiver_ack_'+[string]$procId+'.json')
    if(-not [IO.File]::Exists($ackPath)){throw 'AUTO_ACK_FILE_MISSING'}
    $hash=Get-Digest $ackPath
    if($hash -ne $s.coobserve_r6_ack_sha256){throw 'AUTO_ACK_STATUS_HASH_MISMATCH'}
    $ack=Get-Content -LiteralPath $ackPath -Raw|ConvertFrom-Json
    if($ack.receiver_pid -ne $procId -or $ack.work_id -ne 'CoObserve.IsolatedReceiver.20261130.R6' -or
       $ack.source_ack_sha256 -ne '84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a' -or
       $ack.local_pickup_state -ne 'R5_NATIVE_WORKPAD_EXACT_SOURCE_READPROOF'){throw 'AUTO_ACK_IDENTITY'}
    return [pscustomobject]@{status=$s;ack_sha256=$hash;ack_path=$ackPath;ack_time=$ack.observed_utc}
  }
  Start-Sleep -Milliseconds 200
 }
 throw 'NO_AUTOMATIC_R6_PICKUP_WITHIN_BUDGET'
}
Assert-SourcePins
$oldObservation=Get-Content -LiteralPath $oldStatus -Raw | ConvertFrom-Json
$oldPID=[int]$oldObservation.pid
if(-not (ProcessOwned $oldPID $oldStart)){throw 'OLD_OWNER_PROCESS_CHANGED'}
$oldFresh=Get-FreshHost $oldStatus $oldPID $oldStart 2
if($oldPID -ne 54816){throw 'NOT_PINNED_PREDECESSOR_PID'}
$oldBrief=($oldFresh.brief_visible -eq $true)
if($DryRun){
 [pscustomobject]@{state='PASS_R7_EXACT_OWNER_PREFLIGHT_NO_EFFECT';
 old_pid=$oldPID;old_start_sha256=$expected.oldStart;
 new_start_sha256=$expected.newStart;new_helper_sha256=$expected.helper;
 source_count=$expected.Keys.Count;
 bar_visible=$oldFresh.bar_visible;brief_visible=$oldBrief;new_schedulers=0;
 external_sends=0;live_mutations=0}|ConvertTo-Json -Compress
 exit 0
}
$lock=Join-Path $root 'cutover_active.lock'
$stream=[IO.File]::Open($lock,[IO.FileMode]::CreateNew,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None)
$oldStopped=$false;$newPID=0;$state='HOLD_R7_AUTO_WAKE_CUTOVER'
$rollback='NOT_NEEDED';$reason=$null;$tickCount=0;$initialCheck=$null;$secondCheck=$null
$started=[DateTimeOffset]::UtcNow
try {
 Assert-SourcePins
 [void](Get-FreshHost $oldStatus $oldPID $oldStart 2)
 Invoke-StopHelper $oldStop
 if(-not (WaitExited $oldPID 25)){throw 'ORIGINAL_R6_DID_NOT_EXIT'}
 $oldStopped=$true
 $exit=Get-Content -LiteralPath (Join-Path $oldRoot 'last_exit.json') -Raw|ConvertFrom-Json
 if($exit.pid -ne $oldPID -or $exit.state -ne 'STOPPED'){throw 'OLD_HOST_EXIT_NOT_ACKED'}
 $new=Invoke-HostStart $newStart $oldBrief
 $newPID=[int]$new.Id
 [void](Get-FreshHost $newStatus $newPID $newStart 30)
 # Auto-receive must precede UIAutomation and any user input.
 $first=Get-NewAutoReceipt $newPID 20
 $initialCheck=[string]$first.status.coobserve_r6_check_utc
 $firstAckTime=[string]$first.ack_time
 if([DateTimeOffset]::Parse($firstAckTime) -gt [DateTimeOffset]::UtcNow.AddSeconds(5)){throw 'AUTO_ACK_FROM_FUTURE'}
 $tickCount=1
 for($i=0;$i -lt 125;$i++){
  Start-Sleep -Milliseconds 200
  $fresh=Get-FreshHost $newStatus $newPID $newStart 1
  if($fresh.coobserve_r6_state -ne 'PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER'){throw 'AUTO_WAKE_NO_LONGER_PASS'}
  if($fresh.coobserve_r6_ack_sha256 -ne $first.ack_sha256){throw 'RECEIVER_ACK_MUTATED_ON_TIMER'}
  $ts=[string]$fresh.coobserve_r6_check_utc
  if($ts -ne $initialCheck -and
    ([DateTimeOffset]::Parse($ts)-[DateTimeOffset]::Parse($initialCheck)).TotalSeconds -ge 10){
    $secondCheck=$ts;$tickCount=2;break
  }
 }
 if($tickCount -ne 2){throw 'SECOND_AUTOMATIC_TICK_NOT_OBSERVED'}
 # Native UIA after proving two autonomous timer observations, not before.
 $stdout=Join-Path $root 'live_r5_r7_uia_stdout.txt'
 $stderr=Join-Path $root 'live_r5_r7_uia_stderr.txt'
 $uia=Start-Process -FilePath $pwsh -ArgumentList @('-NoProfile','-STA','-File',$nativeUIA,'-ExpectedPid',([string]$newPID)) -PassThru -WindowStyle Hidden -RedirectStandardOutput $stdout -RedirectStandardError $stderr
 if(-not $uia.WaitForExit(28000)){throw 'UIA_TIMEOUT'}
 if($uia.ExitCode -ne 0){throw ('UIA_EXIT_'+$uia.ExitCode)}
 $u=Get-Content -LiteralPath (Join-Path $root 'live_r5_r7_uia_receipt_r1.json') -Raw|ConvertFrom-Json
 if($u.pid -ne $newPID -or $u.state -ne 'PASS_CANDIDATE_NATIVE_R5_UIA' -or $u.passed -ne $u.total -or $u.total -ne 13){throw 'UIA_RECEIPT_FAILED'}
 [void](Get-NewAutoReceipt $newPID 4)
 $state='PASS_LIVE_R7_TWO_MACHINE_TIMER_TICKS_AND_AUTO_R6_ACK'
} catch {
 $reason=$_.Exception.Message
 if($newPID -gt 0 -and (ProcessOwned $newPID $newStart)){
  try{Invoke-StopHelper $newStop;[void](WaitExited $newPID 15)}catch{}
  if(ProcessOwned $newPID $newStart){
   try {Stop-Process -Id $newPID -Force -ErrorAction Stop} catch {}
   [void](WaitExited $newPID 10)
  }
 }
 if($oldStopped){
  try{
   $prior=Invoke-HostStart $oldStart $oldBrief
   [void](Get-FreshHost $oldStatus ([int]$prior.Id) $oldStart 35)
   $rollback='PRIOR_R6_RESTORED_AND_OBSERVED'
  }catch{$rollback='HOLD_RESTORE_FAILED_'+$_.Exception.Message}
 }else{$rollback='ORIGINAL_R6_NOT_STOPPED'}
} finally {
 $stream.Dispose()
 if(Test-Path -LiteralPath $lock){Remove-Item -LiteralPath $lock -ErrorAction SilentlyContinue}
}
$receipt=[ordered]@{
 schema='CoCivium.CoBarR5.AutoObserveR7.OneOwnerCutover.R0'
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 state=$state;old_pid=$oldPID;new_pid=$newPID
 auto_wake_tick_count=$tickCount
 first_auto_check_utc=$initialCheck;second_auto_check_utc=$secondCheck
 auto_pickup_before_UIA=($tickCount -eq 2 -and $state -eq 'PASS_LIVE_R7_TWO_MACHINE_TIMER_TICKS_AND_AUTO_R6_ACK')
 rollback_state=$rollback;error=$reason
 source_pins=$expected
 new_schedulers=0;external_sends=0;autostart_changed=$false
 historical_r6_source_only=$true
 CoTime_receiver_ack='NOT_ESTABLISHED'
 user_acceptance=$false
 cross_vendor_session_exchange=$false
 duration_seconds=([int]([DateTimeOffset]::UtcNow-$started).TotalSeconds)
 nonclaims=@('R7_TIMER_WAKE_NE_REBOOT_RECOVERY','R7_HISTORICAL_R6_NE_LIVE_WORK_CURRENTNESS',
 'R7_LOCAL_ACK_NE_CROSS_VENDOR_AUTONOMY','NATIVE_UIA_NE_HUMAN_UX_ACCEPTANCE',
 'NO_COEX_CANON_PUBLIC_RELEASE')
}
$path=Join-Path $root ('r7_cutover_receipt_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')+'.json')
$raw=[Text.Encoding]::UTF8.GetBytes(($receipt|ConvertTo-Json -Depth 9)+[Environment]::NewLine)
$fh=[IO.File]::Open($path,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try{$fh.Write($raw,0,$raw.Length);$fh.Flush($true)}finally{$fh.Dispose()}
$receipt|ConvertTo-Json -Depth 9
if($state -ne 'PASS_LIVE_R7_TWO_MACHINE_TIMER_TICKS_AND_AUTO_R6_ACK'){exit 2}
