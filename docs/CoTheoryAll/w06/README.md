# W06 — Golden Braid R0 claims decomposition

Status: CANDIDATE_DECOMPOSITION, NOT_CANON, NOT_VALIDATED. Worker W06, 2026-11-18.

**Source:** `CoCivium/CoCivium@a07f1544f83ccf13fad224328558fe77a176223b:docs/CoTheoryAll/GOLDEN_BRAID_COF2B_COB2F_R0.md`
blob `3c57cf584df3d3046f5d44956d035df225d58444`, sha256 `12cbae178b828a7d2ea4d68e965c9a3478e3f81cd6ce850a853310cc2faa92cd`. This decomposition does not change the source doc.

**Output:** `claims.json` (revision R0.1). It holds 34 claims: 6 empirical, 6 design, 10 definition and 12 normative.

## How to read it
Each claim has these fields:
- `id`
- `section`
- `anchor`: a verbatim quote of 15 words or fewer that occurs exactly once in the source blob
- `type`
- a short paraphrase
- `falsifier`
- `counterhypothesis`, the strongest one W06 could state
- `evidence`

What the falsifier means depends on the type:
- **empirical:** an observation that would contradict the claim.
- **definition:** an operational-adequacy test, such as whether independent coders can apply the term consistently.
- **normative:** a violation or compliance test, plus any empirical premise the norm rests on.
- **design:** a test showing the design is not implemented or does not do its job.

## Findings
1. **No evidence yet.** Every `evidence` field is `none`. W06 found no pilot, experiment or measurement results at a07f154 for H1–H5 or the central hypothesis. Two earlier files in the repo also use the Golden Braid name: `ai/continuity-golden-braid-bridge-r0-20261109.json` and `.github/workflows/cowisdom-golden-braid-r0.yml`. They are design lineage, not outcome evidence, and are listed under `related`.
2. **H4 and H5 can be bent after the fact.** H4's "subject to quality gates" and H5's "until" have no fixed value. The gates and the fan-out width range need to be preregistered, or almost any result can be read as fitting.
3. **Some claims pull against each other:**
   - GB-C08 says feedback quality should steer exploration. GB-H3 and GB-C12 aim to keep minority objections. Quality weighting can push minority input out.
   - GB-C09 bans opaque behavioral manipulation, but the Experiments section's A/B comparisons are behavioral interventions. They are compatible only if consent and disclosure are explicit.
   - GB-C06's visible "declined" state may lower the very return participation that GB-H1 predicts it will raise.
4. **"Independent" has no definition.** GB-C12 (fan-in) and GB-C21 (three independent challenges) both depend on independence. Correlated sources, such as the same model family, prompt or team, would make both claims overstate confidence.
5. **The central hypothesis is weakly stated.** GB-C01 says the streams "can converge". That is an existence claim: one success proves it and no number of failures refutes it. The falsifier tests the stronger comparative version, and the table says so in `testability_note`.
6. **The authority gate and the experiments conflict.** The custody gate on visitor tracking (GB-C27) and the consent rule (GB-C26) have to be reconciled with H1's return-participation measure before H1 can run. Disclosing the treatment during consent may also confound H1 and H2.
7. **The braid may be only a metaphor.** The strongest rival to GB-C01 and GB-C17 is that the braid relabels ordinary iterative review and adds no mechanism of its own. A test that could tell them apart: compare braided runs against plain PR-review cycles with the same gates.

## Tests run
These checks are run by the W06 test script against `git show <blob>`:
- every anchor occurs exactly once in the source blob;
- every anchor is 15 words or fewer;
- every empirical claim has a non-empty falsifier;
- ids are unique and every type is valid.

Result: 34/34 pass.

## Revision log
- R0: 29 claims (W06 job 2).
- R0.1: W06 job 3 self-falsification. A sentence-coverage audit against the source found gaps, now filled as GB-C25 (preregistration), GB-C26 (consent), GB-C27 (authority gate), GB-C28 (six-way publication split) and GB-C29 (MegaScroller accessibility). GB-C01 gained a testability note. This was a self-check by the same worker, **not** an independent review.

## Boundaries
W06 wrote only `docs/CoTheoryAll/w06/claims.json` and this README. It made no edits to existing branches and no merge, deploy, PR or comments. It claims nothing about other workers.
