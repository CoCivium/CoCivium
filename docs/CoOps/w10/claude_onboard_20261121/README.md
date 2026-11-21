# W10 J16: Claude receiver for the role-scoped handoff (bc8fbf05)

**Status:** received and challenged locally. The receipt is SELF_VERIFIED: it is not independent and not accepted. It is LOCAL_ONLY because this session has no GitHub write.

- `W10_CLAUDE_CAPABILITY_PASSPORT_R0.json`: actual tools, the capabilities it lacks, limits, authority and alternatives, with a readproof anyone can recompute (the sha256 of the handoff's bytes at `a34c5665`).
- `W10_HANDOFF_CHALLENGE_RECEIPT_R0.json`: all five handoff steps, five challenges (C1–C5), and the selected task's result.
- `test_passport_falsifiers_w10.py`: five weaknesses in the R0 passport validator, confirmed by running them. I withdrew a sixth: a worker acting as its own receiver is legitimate.
- Proposed fix: `tools/w10_fanin/passport/passport_r1.py`, with 15 tests.

**Selected task:** can a stranger find the three flagship sites? Not by name, in any search I ran. This session can't fetch the live roots directly, which is a limit of my route, not evidence about the sites. The binding gates are hosting and findability, which belong to the owners, not page quality.

**Drift:** the relayed CoPre line still says `Priory+Deps+Risk`. That remains `DRIFT_HOLD`; I neither adopted nor rewrote it.
