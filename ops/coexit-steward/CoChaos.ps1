# CoChaos r0 - controlled failure test: stop the gateway (:4000) and measure how long the EXISTING healers (W09 boot check every
# 15 min) take to bring it back = MTTR. Safety: if not healed within 20 min, restart it ourselves (fallback) and record HEAL_FAILED.
$cs = 'D:\.RickOnLimits\CoSteward'; $t0 = Get-Date; $res = [ordered]@{ job = "CHAOS-$($t0.ToString('yyMMdd-HHmmss'))"; ts = $t0.ToString('o'); target = 'gateway:4000' }
$c = Get-NetTCPConnection -LocalPort 4000 -State Listen -ea 0 | Select -First 1
if (-not $c) { $res.result = 'SKIP_NOT_RUNNING'; ($res | ConvertTo-Json -Compress) | Add-Content "$cs\receipts.jsonl"; exit }
Stop-Process -Id $c.OwningProcess -Force; $res.stopped_at = (Get-Date).ToString('o')
$healed = $false
while (((Get-Date) - $t0).TotalMinutes -lt 20) { Start-Sleep 10; if (Get-NetTCPConnection -LocalPort 4000 -State Listen -ea 0) { $healed = $true; break } }
$res.mttr_seconds = [int]((Get-Date) - $t0).TotalSeconds
if ($healed) { $res.result = 'HEALED_BY_EXISTING_WATCHER'; $res.healer = ((Get-CimInstance Win32_Process -Filter "ProcessId=$((Get-NetTCPConnection -LocalPort 4000 -State Listen | Select -First 1).OwningProcess)").ParentProcessId | % { (Get-Process -Id $_ -ea 0).ProcessName }) }
else { $res.result = 'HEAL_FAILED_FALLBACK_RESTART'; & pwsh -NoProfile -File "$cs\gateway\Start-CoGateway.ps1"; Start-Sleep 20; $res.fallback_listening = [bool](Get-NetTCPConnection -LocalPort 4000 -State Listen -ea 0) }
($res | ConvertTo-Json -Compress) | Add-Content "$cs\receipts.jsonl"
