$dir = 'D:\.RickOnLimits\ChatGPT-Carry'; $rcpt = Join-Path $dir 'receipts.jsonl'
$seen = @{}; if (Test-Path $rcpt) { Get-Content $rcpt | ForEach-Object { try { $seen[($_ | ConvertFrom-Json).sha256] = 1 } catch {} } }
$Host.UI.RawUI.WindowTitle = 'CGX-01 catcher (Ctrl+C to stop)'
Write-Host "CGX catcher armed -> $dir  (copies < 500 chars ignored)" -f Green
$last = ''
while ($true) {
  Start-Sleep -Milliseconds 800
  $t = Get-Clipboard -Raw -ea 0
  if (-not $t -or $t -eq $last -or $t.Length -lt 500) { continue }
  $last = $t
  $sha = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([Text.Encoding]::UTF8.GetBytes($t))).ToLower()
  if ($seen[$sha]) { Write-Host 'duplicate, skipped' -f DarkGray; continue }
  $first = ($t -split "`n" | Where-Object { $_.Trim() -and $_ -notmatch '^### Co' } | Select-Object -First 1).Trim()
  $slug = ($first -replace '[^\w\- ]','' -replace '\s+','-'); if ($slug.Length -gt 50) { $slug = $slug.Substring(0,50) }
  $kind = if ($t -match '^\s*### CoCarry') { 'carry' } elseif ($t -match '^\s*### CoMemory') { 'memory' } elseif ($t -match '^\s*### CoInventory') { 'inventory' } else { 'raw' }
  $name = '{0}_{1}_{2}.md' -f (Get-Date -f 'yyMMdd-HHmmss'), $kind, $slug
  Set-Content -LiteralPath (Join-Path $dir $name) -Value $t -Encoding utf8NoBOM
  $seen[$sha] = 1
  ([ordered]@{ ts=(Get-Date).ToString('o'); file=$name; kind=$kind; chars=$t.Length; sha256=$sha } | ConvertTo-Json -Compress) | Add-Content $rcpt
  Write-Host "saved $name ($($t.Length) chars)" -f Cyan; [console]::Beep(880,120)
}
