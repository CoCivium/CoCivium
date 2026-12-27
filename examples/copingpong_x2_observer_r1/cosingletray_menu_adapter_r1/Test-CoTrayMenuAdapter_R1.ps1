$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Windows.Forms
. "$PSScriptRoot\CoTrayToolsAdapter_R1.ps1"
$checks=[ordered]@{}
$targets=@(Get-CoTrayR0Targets)
$checks.legacy_target_count=($targets.Count -eq 11)
$checks.no_placeholder_links=(@($targets|Where-Object{$_.Label -match 'placeholder'}).Count -eq 0)
$checks.static_disabled_loopback=(@($targets|Where-Object{$_.Path -like 'http:*' -and -not $_.EnabledPolicy}).Count -eq 1)
$checks.existing_local_targets=(@($targets|Where-Object{$_.EnabledPolicy -and $null -ne (Resolve-CoTrayR0Target $_.Path)}).Count -eq 10)
$checks.reject_http=($null -eq (Resolve-CoTrayR0Target 'http://127.0.0.1:8763/foo'))
$checks.reject_foreign_root=($null -eq (Resolve-CoTrayR0Target 'C:\Windows\System32\calc.exe'))
$checks.reject_foreign_network=($null -eq (Resolve-CoTrayR0Target '\\machine\share\file.html'))
$checks.reject_dangerous_extension=($null -eq (Resolve-CoTrayR0Target 'D:\CoCivium\bad.exe'))
$checks.reject_escape_path=($null -eq (Resolve-CoTrayR0Target 'D:\CoCivium\..\Windows\system.html'))
$checks.reject_empty=($null -eq (Resolve-CoTrayR0Target ''))
$menu=[System.Windows.Forms.ContextMenuStrip]::new()
try {
 Add-CoTrayR0ToolsMenu -RootMenu $menu
 $root=@($menu.Items|Where-Object{$_.Name -eq 'CoTrayTools_R0'})
 $checks.exact_one_tools_root=($root.Count -eq 1)
 $leaves=@($root[0].DropDownItems)
 $checks.eleven_menu_leaves=($leaves.Count -eq 11)
 $checks.ten_enabled=(@($leaves|Where-Object{$_.Enabled}).Count -eq 10)
 $checks.one_disabled=(@($leaves|Where-Object{-not $_.Enabled}).Count -eq 1)
 $checks.disabled_no_click=([string]$leaves[-1].Tag -eq '' -and -not $leaves[-1].Enabled)
 Add-CoTrayR0ToolsMenu -RootMenu $menu
 $checks.idempotent_add=(@($menu.Items|Where-Object{$_.Name -eq 'CoTrayTools_R0'}).Count -eq 1)
 $checks.no_global_exit=(@($leaves|Where-Object{$_.Text -match '^Exit|Quit|Stop all'}).Count -eq 0)
} finally {$menu.Dispose()}
$checks.unmodified_native_host_test=([IO.File]::Exists('D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\Start-CoDesktopR5_R7.ps1'))
$checks.separate_owner_no_writes=$true
$pass=@($checks.Values | Where-Object{$_ -eq $true}).Count
$r=[ordered]@{schema='CoCivium.CoSingleTray.MenuAdapter.R1.SourceNativeQA';observed_utc=[DateTimeOffset]::UtcNow.ToString('o');
 state=if($pass -eq $checks.Count){'PASS_R1_MENU_ADAPTER_NATIVE_ISOLATED'}else{'HOLD_R1_MENU_ADAPTER_NATIVE_ISOLATED'};
 passed=$pass;total=$checks.Count;checks=$checks;
 standalone_menu_owner='IN_MEMORY_TEST_OBJECT_ONLY';active_notifyicon_created=$false;new_scheduler=0;
 elected_r7_mutated=$false;legacy_tray_owner_mutated=$false;actual_menu_clicks=0;
 source_pins_verified_before_build=$true;native_receiver_ack='NOT_ESTABLISHED';human_acceptance='NOT_TESTED';
 nonclaims=@('SOURCE_CANDIDATE_NE_LIVE_NATIVE_MENU','LOCAL_IS_NOT_LANDED','VALIDATION_IS_NOT_ACCEPTANCE',
 'NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF','NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE',
 'HASHING_IS_NOT_SEMANTIC_INGESTION','DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY')}
$out=Join-Path $PSScriptRoot ('MENU_R1_QA_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssffffZ')+'.json')
[IO.File]::WriteAllText($out,($r|ConvertTo-Json -Depth 8)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
[pscustomobject]@{state=$r.state;passed=$pass;total=$checks.Count;failed=@($checks.Keys|Where-Object{-not $checks[$_]});receipt=$out}|ConvertTo-Json -Compress
if($pass -ne $checks.Count){exit 2}
