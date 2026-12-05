# YOU run this (not Claude). Stores a provider API key in your user environment. Value never printed or written to a file.
# r3: -FromClipboard reads the key you just copied in Bitwarden (no typing), then clears the clipboard.
#     Without it: hidden prompt, 3 tries, stray-Enter flush. Prefix checked either way.
param([Parameter(Mandatory)][ValidateSet('OPENAI_API_KEY','ANTHROPIC_API_KEY')][string]$Name, [switch]$FromClipboard)
$prefix = @{ ANTHROPIC_API_KEY = 'sk-ant-'; OPENAI_API_KEY = 'sk-' }[$Name]
function Store($s) { [Environment]::SetEnvironmentVariable($Name, $s, 'User'); "stored $Name in user env (length $($s.Length), prefix ok); value not shown. Tell Claude 'key set'." }
if ($FromClipboard) {
  $s = "$(Get-Clipboard -Raw)".Trim(); Set-Clipboard -Value ' '
  if (-not $s) { 'clipboard empty: copy the key in Bitwarden first, then run again'; exit 1 }
  if (-not $s.StartsWith($prefix)) { "clipboard does not start with '$prefix': not stored (clipboard cleared)"; exit 1 }
  Store $s; exit 0 }
Start-Sleep -Milliseconds 300; while ([Console]::KeyAvailable) { [void][Console]::ReadKey($true) }
for ($i = 1; $i -le 3; $i++) {
  $s = (Read-Host "Paste $Name from Bitwarden, then press Enter once (attempt $i/3, input hidden)" -MaskInput).Trim()
  if (-not $s) { 'empty - try again'; continue }
  if (-not $s.StartsWith($prefix)) { "that does not start with '$prefix' - not stored; try again"; continue }
  Store $s; exit 0 }
'no change after 3 attempts'; exit 1
