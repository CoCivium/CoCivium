$ErrorActionPreference='Stop'
Add-Type -AssemblyName PresentationFramework,PresentationCore,WindowsBase,System.Windows.Forms
. "$PSScriptRoot\CoBarWorkPadR7.ps1"
. "$PSScriptRoot\CoAutoObserveR7.ps1"
$script:CoR6LivePickupEnabled=$false
$checks=[ordered]@{}
$baseline=@(Get-ChildItem -LiteralPath $PSScriptRoot -Filter 'r5_r6_receiver_ack_*.json' -File -ErrorAction SilentlyContinue).Count
$shadow=Invoke-CoAutoObserveR7 -Enabled $false
$checks.qualified_shadow=($shadow.state -eq 'SHADOW_SOURCE_VALID__NO_RECEIVER_ACK' -and $shadow.ack_sha256 -eq $null)
$checks.utc_normalized=([DateTimeOffset]::Parse($shadow.source_observed_utc).Offset.TotalMinutes -eq 0)
$checks.source_historical=($shadow.source_age_seconds -gt 0)
$checks.no_scheduler=($shadow.new_scheduler -eq 0 -and $shadow.external_sends -eq 0 -and $shadow.human_input -eq 0)
$missing=Invoke-CoAutoObserveR7 -Enabled $false -Root (Join-Path $PSScriptRoot 'nonexistent_r6')
$checks.missing_source_rejected=($missing.state -eq 'HOLD_SOURCE_OR_RECEIVER')
$source='D:\CoCivium\CoFarm\CoObserve_IsolatedReceiver_20261130_R6'
$fixture=Join-Path $PSScriptRoot ('test_fixture_'+[Guid]::NewGuid().ToString('N'))
[void][IO.Directory]::CreateDirectory($fixture)
foreach($n in @('RECEIVER_ACK_R6.json','FINAL_READBACK_R6.json','RECEIPT_R6.json','ISOLATED_COBAR_PROJECTION_R6.html')){
 [IO.File]::Copy((Join-Path $source $n),(Join-Path $fixture $n),$false)
}
[IO.File]::AppendAllText((Join-Path $fixture 'RECEIVER_ACK_R6.json'),'TAMPER')
$tampered=Invoke-CoAutoObserveR7 -Enabled $true -Root $fixture
$checks.tamper_rejected=($tampered.state -eq 'HOLD_SOURCE_OR_RECEIVER' -and $tampered.ack_sha256 -eq $null)
$checks.no_ack_created_by_test=(@(Get-ChildItem -LiteralPath $PSScriptRoot -Filter 'r5_r6_receiver_ack_*.json' -File -ErrorAction SilentlyContinue).Count -eq $baseline)
$native=Test-CoBarWorkPad
$checks.workpad_test_pass=($native.passed -eq $native.count -and $native.count -eq 15)
$checks.workpad_no_live_effect=($native.live_bar_mutated -eq $false -and $native.new_worker -eq $false -and $native.new_scheduler -eq $false)
$checks.no_pretend_live_state=($shadow.state -ne 'PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER')
$pass=@($checks.Values | Where-Object {$_ -eq $true}).Count
$proof=[ordered]@{schema='CoCivium.CoBarR5.AutoObserveR7.ShadowQA.R0';
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o');
 state=if($pass -eq $checks.Count){'PASS_AUTO_R7_SHADOW_TESTS'}else{'HOLD_R7_SHADOW_TESTS'};
 passed=$pass;total=$checks.Count;checks=$checks;
 test_process_pid=$PID;new_schedulers=0;external_sends=0;live_r5_changed=$false;
 claimed_current_work=$false;source_kind='HISTORICAL_R6_ONLY';
 nonclaims=@('TEST_PASS_NE_LIVE_R7','NO_CROSS_VENDOR_DISPATCH','NO_COEX_CANON')}
$path=Join-Path $PSScriptRoot ('auto_r7_shadow_qa_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')+'.json')
if([IO.File]::Exists($path)){throw 'QA_COLLISION'}
[IO.File]::WriteAllText($path,($proof|ConvertTo-Json -Depth 7)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
[pscustomobject]@{state=$proof.state;passed=$pass;total=$checks.Count;path=$path}|ConvertTo-Json -Compress
if($pass -ne $checks.Count){exit 2}
