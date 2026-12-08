param([switch]$DryRun)
$ErrorActionPreference='Stop'
$root=$PSScriptRoot
$starter=Join-Path $root 'Start-CoDesktopR5_R7.ps1'
$stopper=Join-Path $root 'Stop-CoDesktopR5_R7.ps1'
$helper=Join-Path $root 'CoAutoObserveR7.ps1'
$module=Join-Path $root 'CoBarWorkPadR7.ps1'
$status=Join-Path $root 'renderer_status.json'
$pwsh='C:\Program Files\PowerShell\7\pwsh.exe'
$pins=@{
 starter='f0a36b87eb129dca05790412b1272399d4c16cad5a0a796844f4d9c78be99e23'
 stopper='9ccd59472527731b56134cc35c7ac904bb35db4ad7a922996f797da482cf124c'
 helper='71f266997be9c1dbea89e4f90b2ff8950334e4ce06f2e98051c54635b79a73f9'
 module='4ce25aa75c9a34fe4c209625d7504e329f809bc23c1b04c0d1345b9d36a16bf5'
}
$paths=@{starter=$starter;stopper=$stopper;helper=$helper;module=$module}
function Digest([string]$path){
 if(-not [IO.File]::Exists($path)){throw 'MISSING_FILE'}
 [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([IO.File]::ReadAllBytes($path))).ToLowerInvariant()
}
function Pins {
 foreach($key in $pins.Keys){if((Digest $paths[$key]) -ne $pins[$key]){throw ('SOURCE_DRIFT_'+$key)}}
}
function Owned([int]$who,[string]$scriptPath) {
 $p=Get-CimInstance Win32_Process -Filter ('ProcessId='+$who)
 return ($null -ne $p -and $p.CommandLine.Contains($scriptPath))
}
function WaitGone([int]$who,[int]$sec){
 for($i=0;$i -lt $sec*5;$i++){
  if(-not (Get-Process -Id $who -ErrorAction SilentlyContinue)){return $true}
  Start-Sleep -Milliseconds 200
 }
 return $false
}
function Check([int]$who,[int]$sec){
 for($i=0;$i -lt $sec*5;$i++){
  if(-not (Owned $who $starter)){throw 'PROCESS_NOT_OWNED'}
  if(Test-Path $status){
   try{
    $s=Get-Content -LiteralPath $status -Raw | ConvertFrom-Json
    if($s.pid -eq $who -and $s.bar_visible -eq $true -and $s.orb_visible -eq $true -and
      $s.appbar_registered -eq $true -and $s.receiver_ack -eq 'NOT_ESTABLISHED' -and
      $s.coobserve_r6_state -eq 'PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER' -and
      $s.coobserve_r6_human_input -eq 0 -and $s.coobserve_r6_new_schedulers -eq 0 -and
      $s.coobserve_r6_ack_sha256 -eq (Digest (Join-Path $root ('r5_r6_receiver_ack_'+[string]$who+'.json'))) -and
      ([DateTimeOffset]::UtcNow-[DateTimeOffset]::Parse([string]$s.observed_at)).TotalSeconds -lt 65){
       return $s
    }
   }catch{}
  }
  Start-Sleep -Milliseconds 200
 }
 throw 'NO_CURRENT_NATIVE_R7_AUTO_ACK'
}
function StartHost([bool]$show){
 $args=@('-NoProfile','-STA','-WindowStyle','Hidden','-File',$starter)
 if($show){$args+='-ShowBrief'}
 return Start-Process -FilePath $pwsh -ArgumentList $args -PassThru -WindowStyle Hidden
}
Pins
$before=Get-Content -LiteralPath $status -Raw|ConvertFrom-Json
$oldPid=[int]$before.pid
if($oldPid -ne 19004){throw 'RESTART_BASELINE_PID_CHANGED'}
$pre=Check $oldPid 3
$priorAck=Digest (Join-Path $root ('r5_r6_receiver_ack_'+[string]$oldPid+'.json'))
$show=($pre.brief_visible -eq $true)
if($DryRun){
 [pscustomobject]@{state='PASS_R7_RESTART_EXACT_PREFLIGHT_NO_EFFECT';old_pid=$oldPid;
   pins=$pins;old_ack_sha256=$priorAck;show_brief=$show;
   existing_scheduler_reused=$true;new_scheduler=0;live_effects=0}|ConvertTo-Json -Depth 5 -Compress
 exit 0
}
$lock=Join-Path $root 'r7_restart_active.lock'
$f=[IO.File]::Open($lock,[IO.FileMode]::CreateNew,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None)
$stopDone=$false;$newPid=0;$result='HOLD_R7_RESTART';$errorText=$null;$recovery='NOT_NEEDED'
$started=[DateTimeOffset]::UtcNow
$firstTime=$null;$secondTime=$null
try{
 Pins
 [void](Check $oldPid 2)
 $x=Start-Process -FilePath $pwsh -ArgumentList @('-NoProfile','-STA','-File',$stopper) -PassThru -WindowStyle Hidden
 if(-not $x.WaitForExit(20000) -or $x.ExitCode -ne 0){throw 'STOP_HELPER_NOT_COMPLETE'}
 if(-not (WaitGone $oldPid 25)){throw 'OLD_OWNER_DID_NOT_EXIT'}
 $exit=Get-Content -LiteralPath (Join-Path $root 'last_exit.json') -Raw | ConvertFrom-Json
 if($exit.pid -ne $oldPid -or $exit.state -ne 'STOPPED'){throw 'NO_OLD_EXIT_READPROOF'}
 $stopDone=$true
 $new=StartHost $show
 $newPid=[int]$new.Id
 $s=Check $newPid 35
 $firstTime=([DateTimeOffset]::Parse([string]$s.coobserve_r6_check_utc)).ToUniversalTime().ToString('o')
 $newAck=Get-Content -LiteralPath (Join-Path $root ('r5_r6_receiver_ack_'+[string]$newPid+'.json')) -Raw | ConvertFrom-Json
 if($newAck.receiver_pid -ne $newPid -or $newAck.work_id -ne 'CoObserve.IsolatedReceiver.20261130.R6' -or $newAck.source_ack_sha256 -ne '84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a'){throw 'NEW_ACK_IDENTITY'}
 for($i=0;$i -lt 115;$i++){
  Start-Sleep -Milliseconds 200
  $after=Check $newPid 2
  $now=([DateTimeOffset]::Parse([string]$after.coobserve_r6_check_utc)).ToUniversalTime().ToString('o')
  if($now -ne $firstTime -and ([DateTimeOffset]::Parse($now)-[DateTimeOffset]::Parse($firstTime)).TotalSeconds -ge 10){
   $secondTime=$now;break
  }
 }
 if(-not $secondTime){throw 'NO_SECOND_AUTOMATIC_REFRESH_AFTER_RESTART'}
 if((Digest (Join-Path $root ('r5_r6_receiver_ack_'+[string]$newPid+'.json'))) -ne $after.coobserve_r6_ack_sha256){throw 'RESTART_RECEIPT_DRIFT'}
 $result='PASS_CLEAN_RESTART_R7_WITH_AUTOMATIC_PICKUP'
}catch{
 $errorText=$_.Exception.Message
 if($newPid -gt 0 -and (Owned $newPid $starter)){
  try {
   $x=Start-Process -FilePath $pwsh -ArgumentList @('-NoProfile','-STA','-File',$stopper) -PassThru -WindowStyle Hidden
   [void]$x.WaitForExit(15000)
   [void](WaitGone $newPid 15)
  }catch{}
 }
 if($stopDone){
  try{
   $restore=StartHost $show
   [void](Check ([int]$restore.Id) 35)
   $recovery='R7_RESTORED_IN_NEW_PROCESS'
  }catch{
   $recovery='HOLD_R7_RESTORE_FAILED_'+$_.Exception.Message
  }
 }else{
  $recovery='ORIGINAL_R7_OWNER_NOT_STOPPED'
 }
}finally{
 $f.Dispose()
 if(Test-Path $lock){Remove-Item -LiteralPath $lock -ErrorAction SilentlyContinue}
}
$doc=[ordered]@{
 schema='CoCivium.CoBarR5.AutoObserveR7.CleanRestartProof.R0'
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 state=$result;prior_pid=$oldPid;new_pid=$newPid
 previous_owner_exit_verified=$stopDone
 first_check_utc=$firstTime;second_check_utc=$secondTime
 recovery=$recovery;error=$errorText
 source_pins=$pins;prior_ack_sha256=$priorAck
 new_schedulers=0;external_sends=0;human_relay_during_test=0
 effect='BOUNDED_CLEAN_NATIVE_PROCESS_RESTART'
 reboot_or_crash_recovery='NOT_TESTED'
 hosted_cross_vendor_ack='NOT_TESTED'
 human_ux_acceptance='NOT_TESTED'
 historical_r6_only=$true
 nonclaims=@('CLEAN_RESTART_NE_UNATTENDED_FAILURE_RECOVERY','ONE_HOST_NE_CROSS_VENDOR',
   'HISTORICAL_RECEIPT_NE_FRESH_WORLD_STATE','NO_CANON_COEX_PUBLIC_RELEASE')
}
$dest=Join-Path $root ('r7_clean_restart_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')+'.json')
$bytes=[Text.Encoding]::UTF8.GetBytes(($doc|ConvertTo-Json -Depth 8)+[Environment]::NewLine)
$stream=[IO.File]::Open($dest,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try{$stream.Write($bytes,0,$bytes.Length);$stream.Flush($true)}finally{$stream.Dispose()}
$doc|ConvertTo-Json -Depth 8
if($result -ne 'PASS_CLEAN_RESTART_R7_WITH_AUTOMATIC_PICKUP'){exit 2}
