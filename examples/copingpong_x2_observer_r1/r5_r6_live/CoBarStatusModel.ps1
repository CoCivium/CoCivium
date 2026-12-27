function Get-CoBriefModel {
    param([string]$Path,[DateTimeOffset]$Now=[DateTimeOffset]::UtcNow)
    $m=[ordered]@{schema='CoCivium.CoSpeedo.LocalView.v1'; freshness='Unknown'; headline='Local observations are unavailable'; detail='No current source can be verified.'; observed_at=$null; age_seconds=$null; next_expected=$null; expires=$null; cpu_percent=$null; available_memory_mb=$null; receiver='Unknown'; legacy_receiver_state='Unknown'; cobar_r5_observation_state='NOT_REPORTED'; cobar_r5_receiver_ack='NOT_ESTABLISHED'; source=$Path; source_sample=$null; error=$null}
    try {
        $s=Get-Content -LiteralPath $Path -Raw -ErrorAction Stop | ConvertFrom-Json -DateKind String -ErrorAction Stop
        if($s.schema -ne 'CoAll.CoTimeCurrentnessLatest.v0.4'){throw 'Unsupported observation schema'}
        $observed=[DateTimeOffset]::Parse($s.observed_at_utc,[Globalization.CultureInfo]::InvariantCulture)
        $due=[DateTimeOffset]::Parse($s.next_expected_local,[Globalization.CultureInfo]::InvariantCulture)
        $expires=[DateTimeOffset]::Parse($s.staleness_deadline_local,[Globalization.CultureInfo]::InvariantCulture)
        if($observed -gt $Now.AddSeconds(60)){throw 'Source timestamp is in the future'}
        if($due -le $observed -or $expires -lt $due -or $expires -gt $observed.AddHours(1)){throw 'Invalid observation cadence or deadline'}
        $m.observed_at=$observed.ToString('o'); $m.age_seconds=[Math]::Max(0,[int]($Now-$observed).TotalSeconds)
        $m.next_expected=$due.ToString('o');$m.expires=$expires.ToString('o')
        $m.source_sample=[string]$s.source_sample
        if($Now -gt $expires){$m.freshness='Stale';$m.headline='The last observation has expired';$m.detail='Wait for a new source sample before relying on these measurements.'}
        elseif($Now -gt $due){$m.freshness='Due';$m.headline='The next observation is due';$m.detail='The previous sample is within its stated deadline.'}
        else{$m.freshness='Current';$m.headline='Recent local observations are available';$m.detail='This describes a machine sample, not accepted work or a receiver acknowledgment.'}
        if($null -ne $s.cpu_percent -and [double]$s.cpu_percent -ge 0 -and [double]$s.cpu_percent -le 100){$m.cpu_percent=[double]$s.cpu_percent}
        if($null -ne $s.available_memory_mb -and [double]$s.available_memory_mb -ge 0){$m.available_memory_mb=[double]$s.available_memory_mb}
        $m.receiver=[string]$s.rickbar_receiver_state
        if([string]::IsNullOrWhiteSpace($m.receiver)){$m.receiver='Unknown'}
        $m.legacy_receiver_state=$m.receiver
        $m.cobar_r5_observation_state=if([string]::IsNullOrWhiteSpace([string]$s.cobar_r5_observation_state)){'NOT_REPORTED'}else{[string]$s.cobar_r5_observation_state}
        $m.cobar_r5_receiver_ack=if([string]::IsNullOrWhiteSpace([string]$s.cobar_r5_receiver_ack)){'NOT_ESTABLISHED'}else{[string]$s.cobar_r5_receiver_ack}
        if($m.freshness -in @('Current','Due') -and $m.cobar_r5_observation_state -eq 'VISIBLE_EXACT_SOURCE_AND_PROCESS'){
            $m.headline='CoBar R5 observed; receiver ACK not established'
            $m.detail='The last independent machine sample verified the R5 process and window; this does not prove receiver pickup.'
        }
    } catch { $m.error=$_.Exception.Message }
    [pscustomobject]$m
}
