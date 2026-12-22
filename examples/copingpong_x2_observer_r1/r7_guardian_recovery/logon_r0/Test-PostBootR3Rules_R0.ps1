$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$src=Join-Path $PSScriptRoot 'Invoke-CoBarR7Recovery_R3.ps1'
$raw=Get-Content -LiteralPath $src -Raw
$a=$raw.IndexOf('function Hash(',[StringComparison]::Ordinal)
$b=$raw.IndexOf('$record=[ordered]@{',[StringComparison]::Ordinal)
if($a -lt 150 -or $b -lt $a+400){throw 'SOURCE_LAYOUT_DRIFT'}
$functions=$raw.Substring($a,$b-$a)
Invoke-Expression $functions
$R7='D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7'
$upstream='84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a'
$now=[DateTimeOffset]::UtcNow
$boot=$now.AddMinutes(-20)
$obs=(Get-Content -LiteralPath (Join-Path $R7 'renderer_status.json') -Raw|ConvertFrom-Json)
if($obs.pid -ne 59440){throw 'PINNED_LIVE_REFERENCE_CHANGED'}
$obs.observed_at=$now.AddHours(-2).ToString('o')
$stopped=[pscustomobject]@{schema='CoCivium.CoDesktop.RendererExit.v1';state='STOPPED';pid=59440;observed_at=$now.ToString('o')}
$otherStopped=[pscustomobject]@{schema='CoCivium.CoDesktop.RendererExit.v1';state='STOPPED';pid=19004;observed_at=$now.ToString('o')}
$fakeHost=[pscustomobject]@{ProcessId=59440;CommandLine='pwsh -File D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\Start-CoDesktopR5_R7.ps1'}
function Classify([object]$p,[object[]]$bars,[object]$ex,[DateTimeOffset]$b,[DateTimeOffset]$n){
 return DecisionPostBoot -prior $p -barProcs $bars -exitState $ex -now $n -bootUtc $b -exactR7Root $R7 -upstreamHash $upstream
}
function CopyObs($x){return ($x|ConvertTo-Json -Depth 10|ConvertFrom-Json)}
$checks=[ordered]@{}
$checks.eligible_prior_boot=((Classify $obs @() $otherStopped $boot $now) -eq 'ELIGIBLE_POSTBOOT_R7_OWNER_ELECTION')
$checks.eligible_null_exit=((Classify $obs @() $null $boot $now) -eq 'ELIGIBLE_POSTBOOT_R7_OWNER_ELECTION')
$checks.hold_intentional_exit=((Classify $obs @() $stopped $boot $now) -eq 'HOLD_BOOT_INTENTIONAL_OR_CLEAN_PREDECESSOR_EXIT')
$checks.hold_live_host=((Classify $obs @($fakeHost) $null $boot $now) -eq 'NOT_POSTBOOT_OWNER_PRESENT')
$checks.hold_no_status=((Classify $null @() $null $boot $now) -eq 'HOLD_BOOT_NO_PREDECESSOR_STATUS')
$bad=CopyObs $obs;$bad.schema='not-status'
$checks.hold_bad_schema=((Classify $bad @() $null $boot $now) -eq 'HOLD_BOOT_BAD_PREDECESSOR_IDENTITY')
$bad=CopyObs $obs;$bad.pid=0
$checks.hold_zero_pid=((Classify $bad @() $null $boot $now) -eq 'HOLD_BOOT_BAD_PREDECESSOR_IDENTITY')
$bad=CopyObs $obs;$bad.pid=999999
$checks.hold_missing_ack=((Classify $bad @() $null $boot $now) -eq 'HOLD_BOOT_PREDECESSOR_RECEIPT_MISSING')
$bad=CopyObs $obs;$bad.coobserve_r6_ack_sha256='0000'
$checks.hold_receipt_drift=((Classify $bad @() $null $boot $now) -eq 'HOLD_BOOT_PREDECESSOR_RECEIPT_DRIFT')
$bad=CopyObs $obs;$bad.coobserve_r6_state='UNVERIFIED'
$checks.hold_bad_semantics=((Classify $bad @() $null $boot $now) -eq 'HOLD_BOOT_PREDECESSOR_NOT_QUALIFIED')
$bad=CopyObs $obs;$bad.bar_visible=$false
$checks.hold_prior_not_visible=((Classify $bad @() $null $boot $now) -eq 'HOLD_BOOT_PREDECESSOR_NOT_QUALIFIED')
$bad=CopyObs $obs;$bad.observed_at='not-a-date'
$checks.hold_unreadable_time=((Classify $bad @() $null $boot $now) -eq 'HOLD_BOOT_PREDECESSOR_TIME_UNREADABLE')
$bad=CopyObs $obs;$bad.observed_at=$now.AddDays(1).ToString('o')
$checks.hold_future_status=((Classify $bad @() $null $boot $now) -eq 'HOLD_BOOT_PREDECESSOR_TIME_UNTRUSTWORTHY')
$bad=CopyObs $obs;$bad.observed_at=$now.AddDays(-70).ToString('o')
$checks.hold_ancient_status=((Classify $bad @() $null $boot $now) -eq 'HOLD_BOOT_PREDECESSOR_TIME_UNTRUSTWORTHY')
$checks.hold_future_boot=((Classify $obs @() $null $now.AddHours(1) $now) -eq 'HOLD_BOOT_TIME_UNTRUSTWORTHY')
$checks.hold_ancient_boot=((Classify $obs @() $null $now.AddDays(-70) $now) -eq 'HOLD_BOOT_TIME_UNTRUSTWORTHY')
$checks.hold_same_boot=((Classify $obs @() $null $now.AddHours(-3) $now) -eq 'NOT_POSTBOOT_PREVIOUS_OBSERVATION_THIS_BOOT')
$checks.hold_boot_equal_status=((Classify $obs @() $null $now.AddHours(-2) $now) -eq 'NOT_POSTBOOT_PREVIOUS_OBSERVATION_THIS_BOOT')
$checks.source_is_not_mutated=((Get-FileHash -LiteralPath (Join-Path $R7 'r5_r6_receiver_ack_59440.json') -Algorithm SHA256).Hash.ToLowerInvariant() -eq 'b4ba1a64d3242e30a2aae1c95eb035186dcc57541d79386bf8498440284ff735')
$pass=@($checks.Values | Where-Object {$_ -eq $true}).Count
$receipt=[ordered]@{
 schema='CoCivium.CoBarR7.PostBootDecisionShadowQA.R0'
 state=if($pass -eq $checks.Count){'PASS_POSTBOOT_POLICY_SYNTHETIC_TESTS'}else{'HOLD_POSTBOOT_POLICY_SYNTHETIC_TESTS'}
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 checks=$checks;passed=$pass;total=$checks.Count
 live_r7_untouched=$true;task_unchanged=$true
 current_real_boot_utc=(Get-CimInstance Win32_OperatingSystem).LastBootUpTime.ToUniversalTime().ToString('o')
 synthetic_boot_utc=$boot.ToString('o')
 real_logon_not_replayed=$true;reboot_not_executed=$true
 nonclaims=@('SYNTHETIC_BOOT_BRANCH_NE_REAL_REBOOT','SHADOW_POLICY_NE_DEPLOYED_TASK','OWNER_LOGIN_NOT_REPLAYED')
}
$out=Join-Path $PSScriptRoot ('postboot_shadow_qa_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')+'.json')
[IO.File]::WriteAllText($out,($receipt|ConvertTo-Json -Depth 9)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
[pscustomobject]@{state=$receipt.state;passed=$pass;total=$checks.Count;receipt=$out;failures=@($checks.Keys|Where-Object {$checks[$_] -ne $true})}|ConvertTo-Json -Depth 5 -Compress
if($pass -ne $checks.Count){exit 2}
