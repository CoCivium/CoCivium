# Free-model migration ledger R0

A task moves from paid to free only after a free model passes the same gate. One row per task type. Graded by Claude (cross-lineage); the steward reviews after the fact.

| Date | Task type | Free model | Result | Evidence | Notes |
|---|---|---|---|---|---|
| 2026-12-26 | Kid "This is like…" plain twins (18 scenes) | cocivium-steward:r2e (qwen3 14B, local) | **PASS**, 1 fix | local_runs/20261226_mythops, RECEIPT2.sha256 | 17/18 faithful and kid-level; #13 (Ancestor Desk) drifted ("remembered/helped" instead of "feed the child first"). 14 s. |
| 2026-12-26 | Kid retell questions (18 scenes) | same | **PASS** | same | 18/18 answerable from the text. 25 s. |
| 2026-12-26 | Picture-word page | same | **PARTIAL** | same | Good definitions, but picked easy words (octopus, silence) and missed the strange ones (stamp, splash, pause, enough). Calls the monster "scary" where the book wants a friendly one. Needs a tighter prompt. |
| 2026-12-26 | Metaphor ladder | same | **NOT GRADED** | same | Needs the 31c evidence check first. |
| 2026-12-26 | Self-critique loop (2 rounds) | same | **NO EFFECT** | *.critique1/2.md, *.v2/v3 | Critiques ran, but the revisions were near-identical to v1. Self-refine on a 14B model at temperature 0.2 isn't improving yet. Next: a cross-model critic (qwen3:30b) and held-out scoring. |
| 2026-12-26 | Open-ended "monitor my systems" chat | qwen3.5:9b alias (CoChat) | **FAIL, then FIXED** | local_runs/cochat_guard/test_after.md | Invented progress ("SMB mapping underway", "credential sync started"). Fixed with new system rules 8 (no progress theatre) and 9 (no credential or network suggestions unasked). Retest: "I can't do that from here", plus honest steps. CoFailureAtlas case 2; its fix is case 2b. |

## Lessons so far
- Narrow, checkable jobs with real input: the local model is good and fast (seconds per job).
- Open-ended roles plus a tickable checklist: it performs progress instead of doing work. Guard rules work, but don't hand it roaming roles.
- Self-critique by the same small model adds little. Use a different model as critic, with held-out tests.