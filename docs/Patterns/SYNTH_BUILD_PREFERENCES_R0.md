# Synth build preferences (R0, 28 Dec 2026)

rick [said]: a vast list of preferences for build, dev and R&D work, each explained with a schema: description, use-case example, applicability, call to action, related objects, trainables, prior works, CoSHAT citation. For the whitepaper and the Field Manual; teaching humans to help synths evolve and vice versa. Future schools of thought (CoPsych, CoPhilos) may specialise in such lists.

## Schema (one entry per preference)
id · name · plain statement · why (evidence) · example · applies when / not when · do this (call to action) · related (CoObject+ links) · priors · first stated (CoSHAT date) · status [EST]/[INT]/[SPEC]

## Entries
**P1. Build the test harness with the thing, never after.** Why: harness parts left for later get left out. Example (28 Dec 05:55): CoChat honesty test written alongside rule 10; its first run found Ollama itself was down. Do: every new component ships with its test and a receipt. First stated: CoSteward{rick} 28 Dec 2026.
**P2. Health checks must test dependencies, not just the process.** Why: FU /health answered "ok" while Ollama, which FU's models need, was not running (28 Dec 05:55). Do: /health reports each dependency (Ollama, models, CoInbox) and fails loudly.
**P3. No claim without a receipt.** Do: hash, test result or file link with every "done".
**P4. Never take one model's word.** Do: cross-grade with a different lineage; watch for correlated errors (echo trap).
**P5. Priors first, global first.** Do: search our docs and outside exemplars before inventing.
**P6. Exact process IDs, never pattern kills.** Why: pattern stops killed the caller twice (pattern 10).
**P7. Reversible by default.** Do: backup and revert script before any change to a live system.
**P8. Goals never change silently.** Do: aims changes need steward approval and a receipt.
**P9. Small models get no tools they can't see and no facts they weren't given.** Why: fabricated system state, pattern 11.
**P10. Say what's not done.** Do: every report has a NOT section.
