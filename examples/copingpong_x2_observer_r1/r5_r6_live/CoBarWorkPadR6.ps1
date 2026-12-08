# CoBar R5 WorkPad R3: staged read-only CoObserve R6 source command | deterministic read-only native input; no new worker or task.
# Accepted input verbs are status, work, proof, observe and help.
$script:CoBarR5StatusSource = Join-Path $PSScriptRoot 'renderer_status.json'
if(-not [IO.File]::Exists($script:CoBarR5StatusSource)) { $script:CoBarR5StatusSource = 'D:\CoCivium\CoFarm\CoDesktop\20261020_CoDesktopR5_HumanBrief\renderer_status.json' }
$script:CoBarR5WorkReceipt = 'D:\CoCivium\CoFarm\CoDesktop\CoBar_FirstInputToWorkID_20261129_R0\CoBar_OneShot_Receiver_Receipt.json'
$script:CoBarR5WorkPin = '285c7877f9b83f88a663558aa5dd495bfe009d439c18c70f5db0c3a1fa29f808'
$script:CoBarR5Grounding = 'D:\CoCivium\CoFarm\CoDesktop\CoSessionRoom_R1_Visible_20261130\room-semantic-grounding.json'
$script:CoBarR5GroundingPin = '6af6e0438a4a7dc5ae432924902e061b4e798ec40e9ff3dc7032554b257c0f64'
function Get-CoBarWorkDigest([string]$Path) {
    if(-not [IO.File]::Exists($Path)){throw 'MISSING_SOURCE'}
    [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([IO.File]::ReadAllBytes($Path))).ToLowerInvariant()
}

function Write-CoR6NativeReadproof {
    param($Source)
    if($Source.state -ne 'PASS_SHADOW_R6_SOURCE__LIVE_R5_NOT_ACKED' -or $Source.source_acks -ne $true -or $Source.evidence.Count -ne 4){throw 'NOT_QUALIFIED_R6'}
    $ack=Join-Path $PSScriptRoot ('r5_r6_receiver_ack_'+[string]$PID+'.json')
    $pin=(Get-CoBarWorkDigest 'D:\CoCivium\CoFarm\CoObserve_IsolatedReceiver_20261130_R6\RECEIVER_ACK_R6.json')
    if($pin -ne '84b0a890e7f7aa4bb3a8f8fcc3363338d576a108886ec5d9d31c4b9fbef4ac3a'){throw 'ACK_SOURCE_CHANGED'}
    if([IO.File]::Exists($ack)){
        $old=Get-Content -LiteralPath $ack -Raw | ConvertFrom-Json
        if($old.receiver_pid -ne $PID -or $old.source_ack_sha256 -ne $pin -or $old.work_id -ne 'CoObserve.IsolatedReceiver.20261130.R6'){throw 'RECEIPT_COLLISION'}
        return $old
    }
    $record=[ordered]@{
       schema='CoCivium.CoBarR5.NativeWorkPad.ExactLocalR6Readproof.R0'
       observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
       work_id='CoObserve.IsolatedReceiver.20261130.R6'
       receiver_identity='CoBarR5.WorkPad.R4.LocalX2'
       receiver_pid=$PID
       source_ack_sha256=$pin
       source_observed_utc=$Source.source_at_utc
       source_age_seconds=$Source.source_age_seconds
       source_file_hashes=@($Source.evidence)
       source_semantic_scope='HISTORICAL_ISOLATED_R6_TEST_RESULT'
       local_pickup_state='R5_NATIVE_WORKPAD_EXACT_SOURCE_READPROOF'
       receiver_is_live_process=$true
       source_quality='HISTORICAL_ONLY'
       host_currentness_ack='NOT_ESTABLISHED'
       user_acceptance=$false
       external_sends=0
       new_scheduler=0
       nonclaims=@('R5_LOCAL_WORKPAD_READPROOF_NE_COEX','R6_HISTORY_NE_CURRENT_WORKER_HEALTH','NATIVE_VIEW_NE_USER_ACCEPTANCE','NO_CROSS_VENDOR_SESSION_INTEGRATION')
    }
    $raw=($record|ConvertTo-Json -Depth 8)+[Environment]::NewLine
    $blob=[Text.Encoding]::UTF8.GetBytes($raw)
    $stream=[IO.File]::Open($ack,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
    try{$stream.Write($blob,0,$blob.Length);$stream.Flush($true)}finally{$stream.Dispose()}
    return [pscustomobject]$record
}

function Get-CoBarWorkAnswer {
    param([string]$Text)
    $hold={param($Reason,$Details) [pscustomobject]@{state=$Reason;reply=$Details;authority='NONE';receiver_ack='NOT_ESTABLISHED';sent=$false}}
    if([string]::IsNullOrWhiteSpace($Text)){return (& $hold 'HOLD_EMPTY_REQUEST' 'Enter status, work, proof, or help. No work was dispatched.')}
    if($Text.Length -gt 256){return (& $hold 'HOLD_INPUT_TOO_LONG' 'This read-only pilot accepts at most 256 characters.')}
    $verb=$Text.Trim().ToLowerInvariant()
    try {
        switch($verb) {
            'help' {return (& $hold 'READY_READ_ONLY' 'Commands: status = R5 observation; work = older revoked WorkID; proof = semantic hold; observe = historical isolated R6 readback. No model or provider dispatch.')}
            'status' {
                $j=Get-Content -LiteralPath $script:CoBarR5StatusSource -Raw -ErrorAction Stop | ConvertFrom-Json
                if($j.schema -ne 'CoCivium.CoDesktop.RendererObservation.v1'){throw 'STATUS_SCHEMA_CHANGED'}
                $t=[DateTimeOffset]::Parse([string]$j.observed_at)
                $age=([DateTimeOffset]::UtcNow-$t).TotalSeconds
                if($age -lt -60 -or $age -gt 180){return (& $hold 'HOLD_STALE_R5' 'The R5 observer is not fresh enough. No current receiver state is claimed.')}
                if($j.receiver_ack -ne 'NOT_ESTABLISHED'){return (& $hold 'HOLD_RECEIVER_STATE_CHANGED' 'Unexpected receiver state. Require a separate authorized readproof.')}
                return (& $hold 'OBSERVED_R5_NOT_ACKED' ('R5 source reports visible=' + [string]$j.bar_visible + ', orb=' + [string]$j.orb_visible + ', sample=' + [string]$j.source_freshness + ', receiver ACK not established. Checked age ' + [int]$age + ' seconds.'))
            }
            'work' {
                if((Get-CoBarWorkDigest $script:CoBarR5WorkReceipt) -ne $script:CoBarR5WorkPin){throw 'WORK_RECEIPT_HASH_CHANGED'}
                $j=Get-Content -LiteralPath $script:CoBarR5WorkReceipt -Raw | ConvertFrom-Json
                if($j.schema -ne 'CoBar.BrowserToExistingWorkID.OneShot.R0' -or $j.work_id -ne 'CoPre.ReadyCycle.Synthetic.R0' -or $j.receiver_state -ne 'HELD_REVOKED' -or $j.committed_effects -ne 1){throw 'WORK_RECEIPT_NOT_QUALIFIED'}
                return (& $hold 'HISTORICAL_WORKID_REVOKED' 'CoPre synthetic WorkID: one local SQLite commitment, 9 internal replays suppressed, separate-process readback, now REVOKED. This is historical test evidence, not active work.')
            }
            'observe' {
                $source='D:\CoCivium\CoFarm\CoDesktop\CoBarR5_CoObserveR6_ShadowAdmission_20261130_R0\CoR6ShadowAdapterR1.ps1'
                if(-not [IO.File]::Exists($source)){throw 'R6_ADAPTER_MISSING'}
                . $source
                $r6=Get-CoR6ShadowProjection
                if($r6.state -ne 'PASS_SHADOW_R6_SOURCE__LIVE_R5_NOT_ACKED'){throw 'R6_SOURCE_NOT_QUALIFIED'}
                if($script:CoR6LivePickupEnabled -eq $true) {
                    $p=Write-CoR6NativeReadproof -Source $r6
                    return (& $hold 'R6_PICKED_UP_BY_R5_LOCAL' ('R5 native WorkPad read historical R6 with pinned ACK. WorkID ' + [string]$p.work_id + '. Source age ' + [string]$r6.source_age_seconds + ' seconds. This does not indicate current worker health, cross-vendor routing or human acceptance.'))
                }
                return (& $hold 'R6_ISOLATED_SOURCE_ONLY' ('Historical CoObserve R6: isolated receiver ACK and 17-object readback verified; source age ' + [string]$r6.source_age_seconds + ' seconds. Live R5 has NOT picked up this object. No new work dispatched.'))
            }
            'proof' {
                if((Get-CoBarWorkDigest $script:CoBarR5Grounding) -ne $script:CoBarR5GroundingPin){throw 'GROUNDING_HASH_CHANGED'}
                $j=Get-Content -LiteralPath $script:CoBarR5Grounding -Raw | ConvertFrom-Json
                if($j.semantic_state -ne 'HOLD_UNSUPPORTED_WORKID_HALLUCINATION_PROPAGATED' -or $j.semantic_approval -ne $false -or $j.trusted_source_work_id -ne 'CoRouteSoak.X2.CoAllOwned.20261130.R1'){throw 'GROUNDING_STATE_CHANGED'}
                return (& $hold 'HISTORICAL_CONTENT_HOLD' 'CoSessionRoom completed local model turns, but a wrong WorkID was propagated. Evidence requires content HOLD. No model recommendation accepted for action.')
            }
            default {return (& $hold 'HOLD_NO_ELECTED_RECEIVER' 'Unqualified input was not sent. Current native WorkPad handles status, work, proof, observe and help.')}
        }
    } catch {
        return (& $hold 'HOLD_SOURCE_UNVERIFIED' ('Exact source qualification failed: '+$_.Exception.Message))
    }
}
function New-CoBarWorkPad {
    $w=[Windows.Window]::new();$w.Title='CoBar Work | native X2 source-backed input';$w.Width=820;$w.Height=560
    $w.MinWidth=560;$w.MinHeight=410;$w.Background=[Windows.Media.BrushConverter]::new().ConvertFromString('#101D2B')
    $w.WindowStartupLocation='CenterScreen';$w.ShowInTaskbar=$false;$w.Topmost=$false
    $panel=[Windows.Controls.StackPanel]::new();$panel.Margin='24';$w.Content=$panel
    $title=[Windows.Controls.TextBlock]::new();$title.Text='CoWork / HereNow';$title.FontSize=25;$title.Foreground=[Windows.Media.Brushes]::LightCyan
    $title.Margin='0,0,0,12';[void]$panel.Children.Add($title)
    $description=[Windows.Controls.TextBlock]::new();$description.Text='Native, read-only pilot. Commands: status, work, proof, observe, help. Other requests are held, not dispatched.'
    $description.TextWrapping='Wrap';$description.Foreground=[Windows.Media.Brushes]::LightGray;$description.Margin='0,0,0,12';[void]$panel.Children.Add($description)
    $label=[Windows.Controls.TextBlock]::new();$label.Text='Your request (local only)';$label.Foreground=[Windows.Media.Brushes]::White
    [void]$panel.Children.Add($label)
    $requestBox=[Windows.Controls.TextBox]::new();$requestBox.Name='WorkInput';$requestBox.MaxLength=256;$requestBox.MinHeight=48;$requestBox.FontSize=18
    $requestBox.Text='status';$requestBox.Padding='10,9,10,9';$requestBox.Margin='0,6,0,12'
    [Windows.Automation.AutomationProperties]::SetName($requestBox,'Local work request, source-bound read only')
    [void]$panel.Children.Add($requestBox)
    $buttons=[Windows.Controls.StackPanel]::new();$buttons.Orientation='Horizontal';$buttons.Margin='0,0,0,12'
    $send=[Windows.Controls.Button]::new();$send.Content='Check';$send.Padding='22,10,22,10';$send.MinHeight=44
    $stop=[Windows.Controls.Button]::new();$stop.Content='Stop this input';$stop.Padding='20,10,20,10';$stop.Margin='14,0,0,0';$stop.MinHeight=44
    [Windows.Automation.AutomationProperties]::SetName($send,'Check local source without dispatching')
    [Windows.Automation.AutomationProperties]::SetName($stop,'Stop this input only, not a remote worker')
    [void]$buttons.Children.Add($send);[void]$buttons.Children.Add($stop);[void]$panel.Children.Add($buttons)
    $state=[Windows.Controls.TextBlock]::new();$state.Text='READY_NO_DISPATCH';$state.Foreground=[Windows.Media.Brushes]::LightGreen
    $state.FontSize=17;$state.Margin='0,6,0,8';[void]$panel.Children.Add($state)
    $response=[Windows.Controls.TextBox]::new();$response.IsReadOnly=$true;$response.AcceptsReturn=$true
    $response.TextWrapping='Wrap';$response.VerticalScrollBarVisibility='Auto';$response.MinHeight=150
    $response.Background=[Windows.Media.BrushConverter]::new().ConvertFromString('#172C3C')
    $response.Foreground=[Windows.Media.Brushes]::White;$response.Padding='12';$response.FontSize=16
    $response.Text='No input checked yet. No worker assigned.';[void]$panel.Children.Add($response)
    $controls=@{Input=$requestBox;State=$state;Reply=$response}
    $send.Tag=$controls;$stop.Tag=$controls;$requestBox.Tag=$controls
    $send.Add_Click({param($sender,$e) $c=$sender.Tag;$v=Get-CoBarWorkAnswer -Text $c.Input.Text;$c.State.Text=$v.state;$c.Reply.Text=$v.reply})
    $stop.Add_Click({param($sender,$e) $c=$sender.Tag;$c.Input.Clear();$c.State.Text='LOCAL_INPUT_CANCELED';$c.Reply.Text='Canceled this input only. No worker was running for this request.'})
    $requestBox.Add_KeyDown({param($sender,$e) if($e.Key -eq 'Enter'){$c=$sender.Tag;$v=Get-CoBarWorkAnswer -Text $c.Input.Text;$c.State.Text=$v.state;$c.Reply.Text=$v.reply;$e.Handled=$true}})
    $w.Add_KeyDown({param($sender,$e) if($e.Key -eq 'Escape'){$sender.Hide();$e.Handled=$true}})
    $w.Add_Closing({param($sender,$e) if(-not $script:quitting){$e.Cancel=$true;$sender.Hide()}})
    $w.Tag=@{Input=$requestBox;Check=$send;Stop=$stop;State=$state;Reply=$response}
    return $w
}
function Test-CoBarWorkPad {
    $checks=[ordered]@{}
    $checks.help=(Get-CoBarWorkAnswer 'help').state -eq 'READY_READ_ONLY'
    $checks.status=(Get-CoBarWorkAnswer 'status').state -eq 'OBSERVED_R5_NOT_ACKED'
    $checks.work=(Get-CoBarWorkAnswer 'work').state -eq 'HISTORICAL_WORKID_REVOKED'
    $checks.proof=(Get-CoBarWorkAnswer 'proof').state -eq 'HISTORICAL_CONTENT_HOLD'
    $checks.observe=(Get-CoBarWorkAnswer 'observe').state -eq 'R6_ISOLATED_SOURCE_ONLY'
    $checks.unknown=(Get-CoBarWorkAnswer 'publish now').state -eq 'HOLD_NO_ELECTED_RECEIVER'
    $checks.empty=(Get-CoBarWorkAnswer '').state -eq 'HOLD_EMPTY_REQUEST'
    $checks.oversized=(Get-CoBarWorkAnswer ('x'*257)).state -eq 'HOLD_INPUT_TOO_LONG'
    $view=New-CoBarWorkPad
    $checks.native_window=$view -is [Windows.Window] -and $view.Title.Contains('native X2')
    $checks.keyboard_input=$view.Tag.Input.MaxLength -eq 256 -and $view.Tag.Input.MinHeight -ge 44
    $checks.stop_visible=$view.Tag.Stop.Content -eq 'Stop this input'
    $view.Tag.Input.Text='proof'
    $view.Tag.Check.RaiseEvent([Windows.RoutedEventArgs]::new([Windows.Controls.Primitives.ButtonBase]::ClickEvent))
    $checks.actual_click=$view.Tag.State.Text -eq 'HISTORICAL_CONTENT_HOLD'
    $view.Tag.Input.Text='observe'
    $view.Tag.Check.RaiseEvent([Windows.RoutedEventArgs]::new([Windows.Controls.Primitives.ButtonBase]::ClickEvent))
    $checks.actual_observe_click=$view.Tag.State.Text -eq 'R6_ISOLATED_SOURCE_ONLY'
    $checks.test_does_not_write_ack=($script:CoR6LivePickupEnabled -ne $true)
    $view.Tag.Stop.RaiseEvent([Windows.RoutedEventArgs]::new([Windows.Controls.Primitives.ButtonBase]::ClickEvent))
    $checks.actual_local_stop=$view.Tag.State.Text -eq 'LOCAL_INPUT_CANCELED'
    [pscustomobject]@{schema='CoBar.NativeWorkPad.SyntheticQA.R3';count=$checks.Count;passed=@($checks.Values|Where-Object {$_}).Count;checks=$checks;live_bar_mutated=$false;new_worker=$false;new_scheduler=$false;effects='NONE'}
}
