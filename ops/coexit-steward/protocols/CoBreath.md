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

### Lessons from CoTestSession261129 (2026-12-11)
- Human bandwidth is the binding constraint: cap asks of the human steward (at most 3 a week, one list) and park the rest as held packets, each with a written trigger.
- Check every place the human acts before drafting (for example both Sent folders, and other sessions' tracks). Mail forwarding does not cover sent mail.
- Parallel sessions coordinate through the shared handoff file, naming one owner per thread or artefact: never two live drafts or two tracks to the same contact.
- Leftovers belong to their owner: a breath check reports other sessions' worktrees and PRs; it does not clean them up.
- Create folders before writing, and run scripts from files rather than inline commands: still the two most common mechanical failures.
- A "failing" scheduled task may be a disabled legacy task with a stale code: check its state and last run before alarming anyone.

## Archive-safe signal
People running many manual sessions need to know which ones they can close or archive without losing anything.
At the end of every breath, a session states one line in plain words:
- **ARCHIVE-SAFE: yes** - everything it knows is on file (handoff, receipts, repos); nothing depends on this session staying open.
- **ARCHIVE-SAFE: not yet, because ...** - name the one thing that still lives only here, and fix it if possible.
Typical blockers: reminders that deliver back into this session, unpushed branches, drafts only described in chat, decisions not yet written down.
A session that cannot reach archive-safe should say what would get it there.

## Vendor-neutral wake-ups
Wake conditions (reminders, follow-ups, deadlines) live on the steward's own machine (for example Windows Task Scheduler or cron), not in one AI vendor's scheduler.
The local wake-up writes a short plain-text note the human sees (desktop note, notification) and names the file any AI session should read next.
Vendor schedulers may be used as an optional extra, never as the only record. This keeps momentum portable: any vendor's session, or none, can pick up from the note.

## Types of breath
Name the type when you pause; it tells the next reader what to save and what wakes the work.

| Breath | Triggered by | Save | Wakes on | Archive-safe |
|---|---|---|---|---|
| Micro | end of a wave | checkpoint line, receipts | next wave | n/a |
| Wait | outside event (reply, meeting, deadline) | held drafts, trigger written down | the event | yes |
| Bandwidth | the human is the bottleneck | parked packets, one short list | the human's slot | yes |
| Gate | a decision only the human may make | decision prepared: options, risks | human yes/no | yes |
| Context | session worn out or context full | handoff summary for a successor | fresh session | yes, then retire |
| Quota | usage or cost limits | state on file; move work to local models | limits reset | yes |
| Failure | same error twice | error, attempts, receipt | fix or new approach | yes |
| Coordination | another session owns the next step | handoff note naming the owner | that session finishes | yes |
| Rest | night or quiet time | nothing new; background tasks only | morning or local schedule | yes |
| Retire | work is done | lessons landed in this protocol | nothing | yes, archive |
