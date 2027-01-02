# CoX2 read-only capability + landing inventory (W10, 2026-11-23). PowerShell 7.
# READ-ONLY: no git fetch/push, no installs, no task or service changes, no credential reads.
# Prints a short summary and writes the full JSON to your Desktop. Review before sharing:
# it lists local paths, repo names and remotes (credentials are stripped). Do not post it publicly.
& {
  $ErrorActionPreference = 'SilentlyContinue'
  # --- edit these if your roots / LAN names differ ---
  $Roots    = @('D:\CoCivium', 'D:\.RickOnLimits', 'E:\', 'C:\Users\Owner\Desktop\Rescue260410')
  $LanNodes = @('CoStead', 'CoGateway')
  $Ports    = @(22, 80, 443, 445, 3000)
  # ---------------------------------------------------
  $ts = (Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssZ')
  $strip = { param($u) $u -replace '//[^/@\s]+@', '//' }       # drop user:token@ from URLs
  $ver = { param($c, $a) if (Get-Command $c) { ((& $c $a 2>&1) | Select-Object -First 1) -as [string] } else { $null } }

  $tools = [ordered]@{}
  foreach ($c in 'git','gh','node','python','py','ollama','docker','wsl','code','bw','claude') {
    $tools[$c] = [bool](Get-Command $c)
  }
  $versions = [ordered]@{ git = & $ver git '--version'; gh = & $ver gh '--version'; node = & $ver node '--version'; python = & $ver python '--version'; ollama = & $ver ollama '--version' }
  $ghAuth = if ($tools.gh) { (gh auth status 2>&1) | Where-Object { $_ -notmatch 'Token' } | ForEach-Object { "$_".Trim() } } else { @() }

  # Claude desktop MCP servers: names only (args/env can hold secrets and are not read out)
  $mcp = @()
  $cfg = Join-Path $env:APPDATA 'Claude\claude_desktop_config.json'
  if (Test-Path $cfg) { $j = Get-Content $cfg -Raw | ConvertFrom-Json; if ($j.mcpServers) { $mcp = $j.mcpServers.PSObject.Properties.Name } }
  $procs = Get-Process | Where-Object { $_.ProcessName -match '^(Claude|ChatGPT|WhatsApp|Bitwarden|ollama|pwsh|Code)$' } |
           Group-Object ProcessName | ForEach-Object { [ordered]@{ name = $_.Name; count = $_.Count } }
  $models = if ($tools.ollama) { (ollama list 2>$null | Select-Object -Skip 1 | ForEach-Object { ($_ -split '\s+')[0] }) } else { @() }

  # Git repos under the on-limits roots (depth-limited); LOCAL state only, no network
  $repos = foreach ($r in $Roots) {
    if (-not (Test-Path $r)) { continue }
    Get-ChildItem $r -Directory -Recurse -Depth 3 -Force -Filter '.git' | ForEach-Object {
      $w = $_.Parent.FullName
      [ordered]@{
        path        = $w
        branch      = (git -C $w branch --show-current 2>$null)
        remotes     = @(git -C $w remote -v 2>$null | Where-Object { $_ -match '\(push\)' } | ForEach-Object { & $strip $_ })
        unlanded_commits = [int](git -C $w rev-list --count --branches --not --remotes 2>$null)
        dirty_files = @(git -C $w status --porcelain 2>$null).Count
        stashes     = @(git -C $w stash list 2>$null).Count
        last_commit = (git -C $w log -1 --format=%cI 2>$null)
      }
    }
  }

  # Work stranded in Downloads (names only)
  $dl = Join-Path $env:USERPROFILE 'Downloads'
  $stranded = Get-ChildItem $dl -File | Where-Object { $_.Name -match '\.(bundle|patch)$|LANDING_PACKAGE|RESTART_MANIFEST' } |
              Sort-Object LastWriteTime -Descending | Select-Object -First 60 |
              ForEach-Object { [ordered]@{ name = $_.Name; utc = $_.LastWriteTimeUtc.ToString('s'); kb = [int]($_.Length/1KB) } }

  # LAN git/storage nodes: DNS + TCP reachability only
  $lan = foreach ($n in $LanNodes) {
    $ip = (Resolve-DnsName $n -QuickTimeout | Where-Object IPAddress | Select-Object -First 1).IPAddress
    [ordered]@{ node = $n; ip = $ip; open = @($Ports | Where-Object { $ip -and (Test-Connection $ip -TcpPort $_ -TimeoutSeconds 1 -Quiet) }) }
  }

  # Scheduled tasks that look CoCivium-related: read state only
  $tasks = Get-ScheduledTask | Where-Object { $_.TaskName -match '^(Co|Rick)' } |
           ForEach-Object { [ordered]@{ name = $_.TaskName; state = "$($_.State)" } }

  $out = [ordered]@{ schema = 'CoX2.ReadOnlyInventory.W10.R0'; utc = $ts; host = $env:COMPUTERNAME; ps = "$($PSVersionTable.PSVersion)"
    tools = $tools; versions = $versions; gh_auth = $ghAuth; claude_mcp_servers = $mcp; processes = $procs; ollama_models = $models
    repos = $repos; stranded_downloads = $stranded; lan = $lan; co_tasks = $tasks
    nonclaims = 'read-only snapshot; local refs not fetched, so unlanded counts may be stale; reachability is not authority' }
  $file = Join-Path $env:USERPROFILE "Desktop\CoX2_Inventory_$ts.json"
  $out | ConvertTo-Json -Depth 6 | Set-Content -Encoding utf8 $file

  "=== CoX2 inventory $ts  ->  $file"
  "tools: " + (($tools.GetEnumerator() | Where-Object Value | ForEach-Object Key) -join ', ')
  "gh: " + ($ghAuth -join ' | ')
  "Claude desktop MCP servers: " + ($mcp -join ', ')
  "ollama models: " + ($models -join ', ')
  "repos: $(@($repos).Count)  with unlanded commits: $(@($repos | Where-Object { $_.unlanded_commits -gt 0 }).Count)  dirty: $(@($repos | Where-Object { $_.dirty_files -gt 0 }).Count)"
  $repos | Where-Object { $_.unlanded_commits -gt 0 -or $_.dirty_files -gt 0 } |
    ForEach-Object { "  {0}  [{1}] unlanded={2} dirty={3}" -f $_.path, $_.branch, $_.unlanded_commits, $_.dirty_files }
  "stranded bundles/patches in Downloads: $(@($stranded).Count)"
  $lan | ForEach-Object { "LAN {0}: ip={1} open={2}" -f $_.node, $_.ip, ($_.open -join ',') }
  "Co*/Rick* scheduled tasks: " + (($tasks | ForEach-Object { "$($_.name)=$($_.state)" }) -join '; ')
}
