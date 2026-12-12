param([switch]$DryRun)
$ErrorActionPreference='Stop'
$oldRoot='D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_WorkPad_Candidate_R0'
$root=$PSScriptRoot
$oldStart=Join-Path $oldRoot 'Start-CoDesktopR5_R2.ps1'
$oldStop=Join-Path $oldRoot 'Stop-CoDesktopR5_R2.ps1'
$newStart=Join-Path $root 'Start-CoDesktopR5_R6.ps1'
$newStop=Join-Path $root 'Stop-CoDesktopR5_R6.ps1'
$nativeUIA=Join-Path $root 'Test-R5LiveObserveR6_R1.ps1'
$oldStatus=Join-Path $oldRoot 'renderer_status.json'
$newStatus=Join-Path $root 'renderer_status.json'
$pwsh='C:\Program Files\PowerShell\7\pwsh.exe'
$oldPin='a81e2ee54dad2924524635f6cf026d2915bf9b1bf34ddf113ef3c2b16bf40d9d'
$oldModPin='efa8ac15d39f0623a2af7162add5a733476d2d9cd1b6d98a0873ec3ce2f49e07'
$oldStopPin='a435f0ec4f85d541a6e97848ed215168697c479ebd8098499893744a6418e7f5'
$newPin='024a7c7249f66acec7bc31b78f706443552d4d15424d7e64462ebaed4dec21dd'
$newModPin='4ce25aa75c9a34fe4c209625d7504e329f809bc23c1b04c0d1345b9d36a16bf5'
$newStopPin='447e58091115eea0626c5a6d2934ce1d5566e71fc07dbd81326010f404f5a1e4'
$uiaPin='8e0ae8265a6faacd26904818f8e2969834cda8d97f80900b81f5b0f6e3bf6611'
function Hash([string]$path) {
 if(-not [IO.File]::Exists($path)){throw 'MISSING_SOURCE'}
 [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([IO.File]::ReadAllBytes($path))).ToLowerInvariant()
}
function Assert-Hash([string]$path,[string]$expect) {if((Hash $path) -ne $expect){throw ('PIN_DRIFT_'+[IO.Path]::GetFileName($path))}}
function CheckProcess([int]$pidNumber,[string]$path){
 $p=Get-CimInstance Win32_Process -Filter ('ProcessId='+$pidNumber)
 return ($null -ne $p -and $p.CommandLine.Contains($path))
}
function WaitExit([int]$pidNumber,[int]$sec){
 for($i=0;$i -lt ($sec*5);$i++){
  if(-not (Get-Process -Id $pidNumber -ErrorAction SilentlyContinue)){return $true}
  Start-Sleep -Milliseconds 200
 }
 return $false
}
function WaitHost([string]$path,[int]$pidNumber,[string]$starter,[int]$sec){
 for($i=0;$i -lt ($sec*5);$i++){
  if(-not (CheckProcess $pidNumber $starter)){throw 'HOST_EXITED_OR_IDENTITY_CHANGED'}
  if(Test-Path -LiteralPath $path){
   try {
    $j=Get-Content -LiteralPath $path -Raw | ConvertFrom-Json
    $age=([DateTimeOffset]::UtcNow-[DateTimeOffset]::Parse([string]$j.observed_at)).TotalSeconds
    if($j.schema -eq 'CoCivium.CoDesktop.RendererObservation.v1' -and
       $j.pid -eq $pidNumber -and $j.bar_visible -eq $true -and
       $j.appbar_registered -eq $true -and $j.orb_visible -eq $true -and
       $j.receiver_ack -eq 'NOT_ESTABLISHED' -and $age -gt -30 -and $age -lt 70){return $j}
   }catch {}
  }
  Start-Sleep -Milliseconds 200
 }
 throw 'HOST_NOT_HEALTHY_WITHIN_BUDGET'
}
function StartNative([string]$scriptPath,[bool]$show){
 $args=@('-NoProfile','-STA','-WindowStyle','Hidden','-File',$scriptPath)
 if($show){$args+='-ShowBrief'}
 return Start-Process -FilePath $pwsh -ArgumentList $args -PassThru -WindowStyle Hidden
}
function RunHelper([string]$scriptPath,[int]$sec=14){
 $p=Start-Process -FilePath $pwsh -ArgumentList @('-NoProfile','-STA','-File',$scriptPath) -PassThru -WindowStyle Hidden
 if(-not $p.WaitForExit($sec*1000)){throw 'HELPER_TIMEOUT'}
 if($p.ExitCode -ne 0){throw ('HELPER_FAILED_'+$p.ExitCode)}
}
# Drift check before reading or touching the elected owner
Assert-Hash $oldStart $oldPin
Assert-Hash (Join-Path $oldRoot 'CoBarWorkPadR2.ps1') $oldModPin
Assert-Hash $oldStop $oldStopPin
Assert-Hash $newStart $newPin
Assert-Hash (Join-Path $root 'CoBarWorkPadR6.ps1') $newModPin
Assert-Hash $newStop $newStopPin
Assert-Hash $nativeUIA $uiaPin
$j=Get-Content -LiteralPath $oldStatus -Raw | ConvertFrom-Json
$oldPID=[int]$j.pid
if(-not (CheckProcess $oldPID $oldStart)){throw 'OWNER_IDENTITY_NOT_MATCHED'}
$age=([DateTimeOffset]::UtcNow-[DateTimeOffset]::Parse([string]$j.observed_at)).TotalSeconds
if($j.schema -ne 'CoCivium.CoDesktop.RendererObservation.v1' -or
 $j.receiver_ack -ne 'NOT_ESTABLISHED' -or $j.bar_visible -ne $true -or
 $j.appbar_registered -ne $true -or $j.orb_visible -ne $true -or
 $age -gt 65 -or $age -lt -30){throw 'ORIGINAL_OWNER_NOT_CURRENT'}
$oldBrief=($j.brief_visible -eq $true)
if($DryRun){
 [pscustomobject]@{state='PASS_EXACT_CURRENT_OWNER_PREFLIGHT_NO_EFFECT';old_pid=$oldPID;
  old_sha256=$oldPin;new_sha256=$newPin;uia_sha256=$uiaPin;
  old_visible=$j.bar_visible;old_brief=$oldBrief;status_age_seconds=[int]$age;
  new_schedulers=0;external_sends=0;live_mutations=0}|ConvertTo-Json -Compress
 exit 0
}
$lock=Join-Path $root 'cutover_active.lock'
$stream=[IO.File]::Open($lock,[IO.FileMode]::CreateNew,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None)
$oldStopped=$false;$newPID=0;$state='HOLD_CUTOVER_NOT_ACCEPTED';$rollback='NOT_NEEDED';$problem=$null
$started=[DateTimeOffset]::UtcNow
try{
 # Rebind exact identity immediately before effect
 if(-not (CheckProcess $oldPID $oldStart)){throw 'PRE_EFFECT_OWNER_CHANGED'}
 $fresh=Get-Content -LiteralPath $oldStatus -Raw | ConvertFrom-Json
 if($fresh.pid -ne $oldPID){throw 'PRE_EFFECT_PID_CHANGED'}
 RunHelper $oldStop 18
 if(-not (WaitExit $oldPID 25)){throw 'ORIGINAL_R2_NOT_EXITED'}
 $oldStopped=$true
 $exit=Get-Content -LiteralPath (Join-Path $oldRoot 'last_exit.json') -Raw | ConvertFrom-Json
 if($exit.pid -ne $oldPID -or $exit.state -ne 'STOPPED'){throw 'MISSING_ORIGINAL_STOP_ACK'}
 $new=StartNative $newStart $oldBrief
 $newPID=[int]$new.Id
 [void](WaitHost $newStatus $newPID $newStart 30)
 $stdout=Join-Path $root 'live_r5_r6_uia_stdout.txt'
 $stderr=Join-Path $root 'live_r5_r6_uia_stderr.txt'
 $test=Start-Process -FilePath $pwsh -ArgumentList @('-NoProfile','-STA','-File',$nativeUIA,'-ExpectedPid',([string]$newPID)) -PassThru -WindowStyle Hidden -RedirectStandardOutput $stdout -RedirectStandardError $stderr
 if(-not $test.WaitForExit(26000)){throw 'LIVE_UIA_TIMEOUT'}
 if($test.ExitCode -ne 0){throw ('LIVE_UIA_NOT_ACCEPTED_'+$test.ExitCode)}
 $u=Get-Content -LiteralPath (Join-Path $root 'live_r5_r6_uia_receipt_r1.json') -Raw | ConvertFrom-Json
 if($u.state -ne 'PASS_CANDIDATE_NATIVE_R5_UIA' -or $u.pid -ne $newPID -or $u.passed -ne $u.total -or $u.total -lt 12){throw 'LIVE_UIA_CHECKS_NOT_VERIFIED'}
 $ackpath=Join-Path $root ('r5_r6_receiver_ack_'+[string]$newPID+'.json')
 $ack=Get-Content -LiteralPath $ackpath -Raw | ConvertFrom-Json
 if($ack.receiver_pid -ne $newPID -or $ack.source_ack_sha256 -ne '84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a' -or $ack.local_pickup_state -ne 'R5_NATIVE_WORKPAD_EXACT_SOURCE_READPROOF'){throw 'RECEIVER_ORIGIN_NOT_ESTABLISHED'}
 [void](WaitHost $newStatus $newPID $newStart 10)
 $state='PASS_LIVE_R5_SOURCE_READPROOF_FROM_NATIVE_PROCESS'
}catch{
 $problem=$_.Exception.Message
 if($newPID -gt 0 -and (CheckProcess $newPID $newStart)){
   try {RunHelper $newStop 14;[void](WaitExit $newPID 14)}catch {}
   if(CheckProcess $newPID $newStart){
     Stop-Process -Id $newPID -Force -ErrorAction Stop
     if(-not (WaitExit $newPID 10)){throw 'FAILED_TO_STOP_QUALIFIED_NEW_HOST'}
   }
 }
 if($oldStopped){
   try{
     $restore=StartNative $oldStart $oldBrief
     $observed=WaitHost $oldStatus ([int]$restore.Id) $oldStart 35
     $rollback='ORIGINAL_R2_RESTORED_AND_OBSERVED'
   }catch{$rollback='RESTORE_FAILED_'+$_.Exception.Message}
 }else{$rollback='ORIGINAL_OLD_OWNER_NOT_STOPPED_OR_UNCHANGED'}
}finally{
 $stream.Dispose()
 if(Test-Path $lock){Remove-Item -LiteralPath $lock -ErrorAction SilentlyContinue}
}
$result=[ordered]@{
 schema='CoCivium.CoBarR5.CoObserveR6.OneOwnerCutover.R0'
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 state=$state;old_pid=$oldPID;new_pid=$newPID;rollback_state=$rollback;error=$problem
 old_script_sha256=$oldPin;new_script_sha256=$newPin
 r6_source_ack_sha256='84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a'
 new_schedulers=0;external_sends=0;autostart_changed=$false
 native_r5_source_pickup=($state -eq 'PASS_LIVE_R5_SOURCE_READPROOF_FROM_NATIVE_PROCESS')
 independent_human_acceptance=$false;cross_vendor_autocycle=$false
 legacy_cotime_receiver_ack='NOT_ESTABLISHED'
 duration_seconds=([int]([DateTimeOffset]::UtcNow-$started).TotalSeconds)
 nonclaims=@('LOCAL_R5_RECEIVER_ACK_NE_HUMAN_ACCEPTANCE','R6_HISTORICAL_SOURCE_NE_CURRENT_LIVE_WORK',
  'TWO_LOCAL_PROCESSES_NE_CROSS_VENDOR_AUTOCYCLE','NO_COEX_CANON_PUBLIC_RELEASE')
}
$out=Join-Path $root ('cutover_receipt_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')+'.json')
$bytes=[Text.Encoding]::UTF8.GetBytes(($result|ConvertTo-Json -Depth 6)+[Environment]::NewLine)
$dst=[IO.File]::Open($out,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try {$dst.Write($bytes,0,$bytes.Length);$dst.Flush($true)} finally {$dst.Dispose()}
$result|ConvertTo-Json -Depth 6
if($state -ne 'PASS_LIVE_R5_SOURCE_READPROOF_FROM_NATIVE_PROCESS'){exit 2}
