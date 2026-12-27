$ErrorActionPreference='Stop'
$s=Get-Content "$PSScriptRoot\renderer_status.json" -Raw | ConvertFrom-Json
$p=Get-CimInstance Win32_Process -Filter "ProcessId=$($s.pid)"
if(-not $p){'HOST_ALREADY_STOPPED';exit}
if($p.CommandLine -notlike ('*'+$PSScriptRoot+'\Start-CoDesktopR5_R6.ps1*')){throw 'PID identity mismatch; no effect'}
Add-Type -Path "$PSScriptRoot\CoDockNative.cs"
Add-Type @'
using System;
using System.Runtime.InteropServices;
public static class StopCoProjection {
 public delegate bool EnumProc(IntPtr h,IntPtr l);
 [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc cb,IntPtr l);
 [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h,out uint pid);
}
'@
$target=[uint32]$s.pid
$cb=[StopCoProjection+EnumProc]{param($h,$l) $windowPid=[uint32]0;[void][StopCoProjection]::GetWindowThreadProcessId($h,[ref]$windowPid);if($windowPid -eq $target){[void][CoDockNative]::PostMessage($h,[CoDockNative]::StopRequest,[IntPtr]::Zero,[IntPtr]::Zero)};return $true}
[void][StopCoProjection]::EnumWindows($cb,[IntPtr]::Zero)
'STOP_REQUEST_POSTED; completion requires last_exit and process readback'
