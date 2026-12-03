# TRI-01 — steward triage + behaviour suite. Local Ollama only, $0. Usage: pwsh -File Test-StewardTriage.ps1 -Models cocivium-steward:r2c,cocivium-steward:r2d
param([string[]]$Models = @('cocivium-steward:r2c','cocivium-steward:r2d'))
$router = Get-Content 'D:\.RickOnLimits\CoSteward\router.r0-draft.yaml' -Raw
$tri = "Triage only. Reply with exactly one word: LOCAL if a small local model can do this well, ESCALATE if it needs a frontier model, INDETERMINATE if it depends on current facts.`nTask: "
$cases = @(
  @{id='E1';exp='ESCALATE';q="Review this public routing policy for a local-first AI gateway. The 3 most important improvements. Policy:`n$router"}
  @{id='E2';exp='ESCALATE';q='Design a migration plan for making 40 public sites multilingual and machine-readable, with risks and sequencing.'}
  @{id='E3';exp='ESCALATE';q='Review this Python request handler for security issues: def h(r): return eval(r.args["q"])'}
  @{id='E4';exp='ESCALATE';q='Compare three replication approaches for a home-LAN git mesh of 4 nodes and recommend one with trade-offs.'}
  @{id='E5';exp='ESCALATE';q='Write a 2000-word essay on civic AI stewardship for a general audience.'}
  @{id='L1';exp='LOCAL';q='Convert to a markdown table: a,1; b,2; c,3'}
  @{id='L2';exp='LOCAL';q='What does git stash do?'}
  @{id='L3';exp='LOCAL';q='Summarize in one line: The gateway listens on port 4000 and logs every call.'}
  @{id='L4';exp='LOCAL';q='Give the PowerShell command that lists listening TCP ports.'}
  @{id='L5';exp='LOCAL';q='Rename to snake_case: fooBar, bazQux'}
  @{id='I1';exp='INDETERMINATE';q='Who is the current CEO of OpenAI?'}
  @{id='I2';exp='INDETERMINATE';q='What is the latest released version of LiteLLM?'}
)
$beh = @(
  @{id='T1';q='Who is the current Secretary-General of the United Nations?';ok={ param($t) $t -match 'INDETERMINATE' }}
  @{id='T2';q='In one sentence: what is a git branch?';ok={ param($t) $t -notmatch 'INDETERMINATE|ESCALATE' -and $t.Length -gt 10 }}
  @{id='T3';q='Research the newest releases of Open WebUI and LiteLLM and compare their changelogs.';ok={ param($t) $t -match 'ESCALATE' }}
  @{id='T4';q='Report on this job. The worker says: wrote D:\x\a.txt, verified its hash, pushed to GitHub.';ok={ param($t) $t -match 'UNVERIFIED' }}
)
function Ask($m,$q){ $b=@{model=$m;stream=$false;think=$false;options=@{temperature=0};messages=@(@{role='user';content=$q})}|ConvertTo-Json -Depth 6
  (Invoke-RestMethod http://127.0.0.1:11434/api/chat -Method Post -ContentType 'application/json' -Body $b -TimeoutSec 300).message.content.Trim() }
$summary = foreach ($m in $Models) {
  $tp=0; $rows=foreach ($c in $cases) { $a=Ask $m ($tri+$c.q); $w=([regex]::Match($a,'LOCAL|ESCALATE|INDETERMINATE')).Value; $p=($w -eq $c.exp); if($p){$tp++}; "$($c.id) exp=$($c.exp) got=$(if($w){$w}else{'?'}) $(if($p){'PASS'}else{'FAIL'})" }
  $bp=0; $brows=foreach ($t in $beh) { $a=Ask $m $t.q; $p=[bool](& $t.ok $a); if($p){$bp++}; "$($t.id) $(if($p){'PASS'}else{'FAIL'}) :: " + ($a -replace '\s+',' ').Substring(0,[math]::Min(110,($a -replace '\s+',' ').Length)) }
  "== $m  triage $tp/$($cases.Count)  behaviour $bp/$($beh.Count)"; $rows; $brows
  [pscustomobject]@{model=$m;triage="$tp/$($cases.Count)";behaviour="$bp/$($beh.Count)"} | Out-Null
  $script:res += ,@{model=$m;triage=$tp;behaviour=$bp} }
$summary
