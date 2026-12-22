param([ValidateSet('Inspect','TestOnly')][string]$Mode='Inspect')
# Source-qualified CoGuardian R9 native successor.  No task/host effects in any mode.
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$Root=$PSScriptRoot
$R7='D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7'
$Guardian='D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0'
$R9='D:\CoCivium\CoFarm\CoDesktop\CoBarR9_R8_CoTray_20261130_R0'
$R7Launcher=Join-Path $R7 'Start-CoDesktopR5_R7.ps1'
$R9Launcher=Join-Path $R9 'Start-CoDesktopR5_R9_R8_CoTray_R0.ps1'
$R7Wrapper=Join-Path $Guardian 'CoGuardianPlusR7_R6.vbs'
$R7Status=Join-Path $R7 'renderer_status.json'
$GuardianStatus=Join-Path $Guardian 'guardian_r7_task_status.json'
$ReleaseFence='D:\CoCivium\CoFarm\CoDesktop\CoBarR9_OneOwnerHostCandidate_20261130_R0\R2_FinalCommitFence_20261130\RELEASE_FENCE_R2.json'
$Pins=[ordered]@{
 R7Launcher='f0a36b87eb129dca05790412b1272399d4c16cad5a0a796844f4d9c78be99e23'
 R9Launcher='114104fadbc473ba83e6ff0063319a282e0080b66d071bc0b5eb4ee886ee932f'
 R7Wrapper='dfd12854fb8001f5250892336bde622e516698a7aea04f138a3595bb2efdcaa3'
}
function Get-CoDigest([string]$path){
 if(-not [IO.File]::Exists($path)){return $null}
 return [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([IO.File]::ReadAllBytes($path))).ToLowerInvariant()
}
function Get-CoNativeBarIdentity([string]$Executable,[string]$CommandLine){
 if([string]::IsNullOrWhiteSpace($CommandLine)){return $null}
 if($Executable -notin @('pwsh.exe','powershell.exe')){return $null}
 if($CommandLine -match '(?i)(?:^|\s)-(?:Command|EncodedCommand)\s'){return $null}
 $match=[regex]::Match($CommandLine,'(?i)(?:^|\s)-File\s+(?:"(?<quoted>[^"]+)"|(?<plain>\S+))')
 if(-not $match.Success){return $null}
 $candidate=if($match.Groups['quoted'].Success){$match.Groups['quoted'].Value}else{$match.Groups['plain'].Value.Trim('"')}
 $basename=($candidate -replace '/','\') -split '\\' | Select-Object -Last 1
 if($basename -notmatch '(?i)^Start-CoDesktopR5_R[0-9]+.*\.ps1$'){return $null}
 try {$resolved=[IO.Path]::GetFullPath($candidate)}catch{return 'UNKNOWN'}
 if($resolved -ieq $R7Launcher){return 'R7'}
 if($resolved -ieq $R9Launcher){return 'R9'}
 return 'OTHER'
}
function Resolve-CoGuardianR9Shadow([hashtable]$Evidence){
 if(-not $Evidence.SourcePinned){return 'HOLD_SOURCE_PIN_DRIFT'}
 if(-not $Evidence.TaskActionR7){return 'HOLD_TASK_NOT_R7'}
 if(-not $Evidence.TaskTriggersValid){return 'HOLD_TASK_TRIGGER_DRIFT'}
 if(-not $Evidence.TaskSettingsValid){return 'HOLD_TASK_SETTING_DRIFT'}
 if(-not $Evidence.TaskRecent){return 'HOLD_TASK_STALE'}
 if($Evidence.OwnerCount -gt 1){return 'HOLD_MULTIPLE_NATIVE_OWNERS'}
 if($Evidence.OwnerCount -eq 1 -and $Evidence.OwnerKind -eq 'OTHER'){return 'HOLD_UNKNOWN_NATIVE_OWNER'}
 if($Evidence.OwnerCount -eq 1 -and $Evidence.OwnerKind -eq 'R9'){return 'HOLD_UNELECTED_R9_NATIVE_OWNER'}
 if($Evidence.OwnerCount -eq 0){return 'HOLD_NO_OWNER_EXIT_OR_BOOT_UNVERIFIED'}
 if($Evidence.OwnerKind -ne 'R7'){return 'HOLD_UNRECOGNIZED_NATIVE_OWNER'}
 if(-not $Evidence.R7PidMatches){return 'HOLD_R7_PID_MISMATCH'}
 if(-not $Evidence.R7StatusRecent){return 'HOLD_R7_STATUS_STALE'}
 if(-not $Evidence.R7Visible){return 'HOLD_R7_HEALTH_NOT_VERIFIED'}
 if(-not $Evidence.GuardianRecent){return 'HOLD_GUARDIAN_STATUS_STALE'}
 if(-not $Evidence.GuardianPassing){return 'HOLD_GUARDIAN_RECOVERY_FAILED'}
 if(-not $Evidence.R9ReleaseFenceHeld){return 'HOLD_R9_RELEASE_FENCE_DRIFT'}
 if(-not $Evidence.CoTimeAckUnestablished){return 'HOLD_COTIME_ACK_SEMANTICS_DRIFT'}
 return 'HEALTHY_R7_NOOP_R9_RELEASE_HELD'
}
function Baseline{
 return @{SourcePinned=$true;TaskActionR7=$true;TaskTriggersValid=$true;TaskSettingsValid=$true;TaskRecent=$true;
  OwnerCount=1;OwnerKind='R7';R7PidMatches=$true;R7StatusRecent=$true;R7Visible=$true;
  GuardianRecent=$true;GuardianPassing=$true;R9ReleaseFenceHeld=$true;CoTimeAckUnestablished=$true}
}
function Write-CoReceipt([object]$r,[string]$prefix){
 $name=$prefix+'_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffffffZ')+'.json'
 $path=Join-Path $Root $name
 $bytes=[Text.Encoding]::UTF8.GetBytes(($r|ConvertTo-Json -Depth 9)+[Environment]::NewLine)
 $f=[IO.File]::Open($path,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
 try{$f.Write($bytes,0,$bytes.Length);$f.Flush($true)}finally{$f.Dispose()}
 return [pscustomobject]@{path=$path;sha256=[Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($bytes)).ToLowerInvariant()}
}
if($Mode -eq 'TestOnly'){
 $cases=[ordered]@{}
 $baseline=Baseline
 $cases['healthy_R7_noop']=(Resolve-CoGuardianR9Shadow $baseline) -eq 'HEALTHY_R7_NOOP_R9_RELEASE_HELD'
 $reasons=[ordered]@{
 SourcePinned=@($false,'HOLD_SOURCE_PIN_DRIFT')
 TaskActionR7=@($false,'HOLD_TASK_NOT_R7')
 TaskTriggersValid=@($false,'HOLD_TASK_TRIGGER_DRIFT')
 TaskSettingsValid=@($false,'HOLD_TASK_SETTING_DRIFT')
 TaskRecent=@($false,'HOLD_TASK_STALE')
 R7PidMatches=@($false,'HOLD_R7_PID_MISMATCH')
 R7StatusRecent=@($false,'HOLD_R7_STATUS_STALE')
 R7Visible=@($false,'HOLD_R7_HEALTH_NOT_VERIFIED')
 GuardianRecent=@($false,'HOLD_GUARDIAN_STATUS_STALE')
 GuardianPassing=@($false,'HOLD_GUARDIAN_RECOVERY_FAILED')
 R9ReleaseFenceHeld=@($false,'HOLD_R9_RELEASE_FENCE_DRIFT')
 CoTimeAckUnestablished=@($false,'HOLD_COTIME_ACK_SEMANTICS_DRIFT')
 }
 foreach($key in $reasons.Keys){
   $x=Baseline;$x[$key]=$reasons[$key][0]
   $cases['reject_'+$key]=(Resolve-CoGuardianR9Shadow $x) -eq $reasons[$key][1]
 }
 foreach($scenario in @(
 @{label='R7_R9_duplicate';count=2;kind='R7';result='HOLD_MULTIPLE_NATIVE_OWNERS'},
 @{label='R9_unapproved';count=1;kind='R9';result='HOLD_UNELECTED_R9_NATIVE_OWNER'},
 @{label='unknown_version';count=1;kind='OTHER';result='HOLD_UNKNOWN_NATIVE_OWNER'},
 @{label='no_owner';count=0;kind='';result='HOLD_NO_OWNER_EXIT_OR_BOOT_UNVERIFIED'}
 )){
   $x=Baseline;$x.OwnerCount=$scenario.count;$x.OwnerKind=$scenario.kind
   $cases[$scenario.label]=(Resolve-CoGuardianR9Shadow $x) -eq $scenario.result
 }
 $sample=@(
  @{label='R7_exact';exe='pwsh.exe';command="pwsh.exe -NoProfile -STA -File $R7Launcher";expected='R7'},
  @{label='R9_exact';exe='pwsh.exe';command="pwsh.exe -NoProfile -STA -File $R9Launcher";expected='R9'},
  @{label='R7_quoted';exe='pwsh.exe';command=('pwsh.exe -File "'+$R7Launcher+'"');expected='R7'},
  @{label='other_candidate';exe='pwsh.exe';command='pwsh.exe -File D:\CoCivium\Other\Start-CoDesktopR5_R12.ps1';expected='OTHER'},
  @{label='observer_command';exe='pwsh.exe';command='pwsh.exe -Command "$x = Start-CoDesktopR5_R7.ps1"';expected=$null},
  @{label='observer_embedded_File';exe='pwsh.exe';command='pwsh.exe -Command "echo -File D:\CoCivium\Other\Start-CoDesktopR5_R12.ps1"';expected=$null},
  @{label='python_not_native';exe='python.exe';command="python.exe -File $R7Launcher";expected=$null},
  @{label='unrelated_pwsh';exe='pwsh.exe';command='pwsh.exe -File D:\Other\unrelated.ps1';expected=$null}
 )
 foreach($case in $sample){
   $actual=Get-CoNativeBarIdentity $case.exe $case.command
   $cases['classify_'+$case.label]=($actual -ceq $case.expected)
 }
 $count=$cases.Count;$passed=@($cases.Values|Where-Object{$_ -eq $true}).Count
 $receipt=[ordered]@{schema='CoCivium.CoGuardian.R9NativeShadow.SyntheticQA.R1';observed_utc=[DateTimeOffset]::UtcNow.ToString('o');
  state=if($count -eq $passed){'PASS_NATIVE_R9_SHADOW_NEGATIVES'}else{'HOLD_NATIVE_R9_SHADOW_NEGATIVES'};
  passed=$passed;total=$count;checks=$cases;task_mutations=0;native_started=$false;external_sends=0;
  no_actuator_in_script=$true;nonclaims=@('SYNTHETIC_NATIVE_POLICY_NE_LIVE_TASK','LOCAL_IS_NOT_LANDED','VALIDATION_IS_NOT_ACCEPTANCE',
  'NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF','NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE',
  'HASHING_IS_NOT_SEMANTIC_INGESTION','DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY')}
 $dest=Write-CoReceipt $receipt 'GUARDIAN_NATIVE_R9_QA'
 [pscustomobject]@{state=$receipt.state;passed=$passed;total=$count;file=$dest.path;sha256=$dest.sha256;failed=@($cases.Keys|Where-Object{-not $cases[$_]})}|ConvertTo-Json -Compress
 if($count -ne $passed){exit 2}
 exit 0
}
# Inspect: current native task/source observation only. No pathway to Act.
$receipt=[ordered]@{schema='CoCivium.CoGuardian.R9NativeShadow.ReadonlyObservation.R1';
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o');state='HOLD_NATIVE_OBSERVATION';
 process_count=$null;owner_versions=@();verdict='HOLD_NOT_QUALIFIED';
 scheduler_changed=$false;task_changed=$false;new_worker=0;external_send=0;error=$null;
 R9_lease_issued=$false;native_host_started=$false;CoTime_receiver_ack='NOT_ESTABLISHED';
 nonclaims=@('READONLY_GUARDIAN_CANDIDATE_NE_ELECTED_TASK','LOCAL_IS_NOT_LANDED','VALIDATION_IS_NOT_ACCEPTANCE',
 'NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF','NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE',
 'HASHING_IS_NOT_SEMANTIC_INGESTION','DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY')}
try{
 $checks=[ordered]@{
  R7Launcher=((Get-CoDigest $R7Launcher) -ceq $Pins.R7Launcher)
  R9Launcher=((Get-CoDigest $R9Launcher) -ceq $Pins.R9Launcher)
  GuardianR7Wrapper=((Get-CoDigest $R7Wrapper) -ceq $Pins.R7Wrapper)
 }
 $task=Get-ScheduledTask -TaskName 'CoGuardianTrayWatchdogR0' -ErrorAction Stop
 $info=Get-ScheduledTaskInfo -TaskName 'CoGuardianTrayWatchdogR0' -ErrorAction Stop
 $time=$task.Triggers|Where-Object{$_.CimClass.CimClassName -eq 'MSFT_TaskTimeTrigger'}
 $logon=$task.Triggers|Where-Object{$_.CimClass.CimClassName -eq 'MSFT_TaskLogonTrigger'}
 $taskSettings=([string]$task.Principal.UserId -eq 'Owner' -and [string]$task.Principal.LogonType -eq 'Interactive' -and
  [string]$task.Principal.RunLevel -eq 'Limited' -and [string]$task.Settings.MultipleInstances -eq 'IgnoreNew')
 $curr=Get-Content -LiteralPath $R7Status -Raw | ConvertFrom-Json
 $g=Get-Content -LiteralPath $GuardianStatus -Raw|ConvertFrom-Json
 $fence=Get-Content -LiteralPath $ReleaseFence -Raw|ConvertFrom-Json
 $now=[DateTimeOffset]::UtcNow
 $processes=@(Get-CimInstance Win32_Process -Filter "Name='pwsh.exe' OR Name='powershell.exe'" -ErrorAction Stop)
 $bar=@()
 foreach($proc in $processes){
   $identity=Get-CoNativeBarIdentity $proc.Name $proc.CommandLine
   if($null -ne $identity){$bar+=([pscustomobject]@{pid=[int]$proc.ProcessId;kind=$identity})}
 }
 $ownerKind=if($bar.Count -eq 1){$bar[0].kind}else{'UNKNOWN'}
 $ownerPid=if($bar.Count -eq 1){$bar[0].pid}else{-1}
 $age=[double]::PositiveInfinity;$gAge=[double]::PositiveInfinity;$taskAge=[double]::PositiveInfinity
 try{$age=($now-[DateTimeOffset]::Parse([string]$curr.observed_at)).TotalSeconds}catch{}
 try{$gAge=($now-[DateTimeOffset]::Parse([string]$g.observed_utc)).TotalSeconds}catch{}
 try{$taskAge=($now-[DateTimeOffset]::new($info.LastRunTime.ToUniversalTime())).TotalSeconds}catch{}
 $e=@{
   SourcePinned=(@($checks.Values|Where-Object{$_ -eq $true}).Count -eq $checks.Count)
   TaskActionR7=(@($task.Actions).Count -eq 1 -and [string]$task.Actions[0].Execute -ieq 'wscript.exe' -and
    [string]$task.Actions[0].Arguments -ceq ('"'+$R7Wrapper+'"'))
   TaskTriggersValid=(@($task.Triggers).Count -eq 2 -and @($time).Count -eq 1 -and @($logon).Count -eq 1)
   TaskSettingsValid=$taskSettings
   TaskRecent=([int]$info.LastTaskResult -eq 0 -and $taskAge -ge -20 -and $taskAge -le 180)
   OwnerCount=$bar.Count;OwnerKind=$ownerKind
   R7PidMatches=($ownerKind -eq 'R7' -and $ownerPid -eq [int]$curr.pid)
   R7StatusRecent=($age -ge -20 -and $age -le 95)
   R7Visible=($curr.bar_visible -eq $true -and $curr.appbar_registered -eq $true -and $curr.orb_visible -eq $true)
   GuardianRecent=($gAge -ge -20 -and $gAge -le 155)
   GuardianPassing=($g.state -eq 'PASS_COMBINED_EXISTING_GUARDIAN_AND_R7')
   R9ReleaseFenceHeld=($fence.state -eq 'HOLD_NO_LIVE_CUTOVER')
   CoTimeAckUnestablished=($curr.receiver_ack -eq 'NOT_ESTABLISHED')
 }
 $verdict=Resolve-CoGuardianR9Shadow $e
 $receipt.verdict=$verdict
 $receipt.state=if($verdict -eq 'HEALTHY_R7_NOOP_R9_RELEASE_HELD'){'PASS_R7_NATIVE_OWNER_R9_LEASE_HELD'}else{'HOLD_NATIVE_R9_CANDIDATE'}
 $receipt.process_count=$bar.Count;$receipt.owner_versions=@($bar |ForEach-Object{$_.kind})
 $receipt.elected_R7_pid=if($ownerKind -eq 'R7'){$ownerPid}else{$null}
 $receipt.status_observed_at=$curr.observed_at
 $receipt.guardian_status_observed_at=$g.observed_utc
 $receipt.source_age_seconds=try{[math]::Round(($now-[DateTimeOffset]::Parse([string]$curr.source_observed_at)).TotalSeconds,1)}catch{$null}
 $receipt.evidence=$e;$receipt.source_pins=$checks
 $receipt.task_last_result=[int]$info.LastTaskResult
}catch{$receipt.error=$_.Exception.Message}
$done=Write-CoReceipt $receipt 'GUARDIAN_NATIVE_R9_SHADOW'
[pscustomobject]@{state=$receipt.state;verdict=$receipt.verdict;owners=$receipt.owner_versions;
 R7PID=$receipt.elected_R7_pid;file=$done.path;sha256=$done.sha256;error=$receipt.error}|ConvertTo-Json -Depth 5 -Compress
if($receipt.state -notlike 'PASS_*'){exit 2}
