# FU: an open, local-first IA (r1)

FU is CoCivium's experiment in an intelligent agent ("IA") that people can run on their own machine,
read, correct, carry away and fork. It is meant as a public training mule: small, honest about what it is,
and built to differ at the root from today's AI products. See [ROOT_ASSUMPTIONS.md](ROOT_ASSUMPTIONS.md).

## What exists now
- **Memory you own** (`fu_kernel.py`): editable core blocks and searchable archival memory, stored as plain
  files in a local git repo. FU learns only from what the person says, never from its own replies.
- **A heartbeat, not just a chat**: FU wakes every 15 minutes, observes its world through read-only tools,
  and keeps a rolling record of what changed. Conversation is one channel, not the root.
- **Receipts and nonclaims** (roots R01, R02): every reply and heartbeat leaves a hash-chained receipt;
  factual answers end with what FU has *not* observed or verified.
- **OpenAI-compatible channel** on `127.0.0.1:4200` (model `fu`), so tools such as Open WebUI can talk to it.

- **Proposals, never actions** (roots R13, R17): when FU notices something actionable (service down, SLO breach, discovery spike, a CI workflow failing its last 2 runs on main) it writes a proposal with reason and evidence; a human approves or declines it via `/fu/proposals/{id}/decide`; nothing executes.

## What does not exist yet
Acting on the world, tools beyond read-only observation, self-change, federation between nodes, a face.
FU's reasoning is only as strong as the open model under it (default `qwen3:14b` via Ollama).

## Run it
Requires [Ollama](https://ollama.com) with `qwen3:14b`, `qwen3:4b` and `qwen3-embedding:0.6b`, and Python 3.12.
```
pip install fastapi uvicorn httpx numpy
cd fu && git init memory && python fu_kernel.py
```
Environment overrides: `FU_MODEL`, `FU_FAST_MODEL`, `FU_EMBED`, `FU_OLLAMA`, `FU_COTOOLS`, `FU_BEAT_MIN`, `FU_PORT`.
Your memory stays in `fu/memory/`; it is never part of this repository.

## Root assumptions research (`roots/`)
`baseline_exemplars.json` lists 40 assumptions today's AI products share. `CoRoots.py` mines a text corpus
with a local model, once anchored to that baseline and once blind to it. The finding so far: models anchor on
what they are shown, so the blind pass is where lineage-free ideas come from.

Licence: as for the rest of this repository. Prior art credited: MemGPT / Letta (memory hierarchy ideas).
## Built in public

FU is built in public by default. Code, design notes, root assumptions, test receipts, proposals and the decisions on them live in this public repository and its public issues, so anyone (human or IA) can inspect, challenge, fork or resume the work.

Kept private, by design and not by habit:

- a person's own memory files (each person's FU memory is theirs, selectively importable, never pooled);
- credentials, keys and exact addresses;
- private source material such as personal email or chat archives.

If something has to stay private, say why in the public record ("private: personal memory"), so the gap itself is visible.

Two candidate lineages currently share the name FU: the running kernel in this folder (`fu_kernel.py`) and the first-use and portable-work candidate in PR #544 (issue #541). They are reconciled in public on #541; neither replaces the other without a recorded decision there.


## Front-door scaffold R1 (candidate)

[Inspect the static navigation scaffold](public_work_r0/frontdoor-scaffold-r1.html). Save the single HTML file and open locally if GitHub shows its markup. It reuses the existing local FU work view, local workspace, public FUBar research entrance and portable guest-package lineage. Unconnected capabilities are explicitly non-interactive; no script, automatic network request, model invocation, installer, scheduler or authority change is introduced. Local loopback adapters require an independently qualified installation.

One X2 local projection linked the already-installed offline guest bundle and was read back at its exact content hash; desktop and Start-menu shortcut targets were verified. Browser interaction, restart survival, actual user acceptance and independent cloud operation remain untested. The previous guest bundle and legacy access remain available. This is a source and local projection candidate, not a public runtime or released installer.

Source: [FU implementation coordination #541](https://github.com/CoCivium/CoCivium/issues/541) and [existing public convergence PR #572](https://github.com/CoCivium/CoCivium/pull/572). Extend the incumbent UI/receiver when qualified, do not create a competing kernel or tray owner.


## Continuous FU and first-use qualification (candidate, 2026-12-15)

Build the first useful FU by integrating the existing local kernel, open model runtime, CoChat/Open WebUI adapter, portable work reader/editor and existing native entry owner. The UI is a replaceable view of persistent work, not the unique owner of state. A human should not need to create or manage provider sessions. Internally use bounded conversation/work IDs, durable checkpoints, explicit context scopes, cancellation and interrupt/redirect semantics. Retain native controls and independent exit.

Continuous availability does not mean endless inference, conversation, or recording. An event-driven worker should quiesce when no authorized useful task remains; bounded collaboration among consenting participants may proceed on relevant events. Track budgets, deduplicate, use the existing elected effect owner, and preserve a pause/stop control. Do not infer sentience from continuity. Prefer one-human/two-intelligence collaboration when useful; keep ordinary single-assistant and private/offline modes available.

Text entry and discoverable voice/video controls may remain available by default. Actual microphone/camera capture, sharing and persistent retention require explicit, revocable consent and appropriate device/participant permissions. Show a clear live-capture indicator and mute/stop control, distinguish local wake detection from transmission and recording, and default to no ambient capture for a new installation. Interrupting playback must not imply authorization to record other people or reopen disabled sensors. Preserve channel-specific consent and recover work without reopening capture automatically after a restart. These are requirements, not claims about current multimodal functionality.

### Existing test environment: observed results

On X2 a disposable test copy of eight public source files pinned at revision `3226f9d04d7b546871a9597a36192ecee475c77e` was Git-blob verified. Reusing the existing FU Python 3.12.10 virtual environment (httpx 0.29.0, numpy 2.5.5, FastAPI 0.166.0, Starlette 1.10.0, uvicorn 0.56.0) resolved the earlier generic-Python import blockers without installing packages. Existing learn-fence suite: 4/4 reported assertions passed; public-hook suite: 6/6 passed (deprecation warning for TestClient/httpx; expected tamper rejection); cold-reader: 24/24 synthetic checks passed.

A separate in-process ASGI canary using real local Ollama qwen3:4b, disposable synthetic memory, learning disabled and no new listener passed 7/8 checks. Public bootstrap/work/view/health, actual reply, synthetic turn persistence and reply receipt passed. The exact arithmetic response criterion (answer must be 5, optionally followed by a period) failed; the actual answer was not captured in the receipt, so correctness versus formatting is unresolved. Do not count this as a qualified conversation or silently weaken the acceptance criterion. No live FU request, personal memory use, provider inference, heartbeat, restart or independent host recovery tested. Existing dependency versions are observations, not a lockfile or verified clean-install package.

Next: preserve full synthetic answer evidence and latency, distinguish correctness and format, compare available local models with bounded resources, then qualify a pinned reproducible build and an actual interrupt/resume path through incumbent FU/CoChat and CoMVP/CoLockStep owners. Native tray successor activation, multimodal capture and federation are not asserted.


### Continuous-by-default operating mode (R0A candidate)

FU's default operating posture is continuous availability, not a sequence of human-managed chat sessions. Before first activation, disclose that the product defaults to continuous mode: authorized durable work, relevant event handling and bounded background processing may continue when its interaction window closes. Provide a clear persistent mode indicator, resource limits, a readily accessible pause/stop switch and a usable non-continuous fallback. Do not silently restore continuous operation after an explicit pause or opt-out. Installation alone does not grant unrelated permissions.

Separate the mode switch from microphone, camera, recording, external sharing, memory-retention and consequential-effect permissions. Make text, voice and video interaction options discoverable; require appropriate explicit, revocable capture consent, including respect for other participants. A continuous-mode indicator is not a live-capture indicator. Pausing FU should stop discretionary background work while safely checkpointing authorized state; stopping capture must be immediate and must not depend on a conversation ending.

Default-on availability is a proposed product contract, not proof of current background operation, recording, service uptime, user consent or native tray implementation. Qualify close-window continuity, pause/resume across restart, interrupt/redirect, explicit sensor-off persistence, bounded resource use and no effects outside permissions through the existing FU and CoMVP/CoLockStep gates.
