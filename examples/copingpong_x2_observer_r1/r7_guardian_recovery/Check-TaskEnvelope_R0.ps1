$ErrorActionPreference='Stop'
$before='D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\task_before_20261130T1423542360987Z.xml'
$task='CoGuardianTrayWatchdogR0'
[xml]$prior=Get-Content -LiteralPath $before -Raw
[xml]$current=Export-ScheduledTask -TaskName $task -ErrorAction Stop
function XmlPart($x,[string]$name){
 $n=$x.SelectSingleNode("//*[local-name()='"+$name+"']")
 if($null -eq $n){return $null}
 # Prefixes might differ but semantic XML names/values same.
 return $n.InnerXml
}
$keys=@('Triggers','Principals','Settings')
$checks=[ordered]@{}
foreach($key in $keys){$checks[$key+'_unchanged']=((XmlPart $prior $key) -ceq (XmlPart $current $key))}
$b=@($prior.Task.Actions.Exec.Command)
$c=@($current.Task.Actions.Exec.Command)
$checks.action_updated_only=($b.Count -eq 1 -and $c.Count -eq 1)
$success=@($checks.Values|Where-Object {$_ -eq $true}).Count -eq $checks.Count
$note=[ordered]@{
 schema='CoCivium.CoGuardian.R7.TaskEnvelopeAfterActionUpgrade.R0'
 observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
 state=if($success){'PASS_EXISTING_TASK_TRIGGERS_PRINCIPAL_SETTINGS_UNCHANGED'}else{'HOLD_TASK_ENVELOPE_DIFF'}
 checks=$checks
 existing_task=$task
 old_task_xml_sha256=(Get-FileHash -LiteralPath $before -Algorithm SHA256).Hash.ToLowerInvariant()
 action_expected='CoGuardianPlusR7_R5.vbs'
 new_task=0
 note='XML namespace-agnostic element InnerXml equality for triggers/principals/settings; no task effects.'
}
$dest=Join-Path $PSScriptRoot ('task_envelope_qa_'+[DateTimeOffset]::UtcNow.ToString('yyyyMMddTHHmmssfffZ')+'.json')
[IO.File]::WriteAllText($dest,($note|ConvertTo-Json -Depth 6)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
$note|ConvertTo-Json -Depth 6 -Compress
if(-not $success){exit 2}
