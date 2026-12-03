# CoMetrics r0 — read-only throughput view of the CoSteward loop (receipts, gateway calls, discovery queue). $0, local.
$cs = 'D:\.RickOnLimits\CoSteward'
$rc = Get-Content "$cs\receipts.jsonl" -ea 0 | % { try { $_ | ConvertFrom-Json } catch {} }
$cl = Get-Content "$cs\gateway\calls.jsonl" -ea 0 | % { try { $_ | ConvertFrom-Json } catch {} }
$q = @{}; Get-Content "$cs\discovery\queue.jsonl" -ea 0 | % { try { $o = $_ | ConvertFrom-Json; $q[$o.fp] = $o } catch {} }
'== jobs with receipts, by day (last 7)'
$rc | ? ts | Group-Object { "$($_.ts)".Substring(0,10) } | Sort Name | Select -Last 7 | % { '{0}  {1,3} jobs  ({2})' -f $_.Name, $_.Count, ((($_.Group.job | % { ($_ -split '[-_]')[0] }) | Group | % { "$($_.Name)x$($_.Count)" }) -join ' ') }
'== gateway calls'
$cl | Group-Object { if ("$($_.model)" -like 'frontier*') { 'frontier' } else { 'local' } } | % { $g=$_.Group; '{0,-9} calls {1,4}  blocked {2,3}  usd {3:N4}' -f $_.Name, $g.Count, ($g | ? blocked).Count, [double](($g | ? { -not $_.blocked } | Measure-Object cost_usd -Sum).Sum) }
$all = $cl.Count; $fr = ($cl | ? { "$($_.model)" -like 'frontier*' -and -not $_.blocked }).Count
if ($all) { 'escalation share (allowed frontier / all calls): {0:P1}' -f ($fr / $all) }
'== discovery queue (latest state per item)'
'open items: ' + ($q.Values | ? status -eq 'new').Count + '   by repo: ' + ((($q.Values | Group repo) | % { "$($_.Name)=$($_.Count)" }) -join ' ') + '   by triage: ' + ((($q.Values | Group triage) | % { "$($_.Name)=$($_.Count)" }) -join ' ')
($q.Values | Group category | Sort Count -Desc | % { '  {0,-20} {1,4}' -f $_.Name, $_.Count })
