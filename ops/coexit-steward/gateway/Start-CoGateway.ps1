# Starts the CoSteward LiteLLM gateway (127.0.0.1:4000; r1 = local + Anthropic if present, else r0 local-only; keys from user env). Safe to call when already running.
if (Get-NetTCPConnection -LocalPort 4000 -State Listen -ea 0) { exit 0 }
$gw = 'D:\.RickOnLimits\CoSteward\gateway'
$env:LITELLM_MASTER_KEY = [Environment]::GetEnvironmentVariable('LITELLM_MASTER_KEY','User')
if (-not $env:LITELLM_MASTER_KEY) { exit 2 }
foreach ($k in 'ANTHROPIC_API_KEY','OPENAI_API_KEY') { $v=[Environment]::GetEnvironmentVariable($k,'User'); if ($v) { Set-Item "env:$k" $v } }
$cfg = if (Test-Path "$gw\litellm.r1.yaml") { 'litellm.r1.yaml' } else { 'litellm.r0.yaml' }
$env:PYTHONUTF8 = '1'; $env:PYTHONIOENCODING = 'utf-8'
$exe = Join-Path $env:USERPROFILE '.local\bin\litellm.exe'
Start-Process -FilePath $exe -ArgumentList '--config', "`"$gw\$cfg`"", '--host', '127.0.0.1', '--port', '4000' -WindowStyle Hidden -RedirectStandardOutput "$gw\litellm.log" -RedirectStandardError "$gw\litellm.log.err"
