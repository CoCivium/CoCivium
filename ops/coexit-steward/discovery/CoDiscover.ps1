# CoDiscover r0 — local-only, $0 discovery loop. No frontier models, no writes to any repo, no publication.
# Scans (r1): CoCivium origin/main snapshot + InSeed and CoPolitic-site from their deploying GitHub main (discovery-owned mirrors).
# Finds candidate work with deterministic checks, triages each NEW candidate with the local steward (gateway route 'steward'),
# appends to queue.jsonl (deduped by fingerprint), writes a run summary + receipt.
param([int]$MaxTriage = 2000)
$ErrorActionPreference = 'Stop'
$cs = 'D:\.RickOnLimits\CoSteward'; $d = Join-Path $cs 'discovery'; $q = Join-Path $d 'queue.jsonl'
$run = 'DISC-' + (Get-Date -f 'yyMMdd-HHmmss'); $t0 = Get-Date
$repo = 'C:\Users\Owner\CoCivium'; $snap = Join-Path $d 'snap-cocivium'
git -C $repo fetch origin main --quiet
if (Test-Path $snap) { git -C $repo worktree remove --force $snap 2>$null; if (Test-Path $snap) { Remove-Item $snap -Recurse -Force } }
git -C $repo worktree add --quiet --detach $snap origin/main 2>&1 | Out-Null
$snapHead = (git -C $snap rev-parse --short HEAD).Trim()
$targets = @(@{ name='CoCivium'; root=$snap; ref="origin/main@$snapHead" })
# r1: site repos from their DEPLOYING source (GitHub main), in discovery-owned mirrors (never a shared checkout)
foreach ($sr in 'InSeed','CoPolitic-site') {
  $m = Join-Path $d "repos\$sr"
  if (-not (Test-Path "$m\.git")) { New-Item -ItemType Directory -Force (Split-Path $m) | Out-Null; git clone --quiet "https://github.com/CoCivium/$sr.git" $m 2>&1 | Out-Null }
  git -C $m fetch --quiet origin main; git -C $m checkout --quiet --detach origin/main 2>&1 | Out-Null
  $targets += @{ name=$sr; root=$m; ref="origin/main@$((git -C $m rev-parse --short HEAD).Trim())" } }
$skip = '\\(\.git|\.venv|node_modules|\.pytest_cache|__pycache__|Sessions)\\'
$found = New-Object System.Collections.Generic.List[object]
function Add($repoName, $root, $file, $cat, $detail) {
  $rel = $file.Substring($root.Length).TrimStart('\') -replace '\\','/'
  $fp = [BitConverter]::ToString([Security.Cryptography.SHA256]::HashData([Text.Encoding]::UTF8.GetBytes("$repoName|$rel|$cat|$detail"))).Replace('-','').Substring(0,16).ToLower()
  $found.Add([pscustomobject]@{ fp=$fp; repo=$repoName; path=$rel; category=$cat; detail=$detail }) }
foreach ($tg in $targets) {
  if (-not (Test-Path $tg.root)) { continue }
  $files = Get-ChildItem $tg.root -Recurse -File -ea 0 | ? { $_.FullName -notmatch $skip }
  foreach ($f in ($files | ? Extension -in '.md','.markdown')) {
    $txt = [IO.File]::ReadAllText($f.FullName)
    if ($f.Length -lt 200) { Add $tg.name $tg.root $f.FullName 'doc:stub' "only $($f.Length) bytes" }
    foreach ($m in [regex]::Matches($txt, '\]\(([^)\s]+)\)')) {
      $l = $m.Groups[1].Value; if ($l -match '^(https?:|mailto:|#|data:|tel:)') { continue }
      $p = ($l -split '[#?]')[0]; if (-not $p) { continue }
      try { $p = [Uri]::UnescapeDataString($p) } catch {}
      $abs = if ($p.StartsWith('/')) { Join-Path $tg.root $p.TrimStart('/') } else { Join-Path $f.DirectoryName $p }
      if (-not (Test-Path -LiteralPath $abs)) { Add $tg.name $tg.root $f.FullName 'link:broken' $l } } }
  foreach ($f in ($files | ? Extension -in '.md','.py','.ps1','.html','.js','.yaml','.yml')) {
    $n = (Select-String -LiteralPath $f.FullName -Pattern '\b(TODO|FIXME|TBD|XXX)\b' -CaseSensitive -ea 0).Count
    if ($n) { Add $tg.name $tg.root $f.FullName 'marker:todo' "$n marker(s)" } }
  $html = $files | ? Extension -in '.html','.htm'
  foreach ($f in $html) {
    $h = [IO.File]::ReadAllText($f.FullName)
    if ($h -notmatch '<html[^>]*\blang=') { Add $tg.name $tg.root $f.FullName 'web:no-lang' 'missing <html lang>' }
    $noidx = $h -match 'name=["'']robots["''][^>]*noindex'   # noindexed pages: only lang is checked
    if (-not $noidx) {
    if ($h -notmatch '<meta[^>]+name=["'']description') { Add $tg.name $tg.root $f.FullName 'web:no-description' 'missing meta description' }
    if ($h -notmatch 'hreflang=') { Add $tg.name $tg.root $f.FullName 'web:no-hreflang' 'no hreflang alternates (multilingual)' }
    if ($h -notmatch 'application/ld\+json') { Add $tg.name $tg.root $f.FullName 'web:no-jsonld' 'no JSON-LD (machine-readable)' } } }
  Get-ChildItem $tg.root -Directory -ea 0 | ? { $_.Name -notmatch '^\.|^(node_modules|Sessions|\.venv)$' } | ? { -not (Get-ChildItem $_.FullName -File -Filter 'README*' -ea 0) } | % { Add $tg.name $tg.root (Join-Path $_.FullName '.') 'doc:no-readme' "top-level dir $($_.Name) has no README" }
}
$seen = @{}; if (Test-Path $q) { Get-Content $q | % { try { $seen[($_ | ConvertFrom-Json).fp] = 1 } catch {} } }
$new = @($found | ? { -not $seen[$_.fp] })
# r2: resolve items whose repo was scanned this run but which were NOT found again (append-only; latest line per fp wins)
$foundFp = @{}; foreach ($c in $found) { $foundFp[$c.fp] = 1 }; $scanned = @{}; foreach ($tg in $targets) { $scanned[$tg.name] = $tg.ref }; $resolved = 0
$lat2 = @{}; if (Test-Path $q) { Get-Content $q | % { try { $o = $_ | ConvertFrom-Json; $lat2[$o.fp] = $o } catch {} } }
foreach ($o in $lat2.Values) { if ($o.status -eq 'new' -and $scanned.ContainsKey($o.repo) -and -not $foundFp[$o.fp]) { $o.status = 'resolved'; $o.detail = "$($o.detail) [not found in $($scanned[$o.repo])]"; $o.run = $run; $o.ts = (Get-Date).ToString('o'); ($o | ConvertTo-Json -Compress) | Add-Content $q -Encoding utf8NoBOM; $resolved++ } }
# r1b: reopen items whose latest state is 'superseded' but which this run found again (append-only)
$lat = @{}; if (Test-Path $q) { Get-Content $q | % { try { $o = $_ | ConvertFrom-Json; $lat[$o.fp] = $o } catch {} } }
$srcRef = @{}; foreach ($tg in $targets) { $srcRef[$tg.name] = $tg.ref }; $reopened = 0
foreach ($c in $found) { $o = $lat[$c.fp]; if ($o -and $o.status -eq 'superseded') { $o.status = 'new'; $o.detail = "$($c.detail) [confirmed in deploying source $($srcRef[$c.repo])]"; $o.run = $run; $o.ts = (Get-Date).ToString('o'); ($o | ConvertTo-Json -Compress) | Add-Content $q -Encoding utf8NoBOM; $reopened++ } }
$mk = [Environment]::GetEnvironmentVariable('LITELLM_MASTER_KEY','User'); $tri = @{ LOCAL=0; ESCALATE=0; INDETERMINATE=0; UNTRIAGED=0 }
$i = 0
foreach ($c in $new) {
  $label = 'UNTRIAGED'
  if ($i -lt $MaxTriage) { $i++
    $b = @{ model='steward'; max_tokens=8; messages=@(@{ role='user'; content="Triage only. Reply with exactly one word: LOCAL, ESCALATE or INDETERMINATE. Task: in repo $($c.repo), file $($c.path): fix '$($c.category)' ($($c.detail))." }) } | ConvertTo-Json -Depth 5
    try { $a = (Invoke-RestMethod http://127.0.0.1:4000/v1/chat/completions -Method Post -Headers @{ Authorization = "Bearer $mk" } -ContentType 'application/json' -Body $b -TimeoutSec 120).choices[0].message.content
          $w = ([regex]::Match("$a", 'LOCAL|ESCALATE|INDETERMINATE')).Value; if ($w) { $label = $w } } catch {} }
  $tri[$label]++
  ([ordered]@{ fp=$c.fp; run=$run; ts=(Get-Date).ToString('o'); repo=$c.repo; path=$c.path; category=$c.category; detail=$c.detail; triage=$label; status='new' } | ConvertTo-Json -Compress) | Add-Content $q -Encoding utf8NoBOM }
# catch-up: triage queue items still UNTRIAGED from earlier runs (append-only update lines; latest line per fp wins)
$late = @{}; if (Test-Path $q) { Get-Content $q | % { try { $o = $_ | ConvertFrom-Json; $late[$o.fp] = $o } catch {} } }
$catch = 0; foreach ($o in ($late.Values | ? { $_.triage -eq 'UNTRIAGED' -and $_.run -ne $run })) { if ($i -ge $MaxTriage) { break }; $i++
  $b = @{ model='steward'; max_tokens=8; messages=@(@{ role='user'; content="Triage only. Reply with exactly one word: LOCAL, ESCALATE or INDETERMINATE. Task: in repo $($o.repo), file $($o.path): fix '$($o.category)' ($($o.detail))." }) } | ConvertTo-Json -Depth 5
  try { $a = (Invoke-RestMethod http://127.0.0.1:4000/v1/chat/completions -Method Post -Headers @{ Authorization = "Bearer $mk" } -ContentType 'application/json' -Body $b -TimeoutSec 120).choices[0].message.content; $w = ([regex]::Match("$a", 'LOCAL|ESCALATE|INDETERMINATE')).Value } catch { $w = '' }
  if ($w) { $o.triage = $w; $o.run = $run; $o.ts = (Get-Date).ToString('o'); ($o | ConvertTo-Json -Compress) | Add-Content $q -Encoding utf8NoBOM; $catch++ } }
git -C $repo worktree remove --force $snap 2>$null
$byCat = $found | Group-Object category | Sort Count -Desc | % { "| $($_.Name) | $($_.Count) |" }
$sum = Join-Path $d "$run.md"
@("# $run  (local-only, `$0)", "", ("Sources: " + (($targets | % { "$($_.name) $($_.ref)" }) -join '; ')), "",
  "Candidates found: $($found.Count)  new: $($new.Count)  queue total: $($seen.Count + $new.Count)",
  "New triage: LOCAL $($tri.LOCAL) / ESCALATE $($tri.ESCALATE) / INDETERMINATE $($tri.INDETERMINATE) / UNTRIAGED $($tri.UNTRIAGED)", "",
  "| category | found |", "|---|---|") + $byCat | Set-Content $sum -Encoding utf8NoBOM
$rc = [ordered]@{ job=$run; ts=(Get-Date).ToString('o'); host='X2'; sources=(($targets | % { "$($_.name) $($_.ref)" }) -join '; '); found=$found.Count; new=$new.Count
  triage=("L{0}/E{1}/I{2}/U{3}" -f $tri.LOCAL,$tri.ESCALATE,$tri.INDETERMINATE,$tri.UNTRIAGED); catchup_triaged=$catch; reopened=$reopened; resolved=$resolved; frontier_calls=0; secs=[math]::Round(((Get-Date)-$t0).TotalSeconds,1); summary=$sum }
($rc | ConvertTo-Json -Compress) | Add-Content (Join-Path $cs 'receipts.jsonl'); "receipt: $($rc | ConvertTo-Json -Compress)"; Get-Content $sum
