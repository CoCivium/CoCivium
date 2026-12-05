# CoTray R0 Tools Adapter. Source-only candidate. NO resident process by importing this file.
# Never provide an automatic global Quit or allow a vendor process stop through menu.
# Host strict mode remains under owner control, not changed by this adapter.
function Get-CoTrayR0Targets {
    return @(
      [pscustomobject]@{ Label='CoTray health (snapshot, 16:19 UTC)'; Path='D:\CoCivium\CoFarm\CoDesktop\CoSingleTray_StatusTruth_R1_20261130\runs\preview_20261130T161924610126Z.html'; EnabledPolicy=$true; Origin='CoSingleTray R2 source snapshot' },
      [pscustomobject]@{ Label='CoMapAll (local roadmap)'; Path='D:\CoCivium\CoBuild\CoCiviumExe260602\surfaces\CoMapAll\COMAPALL__LOCAL_ROADMAP_SURFACE__V0_1__LATEST.html'; EnabledPolicy=$true; Origin='Legacy CoCivium menu' },
      [pscustomobject]@{ Label='CoOps candidate onramp'; Path='D:\CoCivium\CoBuild\CoCiviumExe260602\surfaces\CoOpsLaneCandidateOnramp\COOPS__LANE_CANDIDATE_ONRAMP__V0_1__LATEST.html'; EnabledPolicy=$true; Origin='Legacy CoCivium menu' },
      [pscustomobject]@{ Label='CoLex lookup requirements'; Path='D:\CoCivium\CoBuild\CoCiviumExe260602\surfaces\CoLexLookupRequirement\COCIVIUMEXE__COLEX_LOOKUP_GOVERNANCE_REQUIREMENT__V0_1__LATEST.html'; EnabledPolicy=$true; Origin='Legacy CoCivium menu' },
      [pscustomobject]@{ Label='CoCrystalMorph Bloom (preview only)'; Path='D:\CoCivium\CoFarm\CoCiviumExe\previews\COCRYSTALMORPH_BLOOM__V0_1\COCRYSTALMORPH__BLOOM_INTERACTION_PREVIEW__V0_1__20260603T145953Z.html'; EnabledPolicy=$true; Origin='Legacy CoCivium menu' },
      [pscustomobject]@{ Label='Local navigation bridge'; Path='D:\CoCivium\CoBuild\CoCiviumExe260602\bridges\COCIVIUMEXE__LOCAL_NAV_BRIDGE__V0_1__20260603T113558Z.html'; EnabledPolicy=$true; Origin='Legacy CoCivium menu' },
      [pscustomobject]@{ Label='Bridge launcher'; Path='D:\CoCivium\CoBuild\CoCiviumExe260602\launchers\COCIVIUMEXE__OPEN_LOCAL_NAV_BRIDGE__V0_1__20260603T141339Z.html'; EnabledPolicy=$true; Origin='Legacy CoCivium menu' },
      [pscustomobject]@{ Label='CoBar explorer (historical wireframe)'; Path='D:\CoCivium\CoFarm\CoBar\previews\COREP260602__COTEMP_COFARM_EXPLORER_PANEL__V0_1\COBAR__LOCAL_EXPLORER_WIREFRAME__V0_1__20260603T111608Z.html'; EnabledPolicy=$true; Origin='Legacy CoCivium menu' },
      [pscustomobject]@{ Label='CoFarm COREP inbox'; Path='D:\CoCivium\CoFarm\CoAll\INBOX\COREP260602'; EnabledPolicy=$true; Origin='Legacy CoCivium menu' },
      [pscustomobject]@{ Label='CoCivium local build root'; Path='D:\CoCivium\CoBuild\CoCiviumExe260602'; EnabledPolicy=$true; Origin='Legacy CoCivium menu' },
      [pscustomobject]@{ Label='CoStead playbook hub (loopback unverified)'; Path='http://127.0.0.1:8763/COSTEAD__SESSION_PLAYBOOK_HUB__V0_1__20260603T111915Z.html'; EnabledPolicy=$false; Origin='Legacy CoCivium menu; no endpoint/currentness check' }
    )
}
function Resolve-CoTrayR0Target([string]$Target) {
    if([string]::IsNullOrWhiteSpace($Target)) { return $null }
    if($Target -match '^\w+://'){return $null}  # no URL execution from source-only migration
    if(-not [IO.Path]::IsPathRooted($Target)){return $null}
    try {
      $canonical=[IO.Path]::GetFullPath($Target)
      if(-not $canonical.StartsWith('D:\CoCivium\',[StringComparison]::OrdinalIgnoreCase)) {return $null}
      if(Test-Path -LiteralPath $canonical -PathType Leaf) {
        $extension=[IO.Path]::GetExtension($canonical).ToLowerInvariant()
        if($extension -notin @('.html','.htm','.md','.txt','.json')){return $null}
        return $canonical
      }
      if(Test-Path -LiteralPath $canonical -PathType Container) { return $canonical }
    } catch {return $null}
    return $null
}
function Open-CoTrayR0Target([string]$Target) {
    # Effect only on an explicit menu click, never in model/test/initialization.
    $resolved=Resolve-CoTrayR0Target $Target
    if($null -eq $resolved){return}
    try {Start-Process -FilePath 'explorer.exe' -ArgumentList @($resolved) -ErrorAction Stop | Out-Null}
    catch {[Windows.Forms.MessageBox]::Show('Could not open the selected local surface.','CoCivium Tools')|Out-Null}
}
function Add-CoTrayR0ToolsMenu([System.Windows.Forms.ContextMenuStrip]$RootMenu) {
    if($null -eq $RootMenu){ throw 'NO_MENU_OWNER' }
    if(@($RootMenu.Items|Where-Object{$_.Name -eq 'CoTrayTools_R0'}).Count -gt 0){return}
    $root=[Windows.Forms.ToolStripMenuItem]::new('CoCivium tools (local previews)')
    $root.Name='CoTrayTools_R0'
    foreach($entry in (Get-CoTrayR0Targets)){
       $leaf=[Windows.Forms.ToolStripMenuItem]::new([string]$entry.Label)
       $leaf.Name='CoTrayLink_R0'
       $resolved=if($entry.EnabledPolicy){Resolve-CoTrayR0Target ([string]$entry.Path)}else{$null}
       if($null -ne $resolved){
          $leaf.Tag=$resolved
          $leaf.Add_Click({param($sender,$args) Open-CoTrayR0Target -Target ([string]$sender.Tag)}.GetNewClosure())
       } else {
          $leaf.Enabled=$false
          $leaf.ToolTipText='HOLD: target missing, untrusted, or not verified for this candidate'
       }
       [void]$root.DropDownItems.Add($leaf)
    }
    [void]$RootMenu.Items.Add($root)
}
