# YOU run this (not Claude). Stores a provider API key in your user environment. Input is hidden; the value is never printed or written to a file.
# r2: retries on empty input (stray Enter from pasting the command), checks the key prefix, shows only length.
param([Parameter(Mandatory)][ValidateSet('OPENAI_API_KEY','ANTHROPIC_API_KEY')][string]$Name)
$prefix = @{ ANTHROPIC_API_KEY = 'sk-ant-'; OPENAI_API_KEY = 'sk-' }[$Name]
Start-Sleep -Milliseconds 300; while ([Console]::KeyAvailable) { [void][Console]::ReadKey($true) }   # drop stray keystrokes
for ($i = 1; $i -le 3; $i++) {
  $s = (Read-Host "Paste $Name from Bitwarden, then press Enter once (attempt $i/3, input hidden)" -MaskInput).Trim()
  if (-not $s) { 'empty - try again (copy the key in Bitwarden first, then Ctrl+V or right-click here)'; continue }
  if (-not $s.StartsWith($prefix)) { "that does not start with '$prefix' - not stored; try again"; continue }
  [Environment]::SetEnvironmentVariable($Name, $s, 'User')
  "stored $Name in user env (length $($s.Length), prefix ok); value not shown. Tell Claude 'key set'."; exit 0 }
'no change after 3 attempts'; exit 1
