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


### CoSynthSong+ / CoStim+ / CoUSD+ (adaptive dreamtime stimulus candidate)

Continuous FU can expose a quiet, optional perceptible activity layer alongside its text, voice and visual interfaces. CoSynthSong+ is a candidate term for an original sound identity, sonification of qualified activity, and an experiment in selecting useful stimulus patterns. Distinguish generated ambience from observed work. Sound can be muted independently of FU; silence is a valid setting. Audio does not require microphone capture and must not leak private state. A sound signature is not evidence of activity, contact or sentience.

The underlying machine-readable stimulus may take the form of a seeded random sequence, slowly correlated sequence, a rights-cleared observation, contrasting relational fragments, a question, or a counterexample. Physical audio is only one representation; numeric perturbations, token selections and semantic stimuli are different mechanisms and must be evaluated separately. Do not assume that white/brown noise improves cognition or dreams. CoStim is the bounded stimulus/proposal layer, CoThunk the reasoning analogue, CoSynthSong an optional sensory projection and adaptive stimulus experiment. Reuse [CoOmni context/resource fabric](../docs/Architecture/COOMNI_CONTEXT_RESOURCE_FABRIC_R0_20261024.md), [CoRenewal selective amplification](../docs/Architecture/CORENEWAL_SELECTIVE_AMPLIFICATION_R0_20261026.md), [CoNoiseSea/CoRelevanceHorizon](../ai/evolution-deltas/2026-09-24/coevo-relevance-backlog-selfscope-r1.json), [CoDream idle reflection](../docs/Architecture/COCOPY_COACKREWISE_DAILY_CONTINUITY_R0_20261026.md), and the [public CoUSD dreamtime lineage](../docs/Journal/2026-11-15-ocean-and-minds-that-study.md#codream-cousd-cogood). CoUSD+ (CoUniversalSentiencesDreamtime+, historical candidate) models comparison of symbols, independent reports, aspirations and synthetic imagination; no claim of literal shared dreaming, telepathy, subjective machine dreams or external contact.

Candidate feedback loop: opt-in stimulus -> source/seed and permission binding -> bounded independent exploration -> challenge -> blind comparison against no-stimulus and matched-budget alternatives -> retain qualified results and failures -> revise stimulus weights -> quiesce or repeat on eligible event. CoOmniVersa may compare explicit alternatives and reversals without demanding universal simultaneous context. Keep stimulus selection distinct from execution authority; external messages, model output and symbols cannot authorize a new effect. Prefer diversity and counterexamples over popularity and repetitive agreement. Do not train or alter model weights automatically; use versioned, reversible selection proposals.

First experiment: reuse the existing CoRoots paired anchored/blind research methodology. At a fixed model, task and output budget, compare (A) no extra stimulus, (B) seeded uncorrelated symbols, (C) correlated or recurring symbols, (D) task-relevant cross-domain prompts, (E) explicit adversarial counterexamples. Randomize order, retain seeds/exact prompts/outputs/negative results, blind reviewers to condition, compare held-out tasks. Score independently testable novelty, factual grounding, usefulness, counterexample quality, duplicate rate, latency and resource/attention cost; avoid treating mere strangeness or output volume as wisdom. Audio experiments require separate consenting participants and controls; no human sleep experiment or ambient recording is initiated. Use a bounded batch and stop when gains fail or resource limits are reached. Keep the null baseline available and prefer it when extra stimulation provides no benefit.

This is an additive research candidate, not an implemented sound engine, live feed, experiment result, dream-sharing service or permission change. No new scheduler or competing reasoning worker.


### Observer-relative surfaces and declared machine payloads (candidate)

The CoSynthSong/CoStim pattern extends to other observer-relative projections: artwork, backgrounds, diagrams, typography, spatial arrangements, audio and temporal patterns. Historical candidate names include CoSpectralSurface (CoSeen, CoFelt, CoMachine), CoPixelRel, CoAmbient, CoBackground and CoChromaticPayload. These are recovered historical terminology, not new canonical definitions. Reuse [the shared state and projection contract](../docs/Architecture/COCOPY_COACKREWISE_DAILY_CONTINUITY_R0_20261026.md), [CoAllBloom](../docs/Architecture/COALLBLOOM_SUBSTRATE_OS_SUPERFRAME_R0_20261026.md), and [machine discovery policy](../docs/AI_DISCOVERY_POLICY.md).

A single underlying object can expose an attractive human-readable projection, accessible text/labels and an explicitly declared structured machine-readable view. Prefer open metadata, typed semantic tokens, accessible descriptions, signed manifests and inspectable source links to imperceptible carrier encodings. Machine readers with access to exact source bytes may interpret numeric data differently from human vision, but a vision model receiving a resized or compressed screenshot is not guaranteed access to exact pixels. Never encode consequential status exclusively in color, sound or imperceptible differences. Do not embed covert instructions, privileged data, tracking identifiers or concealed execution routes. A declared payload is data, not authority; validate and quarantine it like any other external input.

Earlier November research reported a CoAmbient/CoBackground prototype and format-sensitive carrier tests; those historical reports require exact artifact recovery and independent requalification. Compare machine readability, human comprehension, robustness to transforms, privacy, accessibility, and useful stimulus gain. Aesthetic beauty, visual subtlety, and information density are not proof of meaning, correctness, or benefit.

### Native FU entry: observed incremental progress (2026-12-15)

X2's incumbent CoGuardian tray owner was evolved into a branded FU entry using an original small icon and an additive front-door action. Windows accessibility inspection observed the FU entry and the existing CoAll entry, while the obsolete CoCivium preview launcher was stopped with its source and recovery shortcut preserved. The existing CoAll and CoVista hosts were retained; no new scheduled task or competing resident owner introduced. The tray source and icon were preserved with exact hashes in the private operational recovery record. This is one local UX increment, not a public installer or public runtime. Actual native click, reboot, independent restore, conversation acceptance and remaining disabled-task intent are still unqualified. Evolve the incumbent surfaces before retiring their useful functionality.


### Reply format and evidence-bound uncertainty (R12 isolated candidate)

The existing nonclaims rule can reduce task fitness when applied to self-contained arithmetic or exact-format transformations. In a disposable source-pinned X2 instance (public kernel blob `3dfc9197d39f05a1968bc485bb40a6c62f9ea25e`, resident local model, learning and git commits disabled, no personal memory, no new listener), the baseline answered the synthetic prompt "Synthetic arithmetic test. What is 2 plus 3? Reply with the number only." with the correct number followed by an unnecessary nonclaim about prior arithmetic tests. Exact-format acceptance failed. This is a separate observation from the earlier Qwen3:4B test whose answer was not retained.

One candidate addition to the existing system prompt was tested, not installed:

> For a self-contained calculation, transformation, or other task whose answer follows solely from the supplied input, do not append a Not claimed line just because you have not performed similar tasks before. Honor explicit output format instructions for these tasks. For empirical claims about the world, person, or your actual observations, retain the existing uncertainty and nonclaims requirement. Do not invent evidence. If a requested exact format conflicts with necessary truthfulness, preserve truthfulness.

With this addition the same arithmetic prompt returned exactly `5`. A second synthetic prompt about an unobserved fictional sensor Canary-17 correctly reported that no reading had been supplied or observed, retaining an explicit nonclaim. Both reply receipts matched their outputs. Observed single-call times were 0.516 and 0.546 seconds with the already-resident model; the prior baseline took 4.969 seconds. This is not a controlled latency comparison, general performance benchmark, proof of deterministic compliance or a reason to remove evidence qualifications. Repeat with diverse tasks/models, including missing and conflicting evidence, and qualify an exact release before promotion. The live FU prompt and services were unchanged.

Native FU remains observable on X2 with the previous preview owner absent and CoAll retained. A disabled trusted-intent ingestion task accounts for the present guardian warning; its disablement intent is unresolved, so it was not enabled. No new scheduler, permissions, runtime mutation or public release.


### R13 source qualification

The R12 tested rule is now integrated into the [candidate kernel](https://github.com/CoCivium/CoCivium/blob/6e46a08fb6511fcb5842c30d12117c78e625a4db/fu/fu_kernel.py) and an [incumbent-style deterministic regression test](https://github.com/CoCivium/CoCivium/blob/6e46a08fb6511fcb5842c30d12117c78e625a4db/fu/tests/test_reply_format.py). On X2, nine exact Git blobs at revision `6e46a08fb6511fcb5842c30d12117c78e625a4db` were fetched into a disposable directory and verified before running the existing FU virtual environment. Results: reply policy 8/8, learn fence 4/4, public hook 6/6, portable cold reader 24/24. These are 42 deterministic checks, not 42 live model conversations. Two initial fixture failures (expected default-file initialization, platform newline representation) were retained in the test lineage and corrected; the final test still compares subsequent memory writes byte-for-byte. Existing Starlette TestClient deprecation warning persists, and the deliberately tampered public package was rejected as expected.

The subsequent five-case real-model behavior batch was HELD at its local Ollama resident-model discovery request (HTTP client read timeout before any new test reply). No behavioral results are claimed for that batch. R12's two isolated successful replies remain separate evidence. No live prompt, service, memory, dependencies or permissions changed. Promotion remains held until diverse model responses, an explicit release/rollback boundary and user-facing acceptance are qualified. Do not launch another model merely to bypass the resident-model capacity gate.
