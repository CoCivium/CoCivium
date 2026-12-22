param([switch]$ShowBrief,[switch]$ValidateOnly,[int]$SmokeSeconds=0,[switch]$CapturePreview,[switch]$WorkPadTestOnly)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName PresentationFramework,PresentationCore,WindowsBase,System.Windows.Forms,System.Drawing
. "$PSScriptRoot\CoBarStatusModel.ps1"
Add-Type -Path "$PSScriptRoot\CoDockNative.cs"
. "$PSScriptRoot\CoBarWorkPadR9.ps1"
. "$PSScriptRoot\CoAutoObserveR7.ps1"
. "$PSScriptRoot\CoTrayToolsAdapter_R1.ps1"
$script:CoR6LivePickupEnabled=$false
if($WorkPadTestOnly){$script:CoBarR5StatusSource='D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\renderer_status.json';$res=Test-CoBarWorkPad;$res|ConvertTo-Json -Depth 5;if($res.passed -ne $res.count){exit 2}else{exit 0}}
if($ValidateOnly){'SOURCE_LOAD_OK';exit 0}
$script:CoR6LivePickupEnabled=$true
$created=$false
$mutex=[Threading.Mutex]::new($true,'Local\CoCivium.CoDesktop.R5.OneProjectionHost',[ref]$created)
if(-not $created){$mutex.Dispose();$existing=[CoDockNative]::FindBar();if($existing -ne [IntPtr]::Zero){[void][CoDockNative]::PostMessage($existing,[CoDockNative]::ShowRequest,[IntPtr]::Zero,[IntPtr]::Zero)};'ALREADY_RUNNING_NO_SECOND_HOST';exit 0}
$source='D:\CoCivium\W09\cotime\currentness_latest_v0_4.json'
$script:quitting=$false;$script:app=$null;$script:tray=$null;$script:timer=$null;$script:hwnd=[IntPtr]::Zero;$script:model=$null
function Brush($color){[Windows.Media.BrushConverter]::new().ConvertFromString($color)}
function Text($value,$size=16,$color='#D4DEEA'){$t=[Windows.Controls.TextBlock]::new();$t.Text=$value;$t.FontSize=$size;$t.Foreground=Brush $color;$t.TextWrapping='Wrap';$t.Margin='0,4,0,4';$t}
function Button($label){$b=[Windows.Controls.Button]::new();$b.Content=$label;$b.Padding='14,8';$b.Margin='4';$b.MinHeight=38;$b.Background=Brush '#20374A';$b.Foreground=Brush '#F1F7FB';$b.BorderBrush=Brush '#536F83';[Windows.Automation.AutomationProperties]::SetName($b,$label);$b}
function Load-Xaml([string]$xml){$reader=[Xml.XmlNodeReader]::new([xml]$xml);[Windows.Markup.XamlReader]::Load($reader)}
try {
    $script:app=[Windows.Application]::new();$app.ShutdownMode='OnExplicitShutdown'
    $script:bar=[Windows.Window]::new();$bar.Title='CoCivium CoBar R5';$bar.WindowStyle='None';$bar.ResizeMode='NoResize';$bar.ShowInTaskbar=$false;$bar.ShowActivated=$false;$bar.Topmost=$true;$bar.Width=1200;$bar.Height=86;$bar.Left=0;$bar.Top=0;$bar.Background=Brush '#0C1824'
    $bg=[Windows.Controls.Grid]::new();$bg.Margin='18,5';$bar.Content=$bg
    foreach($h in @(48,28)){$r=[Windows.Controls.RowDefinition]::new();$r.Height=[Windows.GridLength]::new($h);[void]$bg.RowDefinitions.Add($r)}
    $row=[Windows.Controls.StackPanel]::new();$row.Orientation='Horizontal';[void]$bg.Children.Add($row)
    $brand=Text 'CoAll  /  Here' 22 '#8BE0D2';$brand.Margin='8,6,24,0';[void]$row.Children.Add($brand)
    $workButton=Button 'Work';$briefButton=Button 'Morning brief';$mapButton=Button 'CoMap';$eyesButton=Button 'Evidence';$zonesButton=Button 'PowerToys';$popButton=Button 'Why this status?';$hideButton=Button 'Hide bar'
    foreach($b in @($workButton,$briefButton,$mapButton,$eyesButton,$zonesButton,$popButton,$hideButton)){[void]$row.Children.Add($b)}
    $barStatus=Text 'Reading local observations…' 14 '#E8C68C';$barStatus.Margin='16,9,0,0';[void]$row.Children.Add($barStatus)
    $barDetail=Text 'One local view · open the brief for context' 13 '#A6B9CC';[Windows.Controls.Grid]::SetRow($barDetail,1);[void]$bg.Children.Add($barDetail)
    $script:brief=Load-Xaml @'
<Window xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml" Title="CoSpeedo · Your morning" Width="1160" Height="820" MinWidth="760" MinHeight="540" WindowStartupLocation="CenterScreen" Background="#0B1521" Foreground="#E6EDF5" ShowActivated="False">
 <Window.Resources>
  <Style TargetType="TextBlock"><Setter Property="TextWrapping" Value="Wrap"/><Setter Property="Foreground" Value="#E6EDF5"/><Setter Property="FontSize" Value="17"/><Setter Property="Margin" Value="0,6,0,6"/></Style>
  <Style TargetType="TabItem"><Setter Property="Padding" Value="16,10"/><Setter Property="FontSize" Value="15"/></Style>
  <Style TargetType="Expander"><Setter Property="Foreground" Value="#E6EDF5"/><Setter Property="Margin" Value="0,12"/><Setter Property="FontSize" Value="17"/></Style>
 </Window.Resources>
 <DockPanel Margin="30,22">
  <StackPanel DockPanel.Dock="Top">
   <TextBlock Text="CoSpeedo / X2" FontSize="16" Foreground="#8BE0D2"/>
   <TextBlock Text="Your morning, with room to look closer." FontSize="32" FontWeight="SemiBold"/>
   <TextBlock x:Name="FreshLine" Foreground="#E8C68C" Text="Checking the local observation…"/>
  </StackPanel>
  <TextBlock DockPanel.Dock="Bottom" FontSize="13" Foreground="#A6B9CC" Text="X2 local observations · the daily digest covers wider work · Esc hides this brief · tray menu restores or exits"/>
  <TabControl x:Name="Tabs" Margin="0,14,0,12" Background="#0B1521" BorderBrush="#314558">
   <TabItem Header="Morning"><ScrollViewer VerticalScrollBarVisibility="Auto"><StackPanel Margin="22,14">
    <Border Background="#142C37" CornerRadius="12" Padding="20,12" Margin="0,0,0,12"><StackPanel><TextBlock Text="What changed" Foreground="#8BE0D2" FontWeight="SemiBold"/><TextBlock x:Name="Changed" Text="Reading the most recent machine sample…"/></StackPanel></Border>
    <Border Background="#242839" CornerRadius="12" Padding="20,12" Margin="0,0,0,12"><StackPanel><TextBlock Text="What needs attention" Foreground="#D3BEF4" FontWeight="SemiBold"/><TextBlock x:Name="Attention"/><TextBlock Text="Nothing you need to do for this observation view." FontSize="14" Foreground="#B6C7D7"/></StackPanel></Border>
    <Border Background="#16273B" CornerRadius="12" Padding="20,12"><StackPanel><TextBlock Text="What happens next" Foreground="#A7C9F4" FontWeight="SemiBold"/><TextBlock Text="The view checks the existing local feed every 15 seconds. Its producer expects a new sample roughly every ten minutes. Open Evidence to see the source and its deadline."/></StackPanel></Border>
    <Expander Header="One useful loop: intent → action → result → feedback"><TextBlock Text="You ask for an understandable desktop. The local host reads one observation payload, presents it as this brief, a glance bar, and an orb, then lets you record whether the view helps. Feedback is a local record; it does not authorize deployment or prove improvement."/></Expander>
    <TextBlock x:Name="DeltaLine" FontSize="14" Foreground="#A6B9CC"/>
   </StackPanel></ScrollViewer></TabItem>
   <TabItem Header="CoMap"><ScrollViewer VerticalScrollBarVisibility="Auto"><StackPanel Margin="22,14">
    <TextBlock Text="One fact, several useful views" FontSize="25" Foreground="#8BE0D2"/>
    <TextBlock Text="INPUT  /  Existing local sample → a freshness check"/>
    <TextBlock Text="PAYLOAD  /  Timestamp, measurements, deadline, receiver claim and source"/>
    <TextBlock Text="VIEWS  /  CoBar gives a glance · CoOrb opens focus · CoSpeedo explains · CoPop answers why · CoEyes exposes evidence"/>
    <TextBlock Text="FEEDBACK  /  Your usefulness report → a bounded improvement to evaluate"/>
    <Expander Header="The golden braid"><TextBlock Text="Intent, action and feedback remain connected by evidence. A prettier projection does not strengthen its source. CoMack separates sending, receiving and acknowledgment; this observation feed supplies none of those proofs."/></Expander>
    <Expander Header="Across substrates"><TextBlock Text="This runtime is a Windows desktop view. The portable model can also support a text brief or another renderer. Email, browser, mobile and spatial views have not been connected to this live host."/></Expander>
   </StackPanel></ScrollViewer></TabItem>
   <TabItem Header="Evidence"><ScrollViewer VerticalScrollBarVisibility="Auto"><StackPanel Margin="22,14">
    <TextBlock Text="Look through the claim" FontSize="25" Foreground="#8BE0D2"/>
    <TextBox x:Name="EvidenceText" IsReadOnly="True" AcceptsReturn="True" TextWrapping="Wrap" Background="#10202E" Foreground="#DEE8F3" BorderThickness="0" FontFamily="Consolas" FontSize="14" Padding="14"/>
   </StackPanel></ScrollViewer></TabItem>
   <TabItem Header="Layers"><ScrollViewer VerticalScrollBarVisibility="Auto"><StackPanel Margin="22,14">
    <TextBlock Text="A desktop that can unfold" FontSize="25" Foreground="#8BE0D2"/>
    <TextBlock Text="Here now  /  glance bar · draggable orb · tray entry · human brief · source evidence · local feedback"/>
    <Expander Header="Canvas and worlds / proposed"><TextBlock Text="Ambient background → relations → focused work → optional familiar icons → actionable notifications. Separate virtual desktops may carry different contexts and a history axis. The current host does not replace your wallpaper, create virtual desktops or change icons."/></Expander>
    <Expander Header="Zoom / meaning before spectacle"><TextBlock Text="Glance → explanation → exact proof. Pixels are display detail. Quanta and Planck are semantic zoom metaphors here. 3D + time is an optional future renderer, not a physical or operational claim."/></Expander>
    <Expander Header="Steward view / proposed G_dMode"><TextBlock Text="Expose who owns an action, what permission it requires, what will change and how to undo it. More visibility does not grant more authority. Keep private data local and controls accessible."/></Expander>
    <Expander Header="Reuse / build less, connect better"><TextBlock Text="PowerToys is installed on X2. Use its own settings for FancyZones and Workspaces. No source code has been imported or forked by this host. Any donor implementation needs a pinned version, license obligations, compatibility evidence and a useful bounded experiment."/></Expander>
   </StackPanel></ScrollViewer></TabItem>
   <TabItem Header="Feedback"><StackPanel Margin="22,14">
    <TextBlock Text="Does this make the morning easier?" FontSize="25" Foreground="#8BE0D2"/>
    <TextBlock Text="Record one signal locally. Usefulness still needs a before/after comparison; clicking a button does not prove saved time."/>
    <StackPanel x:Name="FeedbackButtons" Orientation="Horizontal"/>
    <TextBlock x:Name="FeedbackResult" Foreground="#8BE0D2"/>
   </StackPanel></TabItem>
  </TabControl>
 </DockPanel>
</Window>
'@
    $tabs=$brief.FindName('Tabs');$fresh=$brief.FindName('FreshLine');$changed=$brief.FindName('Changed');$attention=$brief.FindName('Attention');$delta=$brief.FindName('DeltaLine');$evidence=$brief.FindName('EvidenceText')
    $feedbackResult=$brief.FindName('FeedbackResult')
    foreach($label in @('Useful','Too noisy','Missing context')) {
        $b=Button $label
        $b.Add_Click({param($sender,$args)
            try {[ordered]@{schema='CoCivium.CoSpeedo.Feedback.v1';observed_at=[DateTimeOffset]::UtcNow.ToString('o');signal=[string]$sender.Content;source_observed_at=$script:model.observed_at;host_pid=$PID}|ConvertTo-Json -Compress|Add-Content -LiteralPath "$PSScriptRoot\feedback.jsonl" -Encoding utf8;$feedbackResult.Text='Saved locally. This is feedback, not an adoption claim.'}catch{$feedbackResult.Text='Could not save feedback: '+$_.Exception.Message}
        });[void]$brief.FindName('FeedbackButtons').Children.Add($b)
    }
    function Show-Brief([int]$tab=0){$tabs.SelectedIndex=$tab;$brief.Show();$brief.WindowState='Normal';[void]$brief.Activate()}
    $brief.Add_Closing({param($sender,$e) if(-not $script:quitting){$e.Cancel=$true;$brief.Hide()}})
    $brief.Add_KeyDown({param($sender,$e) if($e.Key -eq 'Escape'){$brief.Hide()}})
    $script:workPad=New-CoBarWorkPad
    function Show-CoWork {$script:workPad.Show();$script:workPad.WindowState='Normal';[void]$script:workPad.Activate()}
    $workButton.Add_Click({Show-CoWork})
    $briefButton.Add_Click({Show-Brief 0});$mapButton.Add_Click({Show-Brief 1});$eyesButton.Add_Click({Show-Brief 2});$popButton.Add_Click({Show-Brief 0;$attention.BringIntoView()})
    $zonesButton.Add_Click({
        $exe='C:\Users\Owner\AppData\Local\PowerToys\WinUI3Apps\PowerToys.Settings.exe'
        if(Test-Path -LiteralPath $exe){Start-Process -FilePath $exe}else{$barDetail.Text='PowerToys settings not found at the inspected installation path.'}
    })
    $script:orb=[Windows.Window]::new();$orb.Title='CoCivium CoOrb R5';$orb.Width=108;$orb.Height=108;$orb.WindowStyle='None';$orb.ResizeMode='NoResize';$orb.AllowsTransparency=$true;$orb.Background=[Windows.Media.Brushes]::Transparent;$orb.ShowInTaskbar=$false;$orb.ShowActivated=$false;$orb.Topmost=$true
    $ring=[Windows.Controls.Border]::new();$ring.CornerRadius='54';$ring.Background=Brush '#132C3A';$ring.BorderBrush=Brush '#E8C68C';$ring.BorderThickness='2';$orb.Content=$ring
    $orbText=Text "CoOrb`nChecking" 15 '#E6EDF5';$orbText.TextAlignment='Center';$orbText.VerticalAlignment='Center';$ring.Child=$orbText
    $orb.ToolTip='Drag to move. Double-click or press Enter for your brief. Right-click for controls.'
    [Windows.Automation.AutomationProperties]::SetName($orb,'CoOrb. Drag to move; Enter opens morning brief.')
    $orb.Add_MouseLeftButtonDown({param($sender,$e)
        if($e.ClickCount -ge 2){Show-Brief 0;return}
        $orb.DragMove();$wa=[Windows.Forms.Screen]::FromPoint([Drawing.Point]::new([int]($orb.Left+54),[int]($orb.Top+54))).WorkingArea
        $dpi=[Windows.Media.VisualTreeHelper]::GetDpi($orb);$orb.Left=[Math]::Clamp($orb.Left,$wa.Left/$dpi.DpiScaleX,($wa.Right/$dpi.DpiScaleX)-$orb.Width);$orb.Top=[Math]::Clamp($orb.Top,$wa.Top/$dpi.DpiScaleY,($wa.Bottom/$dpi.DpiScaleY)-$orb.Height)
    })
    $orb.Add_KeyDown({param($sender,$e) if($e.Key -eq 'Enter' -or $e.Key -eq 'Space'){Show-Brief 0}})
    $orbMenu=[Windows.Controls.ContextMenu]::new();$orb.ContextMenu=$orbMenu
    foreach($label in @('Open morning brief','Show bar','Hide orb','Exit all surfaces')){
        $entry=[Windows.Controls.MenuItem]::new();$entry.Header=$label
        $entry.Add_Click({param($sender,$e) switch([string]$sender.Header){'Open morning brief'{Show-Brief 0};'Show bar'{Show-Bar};'Hide orb'{$orb.Hide()};'Exit all surfaces'{Exit-Host -Reason USER_EXIT}}})
        [void]$orbMenu.Items.Add($entry)
    }
    $orb.Add_Closing({param($sender,$e) if(-not $script:quitting){$e.Cancel=$true;$orb.Hide()}})
    $wa=[Windows.Forms.Screen]::PrimaryScreen.WorkingArea;$orb.Left=$wa.Right-124;$orb.Top=$wa.Top+16
    $tracePath=Join-Path $PSScriptRoot 'r9_native_trace.jsonl'
    function Trace-CoBarWindow([string]$event){
      try {
        $r=[CoDockNative+Rect]::new()
        if($script:hwnd -ne [IntPtr]::Zero){[void][CoDockNative]::GetWindowRect($script:hwnd,[ref]$r)}
        $obs=[ordered]@{utc=[DateTimeOffset]::UtcNow.ToString('o');event=$event;pid=$PID;wpf_top=$bar.Top;wpf_left=$bar.Left;wpf_height=$bar.Height;native_top=$r.Top;native_bottom=$r.Bottom;registered=[CoDockNative]::Registered;visible=$bar.IsVisible}
        [IO.File]::AppendAllText($tracePath,($obs|ConvertTo-Json -Compress)+[Environment]::NewLine)
      } catch {}
    }
    $bar.Add_SourceInitialized({Trace-CoBarWindow 'SOURCE_INITIALIZED'})
    $bar.Add_Loaded({Trace-CoBarWindow 'LOADED'})
    $script:positionFixCount=0
    $script:positionFixPending=$false
    $bar.Add_LocationChanged({
      Trace-CoBarWindow 'LOCATION_CHANGED'
      try {
        if($script:hwnd -eq [IntPtr]::Zero -or -not [CoDockNative]::Registered -or -not $bar.IsVisible){return}
        $work=[CoDockNative]::WorkArea($script:hwnd)
        $delta=[math]::Round([double]$work.Bottom-[double]$bar.Top)
        if($delta -ne 86 -or $script:positionFixPending -or $script:positionFixCount -ge 3){return}
        $script:positionFixPending=$true
        [void]$bar.Dispatcher.BeginInvoke([Action]{
          try {
            if([CoDockNative]::Registered -and $bar.IsVisible){
              $boundary=[CoDockNative]::WorkArea($script:hwnd).Bottom
              if([math]::Abs($boundary-$bar.Top-86) -lt 1) {
                $script:positionFixCount++
                $bar.Top=[double]$boundary
                Trace-CoBarWindow 'POSITION_REPAIR'
              }
            }
          } finally {$script:positionFixPending=$false}
        },[Windows.Threading.DispatcherPriority]::ApplicationIdle)
      } catch {$script:positionFixPending=$false}
    })
    $bar.Add_SizeChanged({Trace-CoBarWindow 'SIZE_CHANGED'})
    $bar.Add_SourceInitialized({
        $script:hwnd=[Windows.Interop.WindowInteropHelper]::new($bar).Handle
        $script:hook=[Windows.Interop.HwndSourceHook]{param($h,$msg,$w,$l,[ref]$handled)
            try {
                if($msg -eq [CoDockNative]::StopRequest){[void]$bar.Dispatcher.BeginInvoke([Action]{Exit-Host -Reason CONTROLLED_STOP})}
                elseif($msg -eq [CoDockNative]::ShowRequest){[void]$bar.Dispatcher.BeginInvoke([Action]{Show-Bar;Show-Brief 0})}
                elseif($msg -eq [CoDockNative]::Callback){
                    if($w.ToInt32() -eq 1){[void][CoDockNative]::Place($h,86)}
                    if($w.ToInt32() -eq 2){$active=$l -ne [IntPtr]::Zero;[CoDockNative]::Fullscreen($h,$active);$orb.Topmost=-not $active}
                } elseif($msg -eq 0x7E -or $msg -eq 0x2E0){[void][CoDockNative]::Place($h,86)}
                elseif($msg -eq 6){[CoDockNative]::Notify($h,6)}
                elseif($msg -eq 0x47){[CoDockNative]::Notify($h,9)}
                elseif($msg -eq [CoDockNative]::TaskbarCreated){[CoDockNative]::Registered=$false;if($bar.IsVisible){[CoDockNative]::Register($h);[void][CoDockNative]::Place($h,86)}}
            }catch{[IO.File]::AppendAllText("$PSScriptRoot\host_errors.log",[DateTimeOffset]::UtcNow.ToString('o')+' '+$_.Exception.Message+[Environment]::NewLine)}
            [IntPtr]::Zero
        }
        [Windows.Interop.HwndSource]::FromHwnd($hwnd).AddHook($hook)
    })
    function Show-Bar {$bar.Show();[CoDockNative]::Register($hwnd);[void][CoDockNative]::Place($hwnd,86)}
    function Hide-Bar {[CoDockNative]::Remove($hwnd);$bar.Hide()}
    $script:exitReason='UNCLASSIFIED_EXIT'
    function Exit-Host {param([ValidateSet('USER_EXIT','CONTROLLED_STOP','SMOKE_STOP','UNCLASSIFIED_EXIT')][string]$Reason='UNCLASSIFIED_EXIT');$script:exitReason=$Reason;$script:quitting=$true;[CoDockNative]::Remove($hwnd);$bar.Close();$brief.Close();$script:workPad.Close();$orb.Close();$app.Shutdown()}
    $bar.Add_Closing({param($sender,$e) if(-not $script:quitting){$e.Cancel=$true;Hide-Bar}})
    $hideButton.Add_Click({Hide-Bar})
    $script:tray=[Windows.Forms.NotifyIcon]::new();$tray.Icon=[Drawing.SystemIcons]::Information;$tray.Text='CoAll · brief, bar and orb';$menu=[Windows.Forms.ContextMenuStrip]::new();$tray.ContextMenuStrip=$menu
    $item=$menu.Items.Add('Open morning brief');$item.Add_Click({Show-Brief 0})
    $item=$menu.Items.Add('Open Work input');$item.Add_Click({Show-CoWork})
    $item=$menu.Items.Add('Show bar');$item.Add_Click({Show-Bar})
    $item=$menu.Items.Add('Hide bar and release space');$item.Add_Click({Hide-Bar})
    $item=$menu.Items.Add('Show orb');$item.Add_Click({$orb.Show()})
    $item=$menu.Items.Add('Hide orb');$item.Add_Click({$orb.Hide()})
    Add-CoTrayR0ToolsMenu -RootMenu $menu
    $item=$menu.Items.Add('Exit all CoDesktop R5 surfaces');$item.Add_Click({Exit-Host -Reason USER_EXIT})
    $tray.Add_DoubleClick({Show-Brief 0});$tray.Visible=$true
    function Update-View {
        $script:AutoR6=Invoke-CoAutoObserveR7 -Enabled ($script:CoR6LivePickupEnabled -eq $true)
        $previous=$script:model;$script:model=Get-CoBriefModel -Path $source;$m=$script:model
        $color=if($m.freshness -eq 'Current'){'#8BE0D2'}elseif($m.freshness -eq 'Unknown'){'#B7BFCB'}else{'#E8C68C'}
        $fresh.Foreground=Brush $color;$ring.BorderBrush=Brush $color
        $age=if($null -eq $m.age_seconds){'age unknown'}else{[Math]::Floor($m.age_seconds/60).ToString()+' min old'}
        $fresh.Text=$m.headline+' · '+$age;$barStatus.Text=$m.freshness+' sample · '+$age;$orbText.Text="CoOrb`n"+$m.freshness
        $cpu=if($null -eq $m.cpu_percent){'unknown'}else{('{0:N0}%' -f $m.cpu_percent)}
        $mem=if($null -eq $m.available_memory_mb){'unknown'}else{('{0:N1} GB' -f ($m.available_memory_mb/1024))}
        $changed.Text="No verified work outcome is available in this local feed. X2's latest sample measured CPU at $cpu, with $mem of memory available."
        $attention.Text=if($m.freshness -eq 'Unknown'){'The observation source could not be verified. Details are available in Evidence.'}elseif($m.freshness -eq 'Stale'){'The last observation has expired. Treat the measurements as historical until a new sample arrives.'}else{'This desktop view is open, but the separate observer has not established its receiver status. That mismatch still needs reconciling.'}
        $barDetail.Text="CPU $cpu · Available memory $mem · Receiver status needs reconciliation · Open Evidence for the source"
        if($script:AutoR6.state -eq 'PICKED_UP_HISTORICAL_R6__LIVE_R5_TIMER'){
          $barDetail.Text="CPU $cpu · Available memory $mem · R6 historical source picked up by this CoBar · CoTime receiver ACK remains unproven"
        }
        if($previous -and $m.observed_at -and $m.observed_at -ne $previous.observed_at){$delta.Text='A new source sample arrived. No accepted work outcome is asserted.'}
        elseif(-not $previous){$delta.Text='Baseline loaded. No verified improvement or time saved is claimed.'}
        $evidence.Text=($m|ConvertTo-Json -Depth 5)+"`n`nHost: PID $PID. This renderer observes only; it does not elect workers, send messages, install updates or infer acknowledgment."
        $rect=[CoDockNative+Rect]::new();[void][CoDockNative]::GetWindowRect($hwnd,[ref]$rect)
        $record=[ordered]@{schema='CoCivium.CoDesktop.RendererObservation.v1';observed_at=[DateTimeOffset]::UtcNow.ToString('o');pid=$PID;bar_visible=$bar.IsVisible;appbar_registered=[CoDockNative]::Registered;bar_rect=$rect;orb_visible=$orb.IsVisible;orb_left=$orb.Left;orb_top=$orb.Top;brief_visible=$brief.IsVisible;source_freshness=$m.freshness;source_observed_at=$m.observed_at;receiver_ack='NOT_ESTABLISHED';coobserve_r6_state=$script:AutoR6.state;coobserve_r6_check_utc=$script:AutoR6.check_utc;coobserve_r6_ack_sha256=$script:AutoR6.ack_sha256;coobserve_r6_source_age_seconds=$script:AutoR6.source_age_seconds;coobserve_r6_error=$script:AutoR6.error;coobserve_r6_human_input=0;coobserve_r6_new_schedulers=0;autostart_changed=$false}
        $tmp="$PSScriptRoot\renderer_status.tmp";$record|ConvertTo-Json -Depth 4|Set-Content -LiteralPath $tmp -Encoding utf8;Move-Item -LiteralPath $tmp -Destination "$PSScriptRoot\renderer_status.json" -Force
    }
    $baseline=[CoDockNative]::WorkArea([Windows.Interop.WindowInteropHelper]::new($bar).EnsureHandle()).Bottom
    Show-Bar;$orb.Show();Update-View
    $script:timer=[Windows.Threading.DispatcherTimer]::new();$timer.Interval=[TimeSpan]::FromSeconds(15);$timer.Add_Tick({try{Update-View}catch{$barDetail.Text='Observation refresh failed; open Evidence. '+$_.Exception.Message}});$timer.Start()
    if($ShowBrief){$brief.Show();Update-View}
    if($SmokeSeconds -gt 0){
        $docked=[CoDockNative]::WorkArea($hwnd).Bottom;Hide-Bar;$released=[CoDockNative]::WorkArea($hwnd).Bottom;Show-Bar
        $redocked=[CoDockNative]::WorkArea($hwnd).Bottom
        $qa=[ordered]@{schema='CoCivium.CoDesktop.Smoke.v1';observed_at=[DateTimeOffset]::UtcNow.ToString('o');baseline_work_bottom=$baseline;docked_work_bottom=$docked;hidden_work_bottom=$released;restored_work_bottom=$redocked;reserve_pass=($docked -lt $baseline);hide_releases_pass=($released -eq $baseline);restore_pass=($redocked -eq $docked);native_bar_visible=[CoDockNative]::IsWindowVisible($hwnd);brief_visible=$brief.IsVisible;orb_visible=$orb.IsVisible}
        $qa|ConvertTo-Json|Set-Content "$PSScriptRoot\smoke_receipt.json";$qa|ConvertTo-Json
    }
    if($CapturePreview -and $ShowBrief){
        $brief.UpdateLayout();$bmp=[Windows.Media.Imaging.RenderTargetBitmap]::new([int]$brief.ActualWidth,[int]$brief.ActualHeight,96,96,[Windows.Media.PixelFormats]::Pbgra32);$bmp.Render($brief)
        $png=[Windows.Media.Imaging.PngBitmapEncoder]::new();$png.Frames.Add([Windows.Media.Imaging.BitmapFrame]::Create($bmp));$stream=[IO.File]::Create("$PSScriptRoot\preview_internal.png");try{$png.Save($stream)}finally{$stream.Dispose()}
    }
    if($SmokeSeconds -gt 0){
        $script:smoke=[Windows.Threading.DispatcherTimer]::new();$smoke.Interval=[TimeSpan]::FromSeconds($SmokeSeconds);$smoke.Add_Tick({$smoke.Stop();Exit-Host -Reason SMOKE_STOP});$smoke.Start()
    }
    $app.Add_SessionEnding({param($sender,$e)
        if($script:exitReason -eq 'UNCLASSIFIED_EXIT'){$script:exitReason='OS_SESSION_ENDING'}
    })
    $app.Run()|Out-Null
} catch { $_|Out-String|Set-Content -LiteralPath "$PSScriptRoot\last_error.txt";throw }
finally {
    if($timer){$timer.Stop()};if($script:smoke){$smoke.Stop()}
    if($hwnd -ne [IntPtr]::Zero){[CoDockNative]::Remove($hwnd)}
    if($tray){$tray.Visible=$false;$tray.Dispose()}
    @{schema='CoCivium.CoDesktop.RendererExit.v1';observed_at=[DateTimeOffset]::UtcNow.ToString('o');pid=$PID;state='STOPPED';exit_reason=$script:exitReason;reason_source='NATIVE_R9_COMPOSED_EXIT_HANDLER';appbar_registered=[CoDockNative]::Registered}|ConvertTo-Json|Set-Content "$PSScriptRoot\last_exit.json"
    $mutex.ReleaseMutex();$mutex.Dispose()
}
