# CoBar R5 -> CoObserve R6 shadow adapter R1.
# Pure, read-only source check. Does not modify the elected R5 process,
# CoTime feed, native UI, scheduler, network, source files, or ACK state.

function Get-CoR6ShadowHash {
    param([Parameter(Mandatory)][string]$Path)
    if(-not [IO.File]::Exists($Path)) { throw "MISSING_SOURCE_FILE" }
    return [Convert]::ToHexString(
        [Security.Cryptography.SHA256]::HashData(
            [IO.File]::ReadAllBytes($Path)
        )
    ).ToLowerInvariant()
}

function Get-CoR6ShadowProjection {
    param(
        [string]$Root = 'D:\CoCivium\CoFarm\CoObserve_IsolatedReceiver_20261130_R6',
        [DateTimeOffset]$Now = [DateTimeOffset]::UtcNow
    )
    $result=[ordered]@{
        schema='CoCivium.CoBarR5.CoObserveR6.ShadowSourceReader.R0'
        state='HOLD_SOURCE_NOT_VERIFIED'
        work_id='CoObserve.IsolatedReceiver.20261130.R6'
        observed_at_utc=$Now.ToString('o')
        source_at_utc=$null
        source_age_seconds=$null
        source_state='UNKNOWN'
        meaning='R6 has not been qualified as a CoBar WorkPad source.'
        next_safe_action='NONE_FOR_USER'
        source_acks=$false
        live_cobar_r5_ack=$false
        human_acceptance=$false
        runtime_mutated=$false
        external_sends=0
        new_schedulers=0
        authority='SOURCE_SHADOW_ONLY'
        evidence=@()
        error=$null
        nonclaims=@(
            'ISOLATED_R6_ACK_NE_LIVE_R5_ACK',
            'HISTORICAL_SOURCE_NE_CURRENT_HEALTH',
            'SOURCE_ADAPTER_NE_RUNTIME_INTEGRATION',
            'LOCAL_IS_NOT_LANDED',
            'VALIDATION_IS_NOT_ACCEPTANCE',
            'NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF',
            'NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE',
            'HASHING_IS_NOT_SEMANTIC_INGESTION',
            'DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY'
        )
    }
    $expected=@{
        'RECEIVER_ACK_R6.json'='84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a'
        'FINAL_READBACK_R6.json'='c31b1e4f7c9b11df093d134486e492a75edf5e5b6fd39d190400b460ce9592ee'
        'RECEIPT_R6.json'='bfc0db4d36ee1b350d5f480a7e12c689ffbb3bbf355b17c5aed4c83e47a2d3f7'
        'ISOLATED_COBAR_PROJECTION_R6.html'='e3203db8798e37b9798bf6c150076e60fddfbb27801943bec00e60eeebb116b1'
    }
    try {
        foreach($name in @('RECEIVER_ACK_R6.json','FINAL_READBACK_R6.json','RECEIPT_R6.json','ISOLATED_COBAR_PROJECTION_R6.html')){
            $p=Join-Path $Root $name
            $actual=Get-CoR6ShadowHash -Path $p
            if($actual -cne $expected[$name]){ throw 'PIN_MISMATCH' }
            $result.evidence+=@([pscustomobject]@{name=$name;sha256=$actual})
        }
        $a=Get-Content -LiteralPath (Join-Path $Root 'RECEIVER_ACK_R6.json') -Raw -ErrorAction Stop | ConvertFrom-Json
        $f=Get-Content -LiteralPath (Join-Path $Root 'FINAL_READBACK_R6.json') -Raw -ErrorAction Stop | ConvertFrom-Json
        $r=Get-Content -LiteralPath (Join-Path $Root 'RECEIPT_R6.json') -Raw -ErrorAction Stop | ConvertFrom-Json
        if($a.schema -ne 'CoCivium.CoObserve.IsolatedCoBarReceiver.R6') { throw 'SCHEMA_MISMATCH' }
        if($a.work_id -ne $result.work_id -or $r.work_id -ne $result.work_id) { throw 'WORK_ID_MISMATCH' }
        if($a.state -ne 'ISOLATED_RECEIVER_EXACT_SOURCE_PICKUP_AND_PROJECTION') { throw 'SOURCE_PICKUP_NOT_QUALIFIED' }
        if($a.receiver_identity -ne 'CoObserveR6.IsolatedPythonAdapter') { throw 'WRONG_RECEIVER' }
        if($a.live_cobar_r5_ack -ne $false -or $a.independent_human_ack -ne $false) { throw 'UNSUPPORTED_ACK_PROMOTION' }
        if($f.state -ne 'PASS_EXACT_LOCAL_CUSTODY_AND_ISOLATED_RECEIVER_READBACK') { throw 'FINAL_STATE_MISMATCH' }
        if($f.receipt_sha256 -ne $expected['RECEIPT_R6.json']) { throw 'RECEIPT_CHAIN_MISMATCH' }
        if($f.isolated_r6_receiver_pickup -ne $true -or $f.live_cobar_r5_receiver_pickup -ne $false -or $f.independent_human_acceptance -ne $false) { throw 'FINAL_ACK_BOUNDARY' }
        if($f.exact_objects_and_upstream_receipts_checked -ne 17) { throw 'OBJECT_COUNT_MISMATCH' }
        if($r.lifecycle_evidence.r4_to_isolated_r6 -ne 'PICKED_UP_BY_R6_ISOLATED_RECEIVER_EXACT_READPROOF') { throw 'R6_PICKUP_NOT_BOUNDED' }
        if($r.lifecycle_evidence.r4_to_live_cobar_r5 -ne 'NOT_PICKED_UP') { throw 'R5_PICKUP_CLAIM_INVALID' }
        if($a.projected_html_sha256 -ne $expected['ISOLATED_COBAR_PROJECTION_R6.html']) { throw 'HTML_CHAIN_MISMATCH' }
        if($a.source_content_accepted -ne 'R4_SCOPED_TEST_RESULT_ONLY') { throw 'SOURCE_SEMANTIC_SCOPE_CHANGED' }
        $time=[DateTimeOffset]::Parse([string]$a.read_utc,[Globalization.CultureInfo]::InvariantCulture)
        if($time -gt $Now.AddSeconds(60)){throw 'SOURCE_FROM_FUTURE'}
        $result.source_at_utc=$time.ToUniversalTime().ToString('o')
        $result.source_age_seconds=[Math]::Max(0,[int]($Now-$time).TotalSeconds)
        $result.source_acks=$true
        $result.source_state='ISOLATED_R6_READBACK_VERIFIED'
        $result.state='PASS_SHADOW_R6_SOURCE__LIVE_R5_NOT_ACKED'
        $result.meaning='CoObserve R6 independently read the bounded R4 evidence; its isolated receiver ACK and 17-object readback are pinned. The running CoBar R5 has NOT accepted this source. Source is historical, not current health.'
    } catch {
        $result.error=$_.Exception.Message
        $result.meaning='Shadow source qualification HELD. Existing CoBar R5 remains untouched.'
    }
    return [pscustomobject]$result
}
