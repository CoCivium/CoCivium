# STATUS — read-only one-glance state of the CoExit stack (safe to run any time)
$u = { param($n) [bool][Environment]::GetEnvironmentVariable($n,'User') }
$p = { param($n) [bool](Get-NetTCPConnection -LocalPort $n -State Listen -ea 0) }
'ollama:11434      ' + (& $p 11434)
'open-webui:8080   ' + (& $p 8080)
'rickbar:8767      ' + (& $p 8767)
'gateway:4000      ' + (& $p 4000)
'keys: OPENAI=' + (& $u 'OPENAI_API_KEY') + ' ANTHROPIC=' + (& $u 'ANTHROPIC_API_KEY') + ' GATEWAY=' + (& $u 'LITELLM_MASTER_KEY') + '  (presence only)'
$kp = Get-AppxPackage -Name '*kdeconnect*' -ea 0 | Select-Object -First 1
$cli = if ($kp) { Get-ChildItem $kp.InstallLocation -Recurse -Filter 'kdeconnect-cli.exe' -ea 0 | Select-Object -First 1 -ExpandProperty FullName }
'kde devices: ' + $(if ($cli) { ((& $cli --list-available --id-name-only 2>&1) -join ' | ') } elseif ($kp) { "pkg $($kp.Version), no cli (pair in app)" } else { 'not installed' })
$er = 'D:\.RickOnLimits\ChatGPT-Export\receipts.jsonl'
'export landed: ' + $(if (Test-Path $er) { (Get-Content $er | Measure-Object).Count } else { 0 })
$t = Get-ScheduledTask -TaskName 'CoCGX02-ExportWatch','CoBackup-OpenWebUI','CoDiscover-Daily','CoDrain-Ingest' -ea 0 | ForEach-Object { $_.TaskName + '=' + $_.State + '/' + (Get-ScheduledTaskInfo $_).LastTaskResult }
'tasks: ' + ($t -join '  ')
'carry notes: ' + ((Get-ChildItem 'D:\.RickOnLimits\ChatGPT-Carry' -Filter '*.md' -ea 0 | Measure-Object).Count)
'PR 518: ' + ((gh pr view 518 --repo CoCivium/CoCivium --json state,mergeable --jq '.state + " " + .mergeable') 2>$null)
$cl = 'D:\.RickOnLimits\CoSteward\gateway\calls.jsonl'; $today=(Get-Date).ToString('yyyy-MM-dd'); $mon=(Get-Date).ToString('yyyy-MM')
$fc = if (Test-Path $cl) { Get-Content $cl | % { try { $_ | ConvertFrom-Json } catch {} } | ? { "$($_.model)" -like 'frontier*' } } else { @() }
$sum = { param($r) '{0:N4}' -f [double](($r | ? { -not $_.blocked } | Measure-Object cost_usd -Sum).Sum) }
'frontier spend USD: today ' + (& $sum ($fc | ? { "$($_.ts)" -like "$today*" })) + '  month ' + (& $sum ($fc | ? { "$($_.ts)" -like "$mon*" })) + '  blocked(all) ' + (($fc | ? blocked).Count) + '  cap: $20 prepaid, auto-reload off'
'steward route: ' + ((Select-String -Path 'D:\.RickOnLimits\CoSteward\gateway\litellm.r1.yaml' -Pattern 'cocivium-steward:\w+').Matches[0].Value)
$dq=@{}; Get-Content 'D:\.RickOnLimits\CoSteward\discovery\queue.jsonl' -ea 0 | % { try { $o=$_|ConvertFrom-Json; $dq[$o.fp]=$o } catch {} }; 'discovery queue: ' + ($dq.Values | ? status -eq 'new').Count + ' open (CoMetrics.ps1 for detail)'
$ds='D:\.RickOnLimits\ChatGPT-Carry\drained\receipts.jsonl'; 'drain: ' + $(if (Test-Path $ds) { $r=(Get-Content $ds -Tail 1|ConvertFrom-Json); "items $($r.ledger_items), sessions $($r.sessions), topics $($r.topics_covered)/$($r.topics), private $($r.private_items)" } else { 'no carry notes yet (see ChatGPT-Carry\CoDrain-Prompts.md)' })
'health (7d SLOs): ' + (((& C:\Python314\python.exe D:\.RickOnLimits\CoSteward\CoHealth.py report) | Select -Skip 1 | ? { $_ -match 'BREACH' } | % { ($_ -split '\s+')[1] }) -join ',' | % { if ($_) { 'BREACH: ' + $_ } else { 'all OK' } })
