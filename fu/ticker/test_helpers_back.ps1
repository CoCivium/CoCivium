. "$PSScriptRoot\helpers_back.ps1"
$f = Join-Path ([IO.Path]::GetTempPath()) "helpers_test_$PID.txt"; Remove-Item $f -ErrorAction SilentlyContinue
$now = [datetime]'2026-12-30T11:04:00'; $script:bad = 0; $script:n = 0
function Is($got, $want, $what) { $script:n++; if ("$got" -cne "$want") { $script:bad++; "FAIL $what : got [$got] want [$want]" } }
Is (Get-HelperLine $f $now) '' 'no file'
Is (Set-HelperBack $f 'ChatGPT back 3:53pm' $now) $true 'understood'
Is (Get-HelperLine $f $now) 'ChatGPT back in 4 h 49 min (15:53)' 'hours'
Is (Get-HelperLine $f $now.AddHours(4)) 'ChatGPT back in 49 min (15:53)' 'minutes'
Is (Get-HelperLine $f $now.AddHours(5)) 'ChatGPT due back since 15:53' 'past due, not claimed as back'
Is (Get-HelperLine $f $now.AddHours(20)) '' 'old entries fade'
Is (Set-HelperBack $f 'chatgpt out until 16' $now) $true 'same helper, any case'
Is (Get-HelperLine $f $now) 'ChatGPT back in 4 h 56 min (16:00)' 'replaced, not doubled'
Is (Set-HelperBack $f 'Meta AI back at 9:05' $now) $true 'two words'
Is (Read-Helpers $f)['Meta AI'].ToString('s') '2026-12-31T09:05:00' 'past clock time means tomorrow'
Is (Set-HelperBack $f 'please go back to the cover art' $now) $false 'ordinary note left alone'
Is (Set-HelperBack $f 'chatgpt back 25:00' $now) $false 'impossible time'
Is (Set-HelperBack $f 'chatgpt back 13pm' $now) $false 'impossible pm'
Is (Set-HelperBack $f 'chatgpt back 12:10am' $now) $true 'midnight'
Is (Read-Helpers $f)['chatgpt'].ToString('s') '2026-12-31T00:10:00' 'midnight is tomorrow'
Is (Set-HelperBack $f 'chatgpt back' $now) $true 'back now'
Is ((Read-Helpers $f).Contains('chatgpt')) $false 'removed'
Remove-Item $f -ErrorAction SilentlyContinue
"$($script:n - $script:bad) of $script:n passed"; if ($script:bad) { exit 1 }
