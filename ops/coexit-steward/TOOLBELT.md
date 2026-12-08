# X2 TOOLBELT (read FIRST, before asking Rick to do anything)

Also read **TOOLS.md** (auto-generated weekly by CoToolScan: every CLI, model, route, port, task and MCP server actually present) and run `python CoHealth.py report` (SLOs: availability, freshness, error budgets).

Rule zero: **Rick is not the relay.** If a step needs a shell, files, models or GitHub, use the tools below.
Ask Rick only for genuine gates: keys/credentials, money, publishing, deleting, canon. Never put an interactive
prompt inside a multi-line paste. If a tool is missing, check section 1 before concluding it is gone.

## 1. How a session reaches X2
| Path | How to tell it works | If missing |
|---|---|---|
| Claude desktop app bridge -> **Desktop Commander** (local install, `node ...\npm\node_modules\@wonderwhy-er\desktop-commander\dist\index.js`) | tools named `...desktop-commander__start_process` load via ToolSearch | Claude app closed or DC failed: Rick opens Claude (Startup shortcut exists). Config backup: `%APPDATA%\Claude\claude_desktop_config.json.bak-*` |
| Device file tools (`device_list_dir / stage / commit`) | list `D:\.RickOnLimits\CoSteward` | works without DC; can read/write connected folders only |
| Desktop Commander **Remote** (separate product, running since 11-20) | desktop shortcut "Desktop Commander Remote" | not required |

Shell in DC: `pwsh` (7.6). Python: `C:\Python314\python.exe`; LiteLLM's python (can import the egress guard): `%APPDATA%\uv\tools\litellm\Scripts\python.exe`.

## 2. Services (check: `pwsh -File D:\.RickOnLimits\CoSteward\STATUS.ps1`)
- Ollama `:11434`: models incl. `cocivium-steward:r2e` (triage 12/12), qwen3:14b/30b, embeddings
- Gateway (LiteLLM) `:4000`, `gateway\litellm.r1.yaml`; routes `steward | fast | big` (local, $0) and `frontier-anthropic | frontier-anthropic-cheap` (paid, $20 prepaid cap, every call passes `co_egress_guard.py`, fail-closed). Master key in user env `LITELLM_MASTER_KEY`; start: `gateway\Start-CoGateway.ps1`
- Open WebUI `:8080` (Ollama + gateway connections); rickBar `:8767` (r46_comx)
- GitHub: `gh` CLI authenticated; repo clone `C:\Users\Owner\CoCivium` (shared checkout: do NOT pull/checkout there; use `git worktree add` from `origin/main`)

- CoTools read-only API `:4100` (cotools\CoToolServer.py): /health /status /discovery /accounts /sessions /receipts /toolbelt. Registered in CoChat as a tool server; never exposes the drain or secrets.

## 3. Scheduled (machine-owned, no human)
CoDiscover-Daily 03:17 · CoRollup-Daily 04:17 (lossless zip of >7-day samples/runs) · CoBackup-RickOnLimits 02:47 (-> E: + Server NAS zip, task XML export) · CoHealth-5Min (SLO probe + heals gateway/cotools; MTTR 43 s measured) · CoToolScan-Weekly Sun 05:17 · CoDrain-Ingest 15 min · CoCGX02-ExportWatch 15 min · CoBackup-OpenWebUI nightly · CoBoot-Status at login (+3 min) · W09 X2 BootCheck (heals listed services)

## 4. Scripts (all in `D:\.RickOnLimits\CoSteward` unless noted)
STATUS.ps1 · CoMetrics.ps1 · discovery\CoDiscover.ps1 (queue `discovery\queue.jsonl`) · CoIndex.py (`find <words>`) · CoLexCensus.py · CoCensus2.py · CoRollup.py · colex_census\DupConfirm.py / DupHardlink.py · Test-StewardTriage.ps1 · Test-EgressRedTeam.ps1 · gateway\Set-CoProviderKey.ps1 (Rick only, `-FromClipboard`) · ChatGPT-Carry\CoDrainIngest.py

## 4b. Attention ledger
Append one line per human turn to attention_turns.jsonl ({ts, session, relay}); relay=true when the human had to DO something (paste/click/copy) rather than decide. python CoAttention.py reports relay share and jobs per turn. Goal: relay share < 0.10, jobs per turn > 5.

## 4c. Accounts + sessions registry (private)
`registry\CoRegistry.py list|find|set`: every AI/email/code/infra account and live session lane, METADATA ONLY (credential_ref points at a Bitwarden item, never contains it). Private: never published, never sent to frontier models.

## 5. Memory of work (not chat)
HANDOFF.md (current state + next deeds) · receipts.jsonl (one job = one receipt) · repo `ops/coexit-steward/` (landed code) · CoFarm (proof substrate) · CoIndex receiver inbox `D:\CoCivium\CoFarm\CoIndex\programmatic_receiver_endpoint\inbox` (advisory requests to other lanes)

## 6. Landing pattern (no relay)
worktree from `origin/main` -> new branch `claude/<topic>-<yyyymmdd>` -> secret scan -> push -> readback head == remote -> `gh pr create` -> merge only with Rick's standing approval -> receipt -> HANDOFF line.

## 6b. Durable public history
All 13 public CoCivium repos push to Software Heritage via webhook (push events). Anything landed in a public repo is archived globally with full history.

## 7. Private, never leaves X2 unreviewed
`ChatGPT-Carry\drained\*` (ChatGPT memory/inventory, all private by default) · anything under secret/credential/vault-named folders (skip) · keys (presence checks only, never values)
