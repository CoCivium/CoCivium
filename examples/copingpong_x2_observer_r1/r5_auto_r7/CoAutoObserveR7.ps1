# CoAutoObserve R7: one elected R5 native refresh loop, no added scheduler.
function Invoke-CoAutoObserveR7 {
    param([bool]$Enabled=$false,
          [string]$Root='D:\CoCivium\CoFarm\CoObserve_IsolatedReceiver_20261130_R6')
    $obs=[ordered]@{state='NOT_QUALIFIED';check_utc=[DateTimeOffset]::UtcNow.ToString('o');
       source_observed_utc=$null;source_age_seconds=$null;ack_sha256=$null;
       local_receiver_pid=$PID;scope='HISTORICAL_R6_ONLY';error=$null;
       new_scheduler=0;external_sends=0;human_input=0}
    try {
        $adapter='D:\CoCivium\CoFarm\CoDesktop\CoBarR5_CoObserveR6_ShadowAdmission_20261130_R0\CoR6ShadowAdapterR1.ps1'
        if(-not [IO.File]::Exists($adapter)){throw 'MISSING_SOURCE_ADAPTER'}
        . $adapter
        $r6=Get-CoR6ShadowProjection -Root $Root
        if($r6.state -ne 'PASS_SHADOW_R6_SOURCE__LIVE_R5_NOT_ACKED'){throw ('R6_SOURCE_HOLD_'+[string]$r6.error)}
        $obs.source_observed_utc=$r6.source_at_utc
        $obs.source_age_seconds=$r6.source_age_seconds
        if(-not $Enabled){
            $obs.state='SHADOW_SOURCE_VALID__NO_RECEIVER_ACK'
            return [pscustomobject]$obs
        }
        $p=Write-CoR6NativeReadproof -Source $r6
        if($p.receiver_pid -ne $PID -or $p.work_id -ne 'CoObserve.IsolatedReceiver.20261130.R6'){
            throw 'R5_RECEIPT_IDENTITY'
        }
        $receipt=Join-Path $PSScriptRoot ('r5_r6_receiver_ack_'+[string]$PID+'.json')
        if(-not [IO.File]::Exists($receipt)){throw 'R5_RECEIPT_MISSING'}
        $ackhash=Get-CoBarWorkDigest $receipt
        $obs.ack_sha256=$ackhash
        $obs.state='PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER'
        return [pscustomobject]$obs
    } catch {
        $obs.state='HOLD_SOURCE_OR_RECEIVER'
        $obs.error=$_.Exception.Message
        return [pscustomobject]$obs
    }
}
