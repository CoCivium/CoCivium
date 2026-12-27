$ErrorActionPreference='Stop'
Add-Type -AssemblyName PresentationFramework
$event=[Windows.Application].GetEvent('SessionEnding')
$tokens=$null
$errors=$null
[void][System.Management.Automation.Language.Parser]::ParseFile((Join-Path $PSScriptRoot 'Start-CoDesktopR5_R8.ps1'),[ref]$tokens,[ref]$errors)
$checks=[ordered]@{
 session_ending_event_exists=($null -ne $event)
 candidate_parses=(@($errors).Count -eq 0)
 real_reboot_not_performed=$true
}
$source=Get-Content -LiteralPath (Join-Path $PSScriptRoot 'Start-CoDesktopR5_R8.ps1') -Raw
$checks.explicit_ui_exit=($source.Contains("Exit-Host -Reason USER_EXIT"))
$checks.stop_request_controlled=($source.Contains("Exit-Host -Reason CONTROLLED_STOP"))
$checks.smoke_stop_controlled=($source.Contains("Exit-Host -Reason SMOKE_STOP"))
$checks.os_session_event=($source.Contains('$app.Add_SessionEnding'))
$checks.default_unknown=($source.Contains("UNCLASSIFIED_EXIT"))
$checks.receiver_module_unchanged=((Get-FileHash (Join-Path $PSScriptRoot 'CoBarWorkPadR7.ps1') -Algorithm SHA256).Hash.ToLowerInvariant() -eq '4ce25aa75c9a34fe4c209625d7504e329f809bc23c1b04c0d1345b9d36a16bf5')
$pass=@($checks.Values|Where-Object {$_ -eq $true}).Count
$qa=[ordered]@{schema='CoCivium.CoBarR8.ExitIntentSourceQualification.R0';state=if($pass -eq $checks.Count){'PASS_R8_SOURCE_SYNTAX_EVENT_AND_INTENT_SITE_CHECKS'}else{'HOLD_R8_SOURCE_QUALIFICATION'};observed_utc=[DateTimeOffset]::UtcNow.ToString('o');passed=$pass;total=$checks.Count;checks=$checks;session_event_type=if($null -ne $event){$event.EventHandlerType.FullName}else{$null};live_owner_changed=$false;new_schedulers=0;reboot_tested=$false}
$out=Join-Path $PSScriptRoot ('R8SourceQA_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssffffZ')+'.json')
[IO.File]::WriteAllText($out,($qa|ConvertTo-Json -Depth 6)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
[pscustomobject]@{state=$qa.state;passed=$pass;total=$checks.Count;event=$qa.session_event_type;path=$out}|ConvertTo-Json -Compress
if($pass -ne $checks.Count){exit 2}
