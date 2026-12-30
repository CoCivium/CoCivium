"""Build the FU tray with health colours (R2) from the exact tray now installed.

usage: python build_tray_r2.py <installed fu_tray.ps1> <new file>
Refuses any source other than the one it was written for, and never writes over its input.
"""
import hashlib, os, sys

PIN = "534d1e85387b5f295b2999371d539dc83d3114c58bcd29623f1a2f59a1ce5d83"
src_path, out_path = sys.argv[1:3]
src = open(src_path, "rb").read()
if hashlib.sha256(src).hexdigest() != PIN:
    sys.exit("HOLD: installed tray differs from the reviewed one; nothing written")
if os.path.exists(out_path):
    sys.exit("HOLD: output already exists; nothing written")
t = src.decode("utf-8")

def sub(a, b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
i=t.index('$bmp=New-Object'); j=t.index("$m=New-Object Windows.Forms.ContextMenuStrip")
t=t[:i]+r'''# Health R2: the icon is green, amber or red from fu_health_v2.py, which this tray runs itself once a minute.
$hjson="$P\fu_sched\health_v2.json"; $htext="$P\fu_sched\health_v2.txt"; $hscript="$P\tools\fu_health_v2.py"
$pyw="$env:LOCALAPPDATA\Programs\Python\Python312\pythonw.exe"
function New-FuIcon($red,$green,$blue) {
  $bmp=New-Object Drawing.Bitmap 32,32; $gr=[Drawing.Graphics]::FromImage($bmp); $gr.SmoothingMode='AntiAlias'; $gr.TextRenderingHint='AntiAliasGridFit'; $gr.Clear([Drawing.Color]::Transparent)
  $gr.FillEllipse((New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb($red,$green,$blue))),0,0,31,31); $gr.DrawString('FU',(New-Object Drawing.Font 'Segoe UI',12,([Drawing.FontStyle]::Bold)),[Drawing.Brushes]::White,1,4)
  [Drawing.Icon]::FromHandle($bmp.GetHicon()) }
$icons=@{ GREEN=(New-FuIcon 47 125 79); AMBER=(New-FuIcon 190 120 10); RED=(New-FuIcon 200 35 35); CHECKING=(New-FuIcon 110 110 110) }
$ni=New-Object Windows.Forms.NotifyIcon; $ni.Icon=$icons.CHECKING; $ni.Visible=$true
$script:started=Get-Date; $script:shown='CHECKING'; $script:probe=$null; $script:probeAt=[datetime]::MinValue
function Start-Probe { if(((Get-Date)-$script:probeAt).TotalSeconds -lt 55){return}; if($script:probe -and -not $script:probe.HasExited){return}
  $script:probeAt=Get-Date; try { $script:probe=Start-Process $pyw -ArgumentList '-I',"`"$hscript`"",'--out',"`"$hjson`"" -WindowStyle Hidden -PassThru } catch { $script:probe=$null } }
function Get-Health { $state='RED'; $say='health check is not running'; $at=''
  try { $h=Get-Content $hjson -Raw -EA Stop | ConvertFrom-Json; $age=[DateTimeOffset]::UtcNow.ToUnixTimeSeconds()-[int64]$h.observed_epoch
    if($h.schema -eq 'CoCivium.FU.Health.v2' -and $age -ge -60 -and $age -le 300 -and $icons.ContainsKey([string]$h.state)){ $state=[string]$h.state; $say=[string]$h.summary; $at=' at '+[DateTimeOffset]::FromUnixTimeSeconds([int64]$h.observed_epoch).LocalDateTime.ToString('HH:mm') } } catch {}
  if(-not $at -and ((Get-Date)-$script:started).TotalSeconds -lt 120){ $state='CHECKING'; $say='first health check running' }
  @{state=$state; say=$say; at=$at} }
function Status { Start-Probe; $now=Get-Health; $day=Get-Date -f yyyyMMdd
  $rows=@(Get-Content "$P\autoevo\log.csv" -EA 0 | ? { $_ -like "$day,*" -and $_ -notlike '*_calibration*' }); $pass=@($rows|?{$_ -match ',True,'}).Count
  $t="FU $($now.state)$($now.at)`nToday: $pass/$($rows.Count) gated passes`n$($now.say)"; if($t.Length -gt 127){$t=$t.Substring(0,124)+'...'}; $ni.Text=$t
  if($now.state -ne $script:shown){ $ni.Icon=$icons[$now.state]
    if($now.state -eq 'RED'){ $ni.ShowBalloonTip(8000,'FU needs attention',$now.say,'Warning') } elseif($script:shown -eq 'RED'){ $ni.ShowBalloonTip(3000,'FU is back',$now.say,'Info') }
    $script:shown=$now.state } }
'''+t[j:]
sub("Add 'Daily brief'","Add 'Health details' { Start-Process notepad.exe $htext }\nAdd 'Daily brief'")
t=t.replace('\r\n','\n').rstrip('\n')+'\n'
with open(out_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(t)
print(hashlib.sha256(t.encode("utf-8")).hexdigest())
