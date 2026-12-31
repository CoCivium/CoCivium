import sys
from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2]); t = src.read_text(encoding="utf-8-sig")
def r(a, b):
    global t; assert t.count(a) == 1, (t.count(a), a[:80]); t = t.replace(a, b)
r("$ni.ContextMenuStrip=$m\n", r'''# One touch, either button, and the crystal rises. Whoever says "old menu" to it gets the old one from then on. Ctrl and a touch always shows the old one, for repairs.
. "$P\fu_tray\ember.ps1"
$ember=[Ember]::new(); $ember.Home="$P\fu_tray"; $ember.OpenWall=[Action]{ Start-Process $pyw -ArgumentList "`"$P\wall_app\wall.py`"",'--open','--wall' }; $ember.OpenFU=[Action]{ Start-Process $pyw -ArgumentList "`"$P\wall_app\wall.py`"",'--open' }
$ember.OpenMap=[Action]{ $edge="${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe"; if(Test-Path $edge){ Start-Process $edge '--app=https://cocivium.github.io/CoAcademy/comap/','--start-maximized' } else { Start-Process 'https://cocivium.github.io/CoAcademy/comap/' } }
$bringBack=New-Object Windows.Forms.ToolStripMenuItem 'Bring back the crystal'; $bringBack.add_Click({ Remove-Item "$P\fu_tray\ember_choice.txt" -EA 0; $ember.Rise() }); $m.Items.Insert(0,$bringBack)
''')
a = t.index("$ni.add_MouseClick("); b = t.index("\n", a)
t = t[:a] + "$ni.add_MouseClick({ param($s,$e) if($ember.Old -or ([Windows.Forms.Control]::ModifierKeys -band [Windows.Forms.Keys]::Control)){ $bringBack.Visible=$ember.Old; $m.Show([Windows.Forms.Cursor]::Position) } else { $ember.Rise() } })" + t[b:]
out.write_text(t, encoding="utf-8-sig")
