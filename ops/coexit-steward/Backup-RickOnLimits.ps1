# Backup-RickOnLimits r0 - nightly copy of D:\.RickOnLimits (HANDOFF, receipts, gateway, scripts, drain ledger, Open WebUI DB backups)
# to E: (separate physical disk), plus an export of all enabled scheduled-task definitions so X2's automation is rebuildable.
# Mirror excludes worktrees, discovery repo mirrors and temp dirs (all re-creatable). Daily zip of CoSteward kept 30 days. Receipt.
$ErrorActionPreference = 'Continue'; $src = 'D:\.RickOnLimits'; $dst = 'E:\CoBackup\RickOnLimits'; $cs = "$src\CoSteward"; $ts = Get-Date -f 'yyMMdd-HHmmss'
$tx = "$cs\tasks_export"; New-Item -ItemType Directory -Force $tx | Out-Null
$tasks = Get-ScheduledTask | ? { $_.State -ne 'Disabled' -and $_.TaskPath -eq '\' }
foreach ($t in $tasks) { try { Export-ScheduledTask -TaskName $t.TaskName | Set-Content (Join-Path $tx ($t.TaskName + '.xml')) -Encoding unicode } catch {} }
New-Item -ItemType Directory -Force $dst | Out-Null
$log = "$env:TEMP\robocopy_rickonlimits_$ts.log"
$rargs = @($src, $dst, '/MIR', '/R:1', '/W:1', '/NP', '/NFL', '/NDL', '/XJ', '/XD', 'wt-*', 'repos', 'snap-cocivium', 'swh_tmp', "/LOG:$log")
& robocopy.exe @rargs | Out-Null; $rcode = $LASTEXITCODE
$zdir = 'E:\CoBackup\CoSteward_daily'; New-Item -ItemType Directory -Force $zdir | Out-Null; $zip = Join-Path $zdir "CoSteward_$ts.zip"
& C:\Python314\python.exe -c "import zipfile,os,sys;s,z=sys.argv[1],sys.argv[2];X=('wt-','discovery','swh_tmp','sites','__pycache__');n=0`nwith zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as Z:`n for dp,dns,fns in os.walk(s):`n  dns[:]=[d for d in dns if not d.startswith(X)]`n  for f in fns:`n   p=os.path.join(dp,f)`n   try: Z.write(p,os.path.relpath(p,s)); n+=1`n   except OSError: pass`nprint(n)" $cs $zip
Get-ChildItem $zdir -Filter 'CoSteward_*.zip' | Sort LastWriteTime -Descending | Select -Skip 30 | Remove-Item -ErrorAction SilentlyContinue
# r2: off-machine copy to the family NAS (Server, RAID): ONE zip of D:\.RickOnLimits per night (fast over SMB), keep 14
$nasDir = '\\10.50.4.161\home\X2_Backups'; $nrc = -1
if (Test-Path '\\10.50.4.161\home') { New-Item -ItemType Directory -Force $nasDir | Out-Null; $full = "$env:TEMP\RickOnLimits_$ts.zip"
  & C:\Python314\python.exe -c "import zipfile,os,sys;s,z=sys.argv[1],sys.argv[2];X=('wt-','repos','snap-cocivium','swh_tmp','__pycache__');n=0`nwith zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,allowZip64=True) as Z:`n for dp,dns,fns in os.walk(s):`n  dns[:]=[d for d in dns if not d.startswith(X)]`n  for f in fns:`n   p=os.path.join(dp,f)`n   try: Z.write(p,os.path.relpath(p,s)); n+=1`n   except OSError: pass`nprint(n)" $src $full | Out-Null
  Copy-Item $full $nasDir -Force; $nz = Join-Path $nasDir (Split-Path $full -Leaf)
  if ((Test-Path $nz) -and ((Get-FileHash $nz).Hash -eq (Get-FileHash $full).Hash)) { $nrc = 0 } else { $nrc = 9 }; Remove-Item $full -ea SilentlyContinue
  Get-ChildItem $nasDir -Filter 'RickOnLimits_*.zip' | Sort LastWriteTime -Descending | Select -Skip 14 | Remove-Item -ea SilentlyContinue }
$summary = (Get-Content $log -ea 0 | Select-String '^\s*(Files|Bytes)\s*:' | % { ($_.Line -replace '\s+',' ').Trim() }) -join ' | '
([ordered]@{ job = "BACKUP-ROL-$ts"; ts = (Get-Date).ToString('o'); src = $src; dst = $dst; robocopy_exit = $rcode; robocopy_ok = ($rcode -lt 8); summary = $summary
  tasks_exported = $tasks.Count; daily_zip = $zip; zip_sha256 = (Get-FileHash $zip).Hash.ToLower(); offsite = $(if ($nrc -ge 0 -and $nrc -lt 8) { 'Server NAS \\10.50.4.161\home\X2_Backups zip ok (hash verified)' } else { 'Server NAS FAILED/unreachable (' + $nrc + ')' }) } | ConvertTo-Json -Compress) | Add-Content "$cs\receipts.jsonl"
"robocopy exit $rcode ; $summary ; tasks exported $($tasks.Count) ; zip $zip"
