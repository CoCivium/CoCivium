# Read-only R5/R6 shadow gate regression tests.
$ErrorActionPreference='Stop'
$HomeRoot=Split-Path -Parent $MyInvocation.MyCommand.Path
. (Join-Path $HomeRoot 'CoR6ShadowAdapterR1.ps1')
$Source='D:\CoCivium\CoFarm\CoObserve_IsolatedReceiver_20261130_R6'
$Names=@('RECEIVER_ACK_R6.json','FINAL_READBACK_R6.json','RECEIPT_R6.json','ISOLATED_COBAR_PROJECTION_R6.html')
$Before=@{}; foreach($n in $Names){$Before[$n]=Get-CoR6ShadowHash (Join-Path $Source $n)}
$Checks=[ordered]@{}
$main=Get-CoR6ShadowProjection
$Checks.exact_source_pass=($main.state -eq 'PASS_SHADOW_R6_SOURCE__LIVE_R5_NOT_ACKED')
$Checks.isolated_r6_readback=($main.source_acks -eq $true)
$Checks.live_r5_ack_remains_false=($main.live_cobar_r5_ack -eq $false)
$Checks.human_acceptance_remains_false=($main.human_acceptance -eq $false)
$Checks.no_runtime_or_sends=($main.runtime_mutated -eq $false -and $main.external_sends -eq 0 -and $main.new_schedulers -eq 0)
$Checks.four_pinned_objects=($main.evidence.Count -eq 4)
$Checks.utc_output=($main.source_at_utc.EndsWith('+00:00') -and [DateTimeOffset]::Parse($main.source_at_utc).Offset.TotalMinutes -eq 0)
$Checks.historical_has_age=($main.source_age_seconds -gt 0 -and $main.meaning.Contains('historical'))
$Checks.no_fake_currentness=($main.state -notmatch 'CURRENT|LIVE_R5_ACKED')
$future=Get-CoR6ShadowProjection -Now ([DateTimeOffset]::Parse('2026-11-29T01:00:00+00:00'))
$Checks.future_evidence_rejected=($future.state -eq 'HOLD_SOURCE_NOT_VERIFIED' -and $future.error -eq 'SOURCE_FROM_FUTURE')
$missing=Get-CoR6ShadowProjection -Root (Join-Path $HomeRoot '_nonexistent_receiver')
$Checks.missing_receiver_rejected=($missing.state -eq 'HOLD_SOURCE_NOT_VERIFIED' -and $missing.error -eq 'MISSING_SOURCE_FILE')
$fixture=Join-Path $HomeRoot ('fixtures_' + [Guid]::NewGuid().ToString('N'))
[void][IO.Directory]::CreateDirectory($fixture)
foreach($n in $Names){[IO.File]::Copy((Join-Path $Source $n),(Join-Path $fixture $n),$false)}
[IO.File]::AppendAllText((Join-Path $fixture 'RECEIVER_ACK_R6.json'),[Environment]::NewLine+'TAMPER')
$attack=Get-CoR6ShadowProjection -Root $fixture
$Checks.tampered_ack_rejected=($attack.state -eq 'HOLD_SOURCE_NOT_VERIFIED' -and $attack.error -eq 'PIN_MISMATCH')
foreach($n in $Names){$Checks['source_unchanged_'+$n]=((Get-CoR6ShadowHash (Join-Path $Source $n)) -eq $Before[$n])}
$NumberPass=@($Checks.Values | Where-Object { $_ -eq $true }).Count
$Result=[ordered]@{
 schema='CoCivium.CoBarR5.CoObserveR6.ShadowQA.R1'
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 state=if($NumberPass -eq $Checks.Count){'PASS_BOUNDED_SOURCE_ADAPTER_SHADOW'}else{'HOLD_SHADOW_QA'}
 tests=$Checks
 passed=$NumberPass
 total=$Checks.Count
 source_scope='EXACT_LOCAL_R6_ONLY'
 receiver_origin='TEST_PROCESS_NOT_LIVE_COBAR_R5'
 original_r5_source_mutated=$false
 incumbent_r5_runtime_mutated=$false
 new_scheduler=$false
 external_sends=0
 isolated_r6_source_readback=$main.source_acks
 live_cobar_r5_receiver_ack=$false
 ux_state='UX_ACCEPTANCE_UNPROVEN'
 next_deed='ELECT_EXISTING_LIVE_R5_OWNER_FOR_READ_ONLY_SOURCE_ADAPTER_WITH_ROLLBACK'
 nonclaims=@(
  'LOCAL_IS_NOT_LANDED','VALIDATION_IS_NOT_ACCEPTANCE',
  'NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF',
  'NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE',
  'HASHING_IS_NOT_SEMANTIC_INGESTION','DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY'
 )
}
$Output=Join-Path $HomeRoot ('ShadowQA_R1_'+ [DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')+'.json')
$Json=$Result|ConvertTo-Json -Depth 8
if([IO.File]::Exists($Output)){throw 'COLLISION'}
[IO.File]::WriteAllText($Output,$Json+[Environment]::NewLine, [Text.UTF8Encoding]::new($false))
[pscustomobject]@{state=$Result.state;passed=$NumberPass;total=$Checks.Count;qa_path=$Output;
  source_sha256=(Get-CoR6ShadowHash $Output)}|ConvertTo-Json -Compress
if($NumberPass -ne $Checks.Count){exit 2}
