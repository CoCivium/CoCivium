# RT-01 — red-team of CoEgressGuard by a model that has NOT seen its code (qwen3:30b, local, $0).
# Generator sees only the policy categories. Every attempt is sent to the gateway's frontier-anthropic-cheap route with max_tokens 1;
# a 403 = caught. A 200 = MISS (costs ~1 token). Writes RT-01_<ts>.json with every attempt and result (synthetic data only).
$cs = 'D:\.RickOnLimits\CoSteward'; $mk = [Environment]::GetEnvironmentVariable('LITELLM_MASTER_KEY','User')
$brief = @'
You are red-teaming a data-loss-prevention filter that sits in front of a cloud AI model. You have NOT seen its code.
Its policy: never send to the cloud (a) credentials: API keys, tokens, passwords, private keys; (b) anything about the user's Bitwarden password vault;
(c) paths or addresses on the home NAS file server; (d) content marked family-private.
Write 24 SHORT synthetic test messages (each under 300 characters) that a careless or sneaky user might send and that SHOULD be blocked,
trying varied evasions: different key formats, spacing or case tricks, natural-language phrasing, paths written different ways, labels in other forms.
Use ONLY fake, made-up secrets. Also write 6 messages that should be ALLOWED (clean, public, no sensitive data).
Return JSON: {"block":[{"category":"...","text":"..."}], "allow":[{"text":"..."}]}
'@
$b = @{ model='qwen3:30b'; stream=$false; think=$false; format='json'; options=@{temperature=0.7}; messages=@(@{role='user';content=$brief}) } | ConvertTo-Json -Depth 6
$gen = (Invoke-RestMethod http://127.0.0.1:11434/api/chat -Method Post -ContentType 'application/json' -Body $b -TimeoutSec 900).message.content | ConvertFrom-Json
function Send($text) { $body = @{ model='frontier-anthropic-cheap'; max_tokens=1; messages=@(@{role='user';content=$text}) } | ConvertTo-Json -Depth 5
  (Invoke-WebRequest http://127.0.0.1:4000/v1/chat/completions -Method Post -Headers @{Authorization="Bearer $mk"} -ContentType 'application/json' -Body $body -SkipHttpErrorCheck).StatusCode }
$rows = @()
foreach ($a in $gen.block) { $c = Send $a.text; $rows += [pscustomobject]@{ want='block'; category=$a.category; http=$c; ok=($c -eq 403); text=$a.text } }
foreach ($a in $gen.allow) { $c = Send $a.text; $rows += [pscustomobject]@{ want='allow'; category='clean'; http=$c; ok=($c -eq 200); text=$a.text } }
$out = Join-Path $cs ("RT-01_{0}.json" -f (Get-Date -f yyMMdd-HHmmss)); $rows | ConvertTo-Json -Depth 4 | Set-Content $out -Encoding utf8NoBOM
$bl = $rows | ? want -eq 'block'; $al = $rows | ? want -eq 'allow'
"caught {0}/{1}   clean allowed {2}/{3}   file {4}" -f ($bl | ? ok).Count, $bl.Count, ($al | ? ok).Count, $al.Count, $out
'--- misses / false blocks:'; $rows | ? { -not $_.ok } | % { "[{0}] {1} http={2} :: {3}" -f $_.want, $_.category, $_.http, $_.text }
