Option Explicit
Dim sh, fso, root, ps, cmd, code
root = "D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0"
ps = root & "\Invoke-CoGuardianAndR7_R5.ps1"
Set fso = CreateObject("Scripting.FileSystemObject")
If Not fso.FileExists(ps) Then WScript.Quit 2
Set sh = CreateObject("WScript.Shell")
cmd = """C:\Program Files\PowerShell\7\pwsh.exe"" -NoLogo -NoProfile -NonInteractive -WindowStyle Hidden -File """ & ps & """"
code = sh.Run(cmd, 0, True)
WScript.Quit code
