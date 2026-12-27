param([int]$ExpectedPid)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName UIAutomationClient,UIAutomationTypes
$tree=[System.Windows.Automation.AutomationElement]::RootElement
function Find-Win([string]$Title,[int]$WindowPid,[int]$Wait=65){
    for($n=0;$n -lt $Wait;$n++){
        $items=$tree.FindAll([System.Windows.Automation.TreeScope]::Children,[System.Windows.Automation.Condition]::TrueCondition)
        for($i=0;$i -lt $items.Count;$i++){
            $e=$items.Item($i)
            if($e.Current.ProcessId -eq $WindowPid -and $e.Current.Name -eq $Title){return $e}
        }
        Start-Sleep -Milliseconds 150
    }
    throw ('HOLD_NATIVE_WINDOW_ABSENT_'+$Title)
}
function Find-El($Parent,[string]$Name){
    $a=$Parent.FindAll([System.Windows.Automation.TreeScope]::Descendants,[System.Windows.Automation.Condition]::TrueCondition)
    for($i=0;$i -lt $a.Count;$i++){if($a.Item($i).Current.Name -eq $Name){return $a.Item($i)}}
    throw ('HOLD_CONTROL_ABSENT_'+$Name)
}
function Click($Element){
    $p=$Element.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern)
    ([System.Windows.Automation.InvokePattern]$p).Invoke()
}
function Has-State($Parent,[string]$Name){
    $a=$Parent.FindAll([System.Windows.Automation.TreeScope]::Descendants,[System.Windows.Automation.Condition]::TrueCondition)
    for($i=0;$i -lt $a.Count;$i++){if($a.Item($i).Current.Name -eq $Name){return $true}}
    return $false
}
$bar=Find-Win 'CoCivium CoBar R5' $ExpectedPid
$checks=[ordered]@{native_r5_window_visible=(-not $bar.Current.IsOffscreen);bar_pid_exact=($bar.Current.ProcessId -eq $ExpectedPid)}
$workButton=Find-El $bar 'Work'
$checks.work_button_found=$null -ne $workButton
Click $workButton
$pad=Find-Win 'CoBar Work | native X2 source-backed input' $ExpectedPid
$checks.native_pad_visible=-not $pad.Current.IsOffscreen
$inputEl=Find-El $pad 'Local work request, source-bound read only'
$checkEl=Find-El $pad 'Check local source without dispatching'
$stopEl=Find-El $pad 'Stop this input only, not a remote worker'
$checks.controls_present=($null -ne $inputEl -and $null -ne $checkEl -and $null -ne $stopEl)
Click $checkEl
Start-Sleep -Milliseconds 300
$checks.current_status_honest=Has-State $pad 'OBSERVED_R5_NOT_ACKED'
$val=[System.Windows.Automation.ValuePattern]$inputEl.GetCurrentPattern([System.Windows.Automation.ValuePattern]::Pattern)
$val.SetValue('proof')
Click $checkEl
Start-Sleep -Milliseconds 300
$checks.content_hold_visible=Has-State $pad 'HISTORICAL_CONTENT_HOLD'
$val.SetValue('observe')
Click $checkEl
Start-Sleep -Milliseconds 350
$checks.r6_live_observe_visible=Has-State $pad 'R6_PICKED_UP_BY_R5_LOCAL'
$ackFile=Join-Path $PSScriptRoot ('r5_r6_receiver_ack_'+[string]$ExpectedPid+'.json')
$checks.r6_receiver_receipt_present=Test-Path -LiteralPath $ackFile
if($checks.r6_receiver_receipt_present){
    $ack=Get-Content -LiteralPath $ackFile -Raw | ConvertFrom-Json
    $checks.r6_receiver_receipt_identity=($ack.schema -eq 'CoCivium.CoBarR5.NativeWorkPad.ExactLocalR6Readproof.R0' -and $ack.work_id -eq 'CoObserve.IsolatedReceiver.20261130.R6' -and $ack.receiver_pid -eq $ExpectedPid -and $ack.source_ack_sha256 -eq '84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a' -and $ack.local_pickup_state -eq 'R5_NATIVE_WORKPAD_EXACT_SOURCE_READPROOF')
    $checks.no_silent_success_promotion=($ack.host_currentness_ack -eq 'NOT_ESTABLISHED' -and $ack.user_acceptance -eq $false -and $ack.external_sends -eq 0)
}
else{$checks.r6_receiver_receipt_identity=$false;$checks.no_silent_success_promotion=$false}
Click $stopEl
Start-Sleep -Milliseconds 300
$checks.local_input_stop=Has-State $pad 'LOCAL_INPUT_CANCELED'
$wind=$pad.GetCurrentPattern([System.Windows.Automation.WindowPattern]::Pattern)
([System.Windows.Automation.WindowPattern]$wind).Close()
Start-Sleep -Milliseconds 220
$checks.pad_hide_after_close=$pad.Current.IsOffscreen
$ok=@($checks.Values|Where-Object {$_}).Count -eq $checks.Count
$report=[ordered]@{schema='CoBar.R5.NativeWorkPad.LiveR6UIAR1';observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 pid=$ExpectedPid;state=if($ok){'PASS_CANDIDATE_NATIVE_R5_UIA'}else{'HOLD_NATIVE_R5_UIA'}
 checks=$checks;passed=@($checks.Values|Where-Object {$_}).Count;total=$checks.Count
 no_model_calls=$true;no_hosted_providers=$true;native_bar_owner_pid=$ExpectedPid
 no_automated_worker_dispatch=$true;not_cross_host=$true}
$bytes=[Text.Encoding]::UTF8.GetBytes(($report|ConvertTo-Json -Depth 6)+[Environment]::NewLine)
$destination=Join-Path $PSScriptRoot 'live_r5_r6_uia_receipt_r1.json'
$stream=[IO.File]::Open($destination,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try{$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
$report|ConvertTo-Json -Depth 6
if(-not $ok){exit 2}
