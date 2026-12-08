# CoBreath-Check r0 — read-only. Finds leftovers and stalls; writes BREATH.md + receipt. Never fixes or deletes anything.
$cs = 'D:\.RickOnLimits\CoSteward'; $out = Join-Path $cs 'BREATH.md'; $L = @("# BREATH $(Get-Date -f 'yyyy-MM-dd HH:mm')", '')
$n = 0; function Item($s) { $script:L += "- $s"; $script:n++ }
# 1. scheduled Co* tasks that failed last run (0 = ok, 267011 = not yet run, 267009 = running)
Get-ScheduledTask -TaskName 'Co*','W09*' -ea 0 | Where-Object State -ne 'Disabled' | ForEach-Object {
  $i = Get-ScheduledTaskInfo $_ -ea 0; if ($i -and $i.LastTaskResult -notin 0, 267011, 267009, 267008) { Item "task $($_.TaskName) last result $($i.LastTaskResult) at $($i.LastRunTime)" } }
# 2. leftover git worktrees and temp dirs
foreach ($r in 'C:\Users\Owner\CoCivium', 'D:\CoCivium\RickPublic') { if (Test-Path "$r\.git") {
  git -C $r worktree list 2>$null | Select-Object -Skip 1 | ForEach-Object { Item "leftover worktree in ${r}: $_" } } }
Get-ChildItem $cs -Directory -Filter 'wt-*' -ea 0 | ForEach-Object { Item "leftover temp dir $($_.FullName)" }
# 3. open PRs in CoCivium (a PR is a pending gate, not a failure)
$prs = gh search prs --owner CoCivium --state open --json repository,title,url --limit 300 2>$null | ConvertFrom-Json
foreach ($p in $prs) { Item "open PR (gate): $($p.repository.nameWithOwner) - $($p.title) $($p.url)" }
# 4. receipts in last 48 h that report failure without a later correction
$since = (Get-Date).AddHours(-48)
Get-Content "$cs\receipts.jsonl" -ea 0 | ForEach-Object { try { $_ | ConvertFrom-Json } catch {} } |
  Where-Object { $_.ts -and ([datetime]$_.ts) -gt $since -and (($_ | ConvertTo-Json -Compress) -match ':\s*"[^"]*(FAIL|ERROR|NOT_LISTENING)') } |
  ForEach-Object { Item "receipt flagged: $($_.job) at $($_.ts)" }
# 5. HANDOFF items waiting on Rick (wake condition = Rick) and NEXT deeds
$h = Get-Content "$cs\HANDOFF.md" -Raw -ea 0
if ($h -match '(?s)## Waiting on Rick(.*?)(\n## |\z)') { ($Matches[1] -split "`n" | Where-Object { $_ -match '^\d+\.' }) | ForEach-Object { Item "waiting on rick: $($_.Trim())" } }
([regex]::Matches($h, '(?m)^- NEXT:.*$') | ForEach-Object Value) | ForEach-Object { Item "next deed (agents): $($_.Substring(8))" }
$L += '', "items: $n. read this first on resume; see protocols\CoBreath.md."
$L -join "`n" | Set-Content $out -Encoding utf8NoBOM
('{"job":"CoBreath-Check","ts":"' + (Get-Date).ToString('o') + '","items":' + $n + '}') | Add-Content "$cs\receipts.jsonl"
"BREATH.md written: $n items"
