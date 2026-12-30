# WP06 pilot tests: protocol, fixed before running

*30 December 2026. Written and committed before any result was seen by this session. One earlier result was known: another developer's model had reported on 29 December that a removed fact stayed in git history. So Test A is a replication, not a blind discovery.*

**What runs.** The real functions in the public `fu/fu_kernel.py` (sha256 `4469f293…f18883f`), in a temporary folder, with invented facts. The language model and the embedding model are replaced by simple stand-ins. No one's real memory is used. FU's copy on X2 is a different version and is not tested here.

## Test A: is a forgotten fact gone? (H2)

FU has no "forget" command today. The paper says a person removes a fact by editing plain files, so that is what we do: remove it from `human.md` and `archival.jsonl`.

- 20 invented facts, each learned through FU's own `learn()` after a logged chat turn.
- After removal, look for each fact in every place in H2's scope: the two memory files, the search results, the assembled prompt, the chat log, receipts, all other files, and git history.
- Then restore the memory folder from its history and see whether the fact returns.
- **H2 fails for this version if any fact can be found in any in-scope place.**
- Second arm: the same, with a prototype `forget` that also cleans the chat log and rewrites history. Same check. This shows only whether a fix is possible.

## Test B: is tampering caught? (H3)

A log of 200 receipts written by FU's own `write_receipt()`.

- 50 altered copies by a **careless** attacker who changes the log and stops: edits, deletions, reorderings, model substitutions.
- 50 altered copies by a **careful** attacker who also recomputes every later link.
- 50 untouched copies, to count false alarms.
- The auditor is a separate process. It gets files with random names and no labels.
- Four ways to audit: links only; links plus an outside record of the end of the log; links plus outside records taken every 25 receipts, the last at receipt 200; and the same, but with the last 25 receipts not yet recorded outside.
- **Pass line, from the paper: no more than 1 miss in 50, for each attacker.** H3 is about the anchored case. The links-only case is a comparison.

## Test C: does the chain survive normal use?

FU writes receipts from more than one thread. 8 threads write 50 receipts each. Any broken link here would make an honest log look tampered with.

## Limits known in advance

The same AI session wrote the attacker, the auditor and this plan. Tests A and B are close to mechanical, so the numbers describe the design, not a population. No confidence interval is claimed. An independent rerun is wanted.
