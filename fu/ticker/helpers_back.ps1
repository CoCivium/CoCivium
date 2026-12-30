# Who is out, and when are they back? Used by the FU ticker, so nobody has to remember or keep checking.
# Type in the ticker's box:  chatgpt back 3:53pm   |   chatgpt back   (= back now)
# Works in Windows PowerShell 5.1 and PowerShell 7. Plain text store, one line each: name|time due back

function Read-Helpers([string]$File) {
  $h = [ordered]@{}
  if (Test-Path $File) { foreach ($l in @(Get-Content $File)) {
    $p = $l -split '\|', 2; $t = [datetime]::MinValue
    if ($p.Count -eq 2 -and [datetime]::TryParseExact($p[1], 's', [Globalization.CultureInfo]::InvariantCulture, 'None', [ref]$t)) { $h[$p[0]] = $t } } }
  return $h
}

function Set-HelperBack([string]$File, [string]$Message, [datetime]$Now) {
  # Returns $true if the message was about a helper, so the ticker knows it was understood.
  if ($Message -notmatch '^\s*([A-Za-z][\w ]{0,18}?)\s+(?:is\s+)?(?:back|out until)(?:\s+(?:at\s+)?(\d{1,2}(?::\d{2})?)\s*([ap]m)?)?\s*$') { return $false }
  $name = $Matches[1]; $clock = $Matches[2]; $ampm = $Matches[3]
  $h = Read-Helpers $File
  foreach ($k in @($h.Keys)) { if ($k -eq $name) { $name = $k } }   # keep the spelling first used
  if (-not $clock) { $h.Remove($name) }
  else {
    $hr, $mn = $clock -split ':'; $hr = [int]$hr; $mn = [int]$mn
    if ($ampm) { if ($hr -lt 1 -or $hr -gt 12) { return $false }; $hr = $hr % 12; if ($ampm -eq 'pm') { $hr += 12 } }
    if ($hr -gt 23 -or $mn -gt 59) { return $false }
    $due = $Now.Date.AddHours($hr).AddMinutes($mn); if ($due -le $Now) { $due = $due.AddDays(1) }
    $h[$name] = $due
  }
  Set-Content $File @($h.Keys | ForEach-Object { "$_|$($h[$_].ToString('s'))" }) -Encoding ASCII
  return $true
}

function Get-HelperLine([string]$File, [datetime]$Now) {
  # "ChatGPT back in 2 h 5 min (15:53)". Past its time it says "due back since", never "is back": nobody checked.
  $h = Read-Helpers $File
  $out = foreach ($n in $h.Keys) {
    $m = [int][math]::Ceiling(($h[$n] - $Now).TotalMinutes)
    if ($m -gt 60) { "$n back in $([math]::Floor($m / 60)) h $($m % 60) min ($($h[$n].ToString('HH:mm')))" }
    elseif ($m -gt 0) { "$n back in $m min ($($h[$n].ToString('HH:mm')))" }
    elseif ($m -gt -720) { "$n due back since $($h[$n].ToString('HH:mm'))" }
  }
  return (@($out) -join ', ')
}
