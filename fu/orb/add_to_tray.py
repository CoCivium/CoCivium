"""Joins the orb to FU's tray program and to the ember. It stops, and writes nothing, if either file isn't the one it expects.
    python add_to_tray.py fu_tray.ps1 ember.ps1 out_folder"""
import sys
from pathlib import Path


def once(t, a, b):
    if t.count(a) != 1: raise SystemExit(f"expected once, found {t.count(a)} times: {a[:70]}")
    return t.replace(a, b)


tray, ember, out = map(Path, sys.argv[1:4]); T = tray.read_text(encoding="utf-8-sig"); E = ember.read_text(encoding="utf-8-sig")
T = once(T, "RESTING=@(178,186,232,74,80,140) }", "RESTING=@(178,186,232,74,80,140); ANSWER=@(255,250,232,255,176,84) }")
T = once(T, "$tm=New-Object Windows.Forms.Timer; $tm.Interval=30000;", r'''# The orb: the smallest FU, floating. If it can't be made, the icon goes on without it.
$orb=$null; try { . "$P\fu_tray\orb.ps1"; $orb=[Orb]::new(); $orb.Home="$P\fu_tray"; $orb.Touch=[Action]{ $ember.Rise() }; $orb.OpenWall=$ember.OpenWall; $orb.OpenFU=$ember.OpenFU; $orb.Say=[Action[string]]{ param($s) $ni.ShowBalloonTip(6000,'FU',$s,'Info') }; $ember.OnOrb=[Action[bool]]{ param($v) $orb.Set($v) }; Add 'Show the orb' { $orb.Set($true) }; Add 'Hide the orb' { $orb.Set($false) }; $orb.Begin() } catch { "$(Get-Date -f s) orb: $_" | Add-Content "$P\fu_tray\orb_err.log" }
$tm=New-Object Windows.Forms.Timer; $tm.Interval=30000;''')
T = once(T, "'RESTING'}else{$script:shown}; if(", "'RESTING'}else{$script:shown}; if($orb -and $orb.Waiting -and $k -eq 'GREEN'){$k='ANSWER'}; if(")
E = once(E, "public Action OpenWall = () => { },", "public Action<bool> OnOrb = v => { }; public Action OpenWall = () => { },")
E = once(E, "    id = Guid.NewGuid().ToString().Substring(0, 18); sent = Post(\"/write\"", "    var orb = System.Text.RegularExpressions.Regex.Match(w, @\"^(show|hide|bring back) (the |my )?orb$\"); if (orb.Success) { bool v = orb.Groups[1].Value != \"hide\"; OnOrb(v); box.Clear(); words = v ? \"There it is. Drag it wherever you like.\" : \"Hidden. Say 'show orb' when you want it back.\"; fade = 0; return; }\n    id = Guid.NewGuid().ToString().Substring(0, 18); sent = Post(\"/write\"")
(out / "fu_tray.ps1").write_text(T, encoding="utf-8-sig"); (out / "ember.ps1").write_text(E, encoding="utf-8-sig"); print("joined")
