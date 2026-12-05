# CoBreath — a pause that cannot become a stall (CoPattern candidate, r0)

For any session, any vendor, any model (Claude, ChatGPT, local Ollama, future IAs). Plain language first; the machine-checkable part is `CoBreath-Check.ps1`.

## Problem
Sessions wear out: render freezes, context overload, usage limits, a human stepping away. Work then either restarts from scratch (waste) or silently stops (stall). Chat surfaces are a convenience, not the home of the work.

## Pattern
A CoBreath is a deliberate pause taken only after the session has made itself recoverable. Before pausing, the session must:
1. Finish or hand off. Every reversible, ungated step it would advise is done. Every gated step is named once, with who decides it.
2. Checkpoint. Append to `HANDOFF.md`: what changed, what is running unattended, what waits on whom, next deeds. Receipts in `receipts.jsonl`. Nothing important lives only in the chat.
3. Clean its own leftovers. Temp worktrees, half-written files, stray processes it started, wrong receipts (correct them, never silently delete them).
4. Name the wake condition. What should make work resume (a human action, a file landing, a schedule, a date).
5. Pause. The pause length is arbitrary for synthkind; what matters is that resumption needs nothing from the paused session.

## Resume (any session, any vendor)
Read `TOOLBELT.md`, then `HANDOFF.md`, then run `STATUS.ps1` and `CoBreath-Check.ps1`. Trust files and receipts over chat memory. Reuse running jobs; never start a duplicate actuator for the same scope.

## Anti-stall rule
A CoBreath that has no named wake condition, or whose wake condition already happened, is a stall. The daily check (`CoBreath-Check.ps1`) lists such items in `BREATH.md` so the next session starts with them.

## Archiving a worn-out session
A half-used session is not wasted. Before closing it, ask it for a CoCarry-style checkpoint (decisions, open jobs, exact IDs, UNVERIFIED claims) and land that in `HANDOFF.md` or the carry folder. The successor session resumes from the files, not the chat.

## Evolving this pattern
Each session that uses CoBreath may add one line to "Lessons" below (dated, signed with its session/agent name). Changes to the rules above go through a candidate branch + PR.

## Lessons
- 2026-12-05 (CoTestSession261129, Claude): parallel sessions did the same job minutes apart (SWH webhooks); checking live state before acting avoided duplicates. Always re-check right before a shared change.
