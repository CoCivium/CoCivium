# FU's keeper. Windows starts it every 15 minutes. It starts what has stopped, lets FU read changed books, and opens the shelf on its day.
# It changes nothing that is running well, and leaves FU alone while it rests. To see what it would do:  fu_keep.ps1 -Look
param([switch]$Look)
$P = "$env:USERPROFILE\Documents\CoPIA"; $py = "$env:LOCALAPPDATA\Programs\Python\Python312"; $pwsh = 'C:\Program Files\PowerShell\7\pwsh.exe'
function Say($d) { if ($Look) { "$d"; return }; ([ordered]@{ t = (Get-Date -f s); who = 'FU-keeper@X2'; kind = 'done'; detail = $d } | ConvertTo-Json -Compress) | Add-Content "$P\fu_sched\events.jsonl" }
function Up($u) { try { (Invoke-WebRequest -UseBasicParsing $u -TimeoutSec 8).StatusCode -eq 200 } catch { $false } }
# A pause lasts an hour, whoever or whatever made it. Only a full stop, typed by a person on FU's page, lasts longer. So a stray click, or a program that wants the guard asleep, cannot keep it asleep quietly.
$z = Get-Item "$P\fu_sched\PAUSE" -EA SilentlyContinue
if ($z) {
  $full = "$(Get-Content $z.FullName -Raw)".Trim() -eq 'FULL'
  if (-not (Up 'http://127.0.0.1:8765/home')) { Say 'started the FU page again, so that somebody can end the pause'; if (-not $Look) { Start-Process "$py\pythonw.exe" -ArgumentList "`"$P\wall_app\wall.py`"" -WorkingDirectory "$P\wall_app" } }
  if ($full -or ((Get-Date) - $z.LastWriteTime).TotalMinutes -lt 60) { if ($Look) { "FU is $(if ($full) { 'stopped by a person' } else { 'resting' }): nothing else to do" }; exit }
  Say 'the hour of rest is over, so FU carries on'; if (-not $Look) { Remove-Item $z.FullName -Force }
}
$cmds = @(Get-CimInstance Win32_Process -Filter "name='pwsh.exe' or name='powershell.exe'" | ForEach-Object { "$($_.CommandLine)" })
if (-not (Up 'http://127.0.0.1:11434/api/version')) { Say 'started the model server again'; if (-not $Look) { Start-Process "$env:LOCALAPPDATA\Programs\Ollama\ollama app.exe" -WindowStyle Hidden } }
if (-not ($cmds -match 'fu_scheduler\.ps1')) { Say 'started the FU scheduler again'; if (-not $Look) { Start-Process conhost.exe -ArgumentList '--headless', "`"$pwsh`"", '-NoProfile', '-File', "`"$P\fu_sched\fu_scheduler.ps1`"" } }
if (-not (Up 'http://127.0.0.1:8765/home')) { Say 'started the FU page again'; if (-not $Look) { Start-Process "$py\pythonw.exe" -ArgumentList "`"$P\wall_app\wall.py`"" -WorkingDirectory "$P\wall_app" } }
if (-not ($cmds -match 'fu_tray\.ps1')) { Say 'put FU back in the corner of the screen'; if (-not $Look) { Start-Process conhost.exe -ArgumentList '--headless', "`"$pwsh`"", '-NoProfile', '-STA', '-File', "`"$P\fu_tray\fu_tray.ps1`"" } }
if (-not $Look) { $r = & "$py\python.exe" -I "$P\lane\code\fu_reread.py" "$P\lane" 2>$null; if ($r -match 'wrote|could not|only') { Say "$r" } }
# The nudge: one note a day at most, with a reason, for whichever larger mind wakes next. See fu/stim/fu_stim.py.
if (Test-Path "$P\stim\shared\.git") { $env:GIT_TERMINAL_PROMPT = '0'; $m = & "$py\python.exe" "$P\lane\code\fu_stim.py" "$P" "$P\stim\shared" $(if ($Look) { '--look' }) 2>$null; if ($Look) { $m } elseif ($m -match 'left note|came back') { Say "$m" } }
# Tuning: FU looks at its own surroundings every time, and tries one setting when the person has been gone for a while. See fu/tune/fu_tune.py.
if (Test-Path "$P\lane\code\fu_tune.py") { $m = & "$py\python.exe" "$P\lane\code\fu_tune.py" "$P" $(if ($Look) { '--look' }) 2>$null; if ($Look) { $m } elseif ($m -and $m -notmatch 'nothing to change') { Say "$m" } }
# Counting up: what is done, and what there is. See fu/count/fu_count.py.
if ((Test-Path "$P\lane\code\fu_count.py")) { $m = & "$py\python.exe" "$P\lane\code\fu_count.py" "$P" $(if ($Look) { '--look' }) 2>$null; if ($Look) { $m } }
# Dreaming: once a night, when nobody is there, inside a sandbox. See fu/dream/fu_dream.py.
if (Test-Path "$P\lane\code\fu_dream.py") { $m = & "$py\python.exe" "$P\lane\code\fu_dream.py" "$P" $(if ($Look) { '--look' }) 2>$null; if ($Look) { $m } elseif ($m -match 'dreamed|did not come|until a person') { Say "$m" } }
# Old chats: takes in an official export when one lands in Downloads, and reads it when nobody is there. Nothing leaves this PC. See fu/home/fu_drain.py.
if (Test-Path "$P\lane\code\fu_drain.py") { $m = & "$py\python.exe" "$P\lane\code\fu_drain.py" "$P" $(if ($Look) { '--look' }) 2>$null; if ($Look) { $m } elseif ($m -match 'came home') { Say "$m" } }
# The shelf: a folder named after its day. It waits if the person has ticked "Hold the shelf" on FU's page, or put a file called HOLD in the folder.
$lists = try { Get-Content "$P\wall\lists.json" -Raw -Encoding UTF8 | ConvertFrom-Json } catch { $null }
if ($null -eq $lists) { Say 'cannot read the lists, so no shelf will open'; exit }
$hold = @($lists | ForEach-Object { $_.items } | Where-Object { $_.done -and $_.text -like 'Hold the shelf*' }).Count -gt 0
foreach ($s in Get-ChildItem "$P\shelf" -Directory -EA SilentlyContinue) {
  $day = [datetime]::MinValue; if (-not [datetime]::TryParse($s.Name, [ref]$day)) { continue }
  if ((Test-Path "$($s.FullName)\OPENED.txt") -or (Get-Date) -lt $day.AddHours(10)) { if ($Look) { "shelf $($s.Name): waiting for its day, or already open" }; continue }
  if ($hold -or (Test-Path "$($s.FullName)\HOLD")) { if ($Look) { "shelf $($s.Name): held" }; continue }
  if ($Look) { "shelf $($s.Name): would open now"; continue }
  $o = powershell -NoProfile -ExecutionPolicy Bypass -File "$($s.FullName)\open_the_shelf.ps1" -Auto 2>&1 | Out-String
  if ($o -match 'OUT|Already out' -and $o -notmatch 'FAILED|STOP') { $o | Set-Content "$($s.FullName)\OPENED.txt" -Encoding UTF8 }; Say "shelf $($s.Name): $(($o -replace '\s+', ' ').Trim())"
}
