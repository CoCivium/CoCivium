$ErrorActionPreference='Stop'
$root=$PSScriptRoot
$live='D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\renderer_status.json'
$fixture=Join-Path $root 'renderer_status.json'
$candidateHost=Join-Path $root 'Start-CoDesktopR5_R7_PlusCoTrayR1.ps1'
function Digest($path){[Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([IO.File]::ReadAllBytes($path))).ToLowerInvariant()}
if(Test-Path -LiteralPath $fixture){throw 'CANDIDATE_FIXTURE_ALREADY_EXISTS'}
if((Digest $candidateHost) -ne '8319f49ec3b7bc05b9e24ae53811b1b8fbdd79acc2abf8b5e300a7b881151e2a'){throw 'HOST_PIN_CHANGED'}
$raw=[IO.File]::ReadAllBytes($live)
$s=[Text.Encoding]::UTF8.GetString($raw) | ConvertFrom-Json
if($s.schema -ne 'CoCivium.CoDesktop.RendererObservation.v1' -or $s.pid -ne 59440){throw 'LIVE_STATUS_IDENTITY_CHANGED'}
$age=([DateTimeOffset]::UtcNow-[DateTimeOffset]::Parse([string]$s.observed_at)).TotalSeconds
if($age -lt -10 -or $age -gt 75){throw 'SOURCE_SAMPLE_STALE_AT_PREFLIGHT'}
$w=[IO.File]::Open($fixture,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try{$w.Write($raw,0,$raw.Length);$w.Flush($true)}finally{$w.Dispose()}
$passed=0;$count=0;$failure=$null;$status=$null
try{
  $result=& pwsh -NoLogo -NoProfile -STA -NonInteractive -File $candidateHost -WorkPadTestOnly 2>&1
  $code=$LASTEXITCODE
  $json=($result | Out-String)
  if($code -ne 0){throw "CANARY_WP_EXIT_$code"}
  $status=$json|ConvertFrom-Json
  if($status.schema -ne 'CoBar.NativeWorkPad.SyntheticQA.R3'){throw 'WORKPAD_SCHEMA_CHANGED'}
  if($status.count -ne 15 -or $status.passed -ne 15){throw "WORKPAD_REGRESSION_$($status.passed)_OF_$($status.count)"}
  if($status.live_bar_mutated -ne $false -or $status.new_worker -ne $false){throw 'WORKPAD_SIDE_EFFECT'}
  $passed=$status.passed;$count=$status.count
}catch{$failure=$_.Exception.Message}
finally{
 if((Test-Path -LiteralPath $fixture) -and (Digest $fixture) -eq ([Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($raw)).ToLowerInvariant())){
     [IO.File]::Delete($fixture)
 }
}
$r=[ordered]@{schema='CoCivium.CoSingleTray.MenuAdapterNativeWorkPadRegression.R1';
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o');
 state=if($failure){'HOLD_MENU_CANDIDATE_WORKPAD'}else{'PASS_MENU_CANDIDATE_WORKPAD_FRESH_FIXTURE'};
 predecessor_R7_pid=59440;fixture_source_sha256=[Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($raw)).ToLowerInvariant();
 fixture_age_seconds_at_preflight=[Math]::Round($age,2);
 passed=$passed;total=$count;failure=$failure;
 fixture_removed_after_test=(-not (Test-Path -LiteralPath $fixture));
 candidate_source_sha256=Digest $candidateHost; live_native_host_started=$false; live_R7_mutated=$false;
 windows_task_mutated=$false; new_notifyicon=$false; external_sends=0;
 effects='SHADOW_FIXTURE_COPY_THEN_DELETE_OWN_TEMPORARY_ONLY';
 inheritance='LIVE_R7_WORKPAD_SOURCE_TEST_NOT_AUTHORIZED_RUNTIME_ELECTION';
 noclaims=@('FIXTURE_QUA_TEST_NE_PRODUCTION_SOURCE','SOURCE_CANDIDATE_NE_RUNTIME','VALIDATION_IS_NOT_ACCEPTANCE')}
$out=Join-Path $root ('WORKPAD_R1_RECEIPT_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssffffZ')+'.json')
[IO.File]::WriteAllText($out,($r|ConvertTo-Json -Depth 6)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
[pscustomobject]@{state=$r.state;passed=$passed;total=$count;failure=$failure;receipt=$out;fixture_removed=$r.fixture_removed_after_test}|ConvertTo-Json -Compress
if($failure -or -not $r.fixture_removed_after_test){exit 2}
