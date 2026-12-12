$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$Root=$PSScriptRoot
$Original='D:\CoCivium\CoFarm\CoDesktop\CoGuardianTray_R0_20261114\CoGuardianWatchdog_R0.vbs'
$R7=Join-Path $Root 'Invoke-CoBarR7Recovery_R3.ps1'
$ExpectedOriginal='fb6b0b7725b7497d3dc042cf7ca04eb14b0e735169e303649cac096f475f532b'
$ExpectedR7='6c4a1399882fcb23cd937edf2e4212f767c821a3a16a73a889723171213eec6f'
$Wscript='C:\Windows\System32\wscript.exe'
$Pwsh='C:\Program Files\PowerShell\7\pwsh.exe'
$StatusPath=Join-Path $Root 'guardian_r7_task_status.json'
function Get-GuardianExactDigest([string]$path){
 if(-not [IO.File]::Exists($path)){throw 'SOURCE_MISSING'}
 [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([IO.File]::ReadAllBytes($path))).ToLowerInvariant()
}
$state=[ordered]@{
 schema='CoCivium.CoGuardian.ExistingTaskCombinedReceiver.R1'
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 guardian='NOT_RUN';r7='NOT_RUN'
 guardian_original_sha256=$ExpectedOriginal
 r7_helper_sha256=$ExpectedR7
 existing_task='CoGuardianTrayWatchdogR0'
 new_task=0;new_scheduler=0;external_sends=0
 scope='EXISTING_INTERACTIVE_OWNER_TASK_WITH_R7_BOUNDED_RECOVERY'
 error=$null
}
try{
 if((Get-GuardianExactDigest $Original) -ne $ExpectedOriginal){throw 'ORIGINAL_GUARDIAN_CHANGED'}
 if((Get-GuardianExactDigest $R7) -ne $ExpectedR7){throw 'R7_RECOVERY_SOURCE_CHANGED'}
 & $Wscript '//B' '//Nologo' $Original | Out-Null
 if($LASTEXITCODE -ne 0){throw ('GUARDIAN_VBS_EXIT_'+$LASTEXITCODE)}
 $state.guardian='PASS_EXISTING_WATCHDOG_INVOCATION'
 & $Pwsh -NoLogo -NoProfile -NonInteractive -File $R7 -Mode Act | Out-Null
 if($LASTEXITCODE -ne 0){throw ('R7_RECOVERY_EXIT_'+$LASTEXITCODE)}
 $state.r7='PASS_SCOPED_RECOVERY_CHECK'
 $state['state']='PASS_COMBINED_EXISTING_GUARDIAN_AND_R7'
}catch{
 $state['state']='HOLD_COMBINED_WATCHDOG'
 $state.error=$_.Exception.Message
}
# Stable "last sampled task state" is intentionally replaceable, not a durable event receipt.
$temp=$StatusPath+'.tmp.'+[guid]::NewGuid().ToString('N')
[IO.File]::WriteAllText($temp,($state|ConvertTo-Json -Depth 5)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
Move-Item -LiteralPath $temp -Destination $StatusPath -Force
$state|ConvertTo-Json -Depth 5 -Compress
if($state.state -ne 'PASS_COMBINED_EXISTING_GUARDIAN_AND_R7'){exit 2}
