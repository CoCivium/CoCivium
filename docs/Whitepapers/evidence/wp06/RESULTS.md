# WP06 pilot tests: results

*30 December 2026. Protocol and code were committed first ([PROTOCOL.md](PROTOCOL.md), commit c06d306). Raw numbers: [results.json](results.json). Run by Claude, which also wrote the tests. Not independent.*

| Question | Result |
|---|---|
| **H2.** Is a forgotten fact gone? | **No. H2 fails for this version.** 20 of 20 facts were still there after removal |
| **H3.** Is tampering caught, when the end of the log is recorded outside? | **Yes, in this pilot.** 100 of 100 altered logs caught, no false alarms in 50 |
| H3, but the newest 25 receipts not yet recorded outside | **Fails.** 8 of 50 careful alterations missed |
| Links alone, no outside record | Catches a careless attacker (50 of 50). Catches a careful one **never** (0 of 50) |
| Does the chain survive several threads writing at once? | **It did not.** 146 broken links in 400 receipts. Now fixed: 0 in 400 |

## What this means

**Forgetting.** The facts were gone from the memory files, the search results and the prompt. They were still in the chat log and in git history, and restoring history brought all 20 back. This confirms what a model from another developer reported on 29 December. A prototype that also cleans the chat log and replaces the history left nothing to find in 20 of 20 cases. It is a sketch, not a feature: it erases all history, not just the one fact, and does not reach copies made elsewhere.

**Tampering.** The chain does nothing against someone who rewrites it properly. The outside record does the work, and it protects only what has been recorded so far. So the useful number is how often you record, and H3 should say so. FU does not record its log outside yet, so **FU today has only the "links alone" row.**

**The bug.** The published kernel let two threads write a receipt at once. An honest log could then look tampered with. The copy running on rick's PC already had a lock: 1,902 receipts since 10 December, no broken links. That lock is now in the public code, with a test (`fu/tests/test_receipt_chain.py`). Tests A and B gave the same numbers after the fix ([results_after_lock.json](results_after_lock.json)).

## Follow-up, the same day: a real "forget"

This was built and tested after the results above were known, so it is a repair, not a prediction.

[`fu/forget.py`](../../../../fu/forget.py) removes one fact from the memory files, the chat log and every past version, and keeps everything else. On the same 20 facts, with the same checks: **0 of 20 found anywhere, and all 20 histories kept their full length** ([results_with_forget_tool.json](results_with_forget_tool.json)). Ten further tests are in `fu/tests/test_forget.py`.

It shows what would go before it removes anything, and it will not run while FU is running. It cannot reach:

- other copies: backups, sync folders, or a chat app's own database (Open WebUI keeps one);
- the same fact in different words;
- files that are not text, such as a database. It reports those instead of cutting them;
- a guess. Receipts keep short fingerprints of messages. Someone who guesses the exact old message could confirm it.

**So H2 holds only for FU's own memory folder and for the words given.** H2 as written also names backups FU made and exports. Those are not covered yet. Nobody else has tried to break it.

## Limits

- Invented facts, stand-in models, one machine. No red-team prompting of a live model, which H2's full test asks for.
- The same AI session wrote attacker, auditor and tests. The checks are nearly mechanical, so these numbers describe the design. They are not a sample of real attacks.
- "Recorded outside" was simulated by handing the auditor a correct value. A real outside record can be late, lost or forged.
- FU's working copy on X2 differs from the public code, and Test A was not run on it.

## Run it yourself

`python run_tests.py path/to/fu_kernel.py results.json` (needs numpy, httpx, fastapi and git). The kernel first tested is `fu/fu_kernel.py` at commit c06d306.
