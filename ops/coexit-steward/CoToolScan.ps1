# CoToolScan r0 - weekly inventory of tools/toolchains on X2 so sessions DISCOVER their tools instead of forgetting them.
# Writes TOOLS.json + TOOLS.md (read alongside TOOLBELT.md) and a receipt. Read-only. Versions only; never secrets.
$cs = 'D:\.RickOnLimits\CoSteward'; $ts = Get-Date -f 'yyMMdd-HHmmss'; $t = [ordered]@{ scanned = (Get-Date).ToString('o'); host = 'X2' }
function V($cmd, $arg = '--version') { try { $c = Get-Command $cmd -ea Stop; $v = (& $c.Source $arg 2>&1 | Select -First 1) -as [string]; [ordered]@{ path = $c.Source; version = $v.Trim() } } catch { $null } }
$t.cli = [ordered]@{}; foreach ($c in 'pwsh','git','gh','node','npm','npx','python','py','uv','ollama','docker','winget','choco','scoop','code','ffmpeg','7z','curl','rclone','restic','robocopy','litellm','wsl') { $r = V $c; if ($r) { $t.cli[$c] = $r } }
$t.python314 = (& C:\Python314\python.exe -m pip list --format=freeze 2>$null) -join '; '
$t.npm_global = (& npm ls -g --depth=0 --parseable 2>$null | % { Split-Path $_ -Leaf } | ? { $_ -and $_ -ne 'node_modules' }) -join ', '
try { $t.ollama_models = (Invoke-RestMethod http://127.0.0.1:11434/api/tags -TimeoutSec 10).models | % { "$($_.name) ($([math]::Round($_.size/1GB,1)) GB)" } } catch { $t.ollama_models = 'ollama not reachable' }
$t.gateway_routes = try { (Invoke-RestMethod http://127.0.0.1:4000/v1/models -Headers @{ Authorization = 'Bearer ' + [Environment]::GetEnvironmentVariable('LITELLM_MASTER_KEY','User') } -TimeoutSec 10).data.id -join ', ' } catch { 'gateway not reachable' }
$t.listening = Get-NetTCPConnection -State Listen -ea 0 | ? { $_.LocalAddress -in '127.0.0.1','0.0.0.0','::' -and $_.LocalPort -lt 20000 } | % { $p = Get-Process -Id $_.OwningProcess -ea 0; "$($_.LocalPort):$($p.ProcessName)" } | Sort -Unique
$t.scheduled = Get-ScheduledTask | ? { $_.State -ne 'Disabled' -and $_.TaskPath -eq '\' } | % { $_.TaskName } | Sort
$t.claude_mcp = try { ((Get-Content "$env:APPDATA\Claude\claude_desktop_config.json" -Raw | ConvertFrom-Json).mcpServers.PSObject.Properties.Name) -join ', ' } catch { '' }
$t.vscode_ext = try { (& code --list-extensions 2>$null) -join ', ' } catch { '' }
$t | ConvertTo-Json -Depth 5 | Set-Content "$cs\TOOLS.json" -Encoding utf8NoBOM
$md = @("# X2 TOOLS (auto, CoToolScan $ts) - read with TOOLBELT.md", '', '## CLIs') + ($t.cli.GetEnumerator() | % { "- $($_.Key): $($_.Value.version)" }) + @('', "## Ollama models", ($t.ollama_models | % { "- $_" }), '', "## Gateway routes: $($t.gateway_routes)", '', "## Claude MCP servers: $($t.claude_mcp)", '', "## Listening local ports: $($t.listening -join ', ')", '', "## Scheduled tasks ($(@($t.scheduled).Count)): $($t.scheduled -join ', ')", '', "## npm global: $($t.npm_global)", '', "## VS Code extensions: $($t.vscode_ext)")
$md | Set-Content "$cs\TOOLS.md" -Encoding utf8NoBOM
([ordered]@{ job = "TOOLSCAN-$ts"; ts = (Get-Date).ToString('o'); clis = $t.cli.Count; models = @($t.ollama_models).Count; tasks = @($t.scheduled).Count; out = "$cs\TOOLS.md" } | ConvertTo-Json -Compress) | Add-Content "$cs\receipts.jsonl"
"CLIs $($t.cli.Count): $($t.cli.Keys -join ', ')"; "models $(@($t.ollama_models).Count), tasks $(@($t.scheduled).Count), mcp: $($t.claude_mcp)"
