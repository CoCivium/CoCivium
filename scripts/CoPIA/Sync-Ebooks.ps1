<#
Sync-Ebooks: keeps rick's latest readable deliverables in Downloads\ebooks.
Read-only on GitHub (downloads public release files). Safe to run any time.
#>
$dest = Join-Path $env:USERPROFILE 'Downloads\ebooks'
New-Item -ItemType Directory -Force $dest | Out-Null
$log = @()

function Pull-Latest($repo, $folder, $pattern) {
  $tag = gh release view --repo $repo --json tagName -q .tagName 2>$null
  if (-not $tag) { return "skip $repo (no release yet)" }
  $out = Join-Path $dest $folder
  New-Item -ItemType Directory -Force $out | Out-Null
  gh release download $tag --repo $repo --pattern $pattern --dir $out --clobber 2>$null
  Set-Content (Join-Path $out 'VERSION.txt') "$repo $tag (synced $(Get-Date -Format 'yyyy-MM-dd HH:mm'))"
  return "ok $repo $tag"
}

$log += Pull-Latest 'CoCivium/CoPip' 'Things You Need To Know (kids)' '*.epub'
$log += Pull-Latest 'CoCivium/CoPip' 'Things You Need To Know (kids)' '*.jpg'
$log += Pull-Latest 'CoCivium/IntelligentAliens' 'AI, IA and Intelligent Aliens (adults)' '*.epub'

# Essays and submissions published in CoCivium
$ess = Join-Path $dest 'Essays and submissions'
New-Item -ItemType Directory -Force $ess | Out-Null
foreach ($f in @(
  @{ path = 'docs/Submissions/ClubOfRome_2026/Ballard_ClubOfRome_Abstract_rick.docx'; name = 'Club of Rome 2026 - After the Last Bubble.docx' },
  @{ path = 'docs/Submissions/ClubOfRome_2026/ABSTRACT.md'; name = 'Club of Rome 2026 - After the Last Bubble.md' }
)) {
  try {
    Invoke-WebRequest "https://raw.githubusercontent.com/CoCivium/CoCivium/main/$($f.path)" -OutFile (Join-Path $ess $f.name) -UseBasicParsing -ErrorAction Stop
    $log += "ok $($f.name)"
  } catch { $log += "skip $($f.name)" }
}

Set-Content (Join-Path $dest 'README.txt') @"
Your latest readable deliverables, kept up to date automatically.
Synced: $(Get-Date -Format 'yyyy-MM-dd HH:mm')

$($log -join "`r`n")

Open .epub files with Calibre, Edge (drag in), Kobo or Kindle apps.
Source and history: github.com/CoCivium
"@
$log
