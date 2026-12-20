<#
CoPIA (Push It All) R0: one human go-ahead releases one publication to every live channel.
Builds on, does not replace: CoStageReview+ (RELEASE stage, review seats), CoMVP+/CoLockStep+
(keep the last qualified head; never overwrite it with an unqualified one), CoFireworks readiness,
PRELAUNCH fair-access rules, and CoReceipt/CoDeed/CoExPublic semantics (docs/coterms).
See CoCivium docs/Strategy/COPIA_RELEASE_SWARM_R0.md.

Gates (all must pass before anything public happens)
  G0 FORMAL_CHECK     release notes report a clean validator run (EPUBCheck 0 errors, or tests pass)
  G1 REVIEW PANEL     release notes record the review panel (emulated seats + human)
  G2 HUMAN GO-AHEAD   rick types PUSH IT ALL, once for the whole swarm (dry run otherwise)
  G3 PER-CHANNEL EDGE API channels run; browser-only stores open staged, final Publish is rick's click
                      or his "publish it" to Claude/FU (the CoExPublic edge stays human-gated)
  G4 CoRECEIPT        one JSON receipt per channel (one CoDeed each), with explicit nonclaims

Credentials never live here: gh is already signed in; any vault use is rick unlocking it at run time.
Usage:  pwsh -File CoPIA.ps1 -Pub CoPip              dry run on the latest release
        pwsh -File CoPIA.ps1 -Pub CoPip -Go          asks for PUSH IT ALL
#>
param([string]$Pub = 'CoPip', [string]$Tag = '', [switch]$Go)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$cfg  = Get-Content (Join-Path $root 'copia.channels.json') -Raw | ConvertFrom-Json
$p = $cfg.publications.$Pub
if (-not $p) { throw "Unknown publication '$Pub'. Known: $($cfg.publications.PSObject.Properties.Name -join ', ')" }
if (-not $Tag) { $Tag = gh release view --repo $p.repo --json tagName -q .tagName }
$rel = gh release view $Tag --repo $p.repo --json tagName,name,body,assets,url | ConvertFrom-Json
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$stage = Join-Path $root "staging\$Pub-$Tag"
$rdir  = Join-Path $root 'receipts'
New-Item -ItemType Directory -Force $stage, $rdir | Out-Null

function Gate($name, $ok, $detail) {
  Write-Host ("[{0}] {1}  {2}" -f ($(if ($ok) {'PASS'} else {'HOLD'})), $name, $detail)
  return [bool]$ok
}
Write-Host "CoPIA R0: $Pub $Tag  $($rel.url)"
$g0 = Gate 'G0 FORMAL_CHECK' ($rel.body -match '0 fatals / 0 errors' -or $rel.body -match '(?i)tests:\s*pass') 'clean validator run recorded in release notes'
$g1 = Gate 'G1 REVIEW PANEL' ($rel.body -match '(?i)review panel') 'review panel recorded in release notes'
if (-not ($g0 -and $g1)) { Write-Host 'HELD: fix the held gate and cut a new numbered release. The last qualified release stays live.'; exit 1 }

foreach ($a in $rel.assets) { gh release download $Tag --repo $p.repo --pattern $a.name --dir $stage --clobber 2>$null }
Get-ChildItem $stage | ForEach-Object { Write-Host "  staged: $($_.Name) $([math]::Round($_.Length/1kb))KB" }

$live   = @($p.channels | Where-Object { $_.status -eq 'live' })
$parked = @($p.channels | Where-Object { $_.status -ne 'live' })
Write-Host "`nLive channels this push updates:";  $live   | ForEach-Object { Write-Host ("  - {0} ({1})" -f $_.name, $_.kind) }
if ($parked) { Write-Host 'Not yet live (skipped):'; $parked | ForEach-Object { Write-Host ("  - {0}: {1}" -f $_.name, $_.status) } }

if (-not $Go) { Write-Host "`nDRY RUN: nothing published. Add -Go to ask for PUSH IT ALL."; exit 0 }
$answer = Read-Host "`nG2: type PUSH IT ALL to release $Pub $Tag to $($live.Count) live channel(s)"
if ($answer -cne 'PUSH IT ALL') { Write-Host 'Not confirmed. Nothing was published.'; exit 0 }

foreach ($c in $live) {
  $r = [ordered]@{
    schema = 'CoCivium.CoPIA.Receipt.R0'; publication = $Pub; tag = $Tag; channel = $c.name; kind = $c.kind
    at = (Get-Date).ToString('o'); go_ahead = 'rick typed PUSH IT ALL'; result = 'pending'
    nonclaims = @('OPENED_FOR_UPLOAD_NE_PUBLISHED','STORE_SUBMISSION_NE_LIVE','GITHUB_SOURCE_NE_RECEIVER_ACK','VALIDATION_IS_NOT_ACCEPTANCE')
  }
  switch ($c.kind) {
    'github'  { $r.result = 'release already public'; $r.url = $rel.url }
    'browser' {
      Start-Process $c.url; Start-Process explorer.exe $stage
      $r.result = 'opened for upload with staged files; awaiting final Publish (human edge)'
      $r.checklist = $c.checklist
      Write-Host "`n$($c.name): page and staged files opened."; $c.checklist | ForEach-Object { Write-Host "   - $_" }
    }
    default   { $r.result = "HELD: no runner for kind '$($c.kind)'" }
  }
  $r | ConvertTo-Json -Depth 5 | Set-Content (Join-Path $rdir "$stamp-$Pub-$Tag-$($c.name -replace '\W','_').json")
}
Write-Host "`nReceipts: $rdir. For each store page, click Publish yourself or tell Claude/FU 'publish it'."
& (Join-Path $root 'Sync-Ebooks.ps1') | Out-Null
Write-Host "Downloads\ebooks refreshed."
