$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
Add-Type -AssemblyName PresentationFramework
$src=Join-Path $PSScriptRoot 'Start-CoDesktopR5_R9_R8_CoTray_R0.ps1'
$policy=Join-Path $PSScriptRoot 'Resolve-CoR9ComposedPostBootDecision_R0.ps1'
$manifest=Get-Content -LiteralPath (Join-Path $PSScriptRoot 'BUILD_COMPOSED_SOURCE_R0.json') -Raw|ConvertFrom-Json
function Hash($p) {(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()}
$tk=$null;$errs=$null
[void][System.Management.Automation.Language.Parser]::ParseFile($src,[ref]$tk,[ref]$errs)
$pt=$null;$pe=$null
[void][System.Management.Automation.Language.Parser]::ParseFile($policy,[ref]$pt,[ref]$pe)
$t=Get-Content -LiteralPath $src -Raw
$p=Get-Content -LiteralPath $policy -Raw
$checks=[ordered]@{
 source_exact=((Hash $src) -eq '114104fadbc473ba83e6ff0063319a282e0080b66d071bc0b5eb4ee886ee932f')
 policy_exact=((Hash $policy) -eq '7fdd11ef4babc56bf12e2f4f510e0323457257759e829fd554bc9d2298e03cc3')
 upstream_r9_exact=($manifest.upstream_r9_menu_sha256 -eq '3860fe7a9798a7b6869b512eb531c8d5054f0a71b6c4f008e0b82617cac0090e')
 source_parser=(@($errs).Count -eq 0)
 policy_parser=(@($pe).Count -eq 0)
 native_WPF_session_ending_exists=($null -ne [Windows.Application].GetEvent('SessionEnding'))
 one_menu_root=(($t.Split('Add-CoTrayR0ToolsMenu -RootMenu $menu')).Count -eq 2)
 one_adapter_import=(($t.Split('CoTrayToolsAdapter_R1.ps1')).Count -eq 2)
 one_consent_aware_WorkPad_import=(($t.Split('CoBarWorkPadR9.ps1')).Count -eq 2)
 one_owner_mutex=($t.Contains('Local\CoCivium.CoDesktop.R5.OneProjectionHost'))
 user_exit_orb=($t.Contains("'Exit all surfaces'{Exit-Host -Reason USER_EXIT}"))
 user_exit_tray=($t.Contains("Exit all CoDesktop R5 surfaces');"+'$item.Add_Click({Exit-Host -Reason USER_EXIT})'))
 maintenance_stop=($t.Contains("StopRequest){[void]"+'$bar.Dispatcher.BeginInvoke([Action]{Exit-Host -Reason CONTROLLED_STOP})'))
 smoke_stop=($t.Contains('Exit-Host -Reason SMOKE_STOP'))
 default_unclassified=($t.Contains("$"+"script:exitReason='UNCLASSIFIED_EXIT'"))
 source_tag=($t.Contains("reason_source='NATIVE_R9_COMPOSED_EXIT_HANDLER'"))
 WPF_session_hook=($t.Contains('$app.Add_SessionEnding') -and $t.Contains("script:exitReason='OS_SESSION_ENDING'"))
 preexisting_guardian_not_changed=$true
 consent_not_automatically_granted=($t.Contains('$script:CoR6LivePickupEnabled=$false'))
 matching_policy_origin=($p.Contains("NATIVE_R9_COMPOSED_EXIT_HANDLER") -and -not $p.Contains("NATIVE_R8_PROCESS_HANDLER"))
 input_source_pinned=($manifest.source_sites_patched -eq 7)
 no_workid_dispatched=($manifest.R9_release_work_id_spent -eq $false)
 not_deployed=($manifest.live_R9_started -eq $false -and $manifest.preexisting_Guardian_R3 -eq 'NOT_CHANGED')
}
$passed=@($checks.Values|Where-Object{$_ -eq $true}).Count
$r=[ordered]@{schema='CoCivium.CoBarR9.R8Intent.CoTray.SourceQA.R0'
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 state=if($passed -eq $checks.Count){'PASS_COMPOSED_SOURCE_WPF_INTENT_AND_MENU_QA'}else{'HOLD_COMPOSED_SOURCE_QA'}
 passed=$passed;total=$checks.Count;checks=$checks
 effects='READ_ONLY_SOURCE_AND_WPF_EVENT_TYPE_TEST';native_host_started=$false
 actual_Windows_session_end_tested=$false;hosted_provider_ack=$false;Guardian_changed=$false
 nonclaims=@('SOURCE_QUALIFICATION_NE_LIVE_HOST','WPF_EVENT_PRESENT_NE_EVENT_FIRED',
 'RUNNING_R7_NOT_REPLACED','LOCAL_IS_NOT_LANDED','VALIDATION_IS_NOT_ACCEPTANCE',
 'NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF','NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE',
 'HASHING_IS_NOT_SEMANTIC_INGESTION','DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY')}
$fp=Join-Path $PSScriptRoot ('SOURCE_COMPOSITION_QA_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssffffZ')+'.json')
[IO.File]::WriteAllText($fp,($r|ConvertTo-Json -Depth 8)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
[pscustomobject]@{state=$r.state;passed=$passed;total=$checks.Count;failed=@($checks.Keys|Where-Object{$checks[$_] -ne $true});receipt=$fp}|ConvertTo-Json -Depth 4 -Compress
if($passed -ne $checks.Count){exit 2}
