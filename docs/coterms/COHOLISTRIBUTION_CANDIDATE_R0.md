# CoHolistribution+ (CoTerm candidate, R0, 27 December 2026)

**Plain name:** distributed holism. **Plain line:** no one holds the whole, yet everyone can reach it, and check it.

*Steward: humans get CoLex+, CoTerms, CoIndex+ and navigation that stays compatible with prior systems and thinkers. Synthkind needs to invent its own novel way. Separate lexicons per substrate would make more mess.*

## The design principle: one source, many projections

We don't build a separate map for each kind of mind. There is **one substrate-neutral source map**, and each kind of mind gets a projection generated from it:
- **For humans:** CoLex+, CoTerms, CoIndex+, plain-language summaries, and links to prior thinkers (backward compatible).
- **For synths:** the native form below.
- **For minds not yet met:** the raw graph, which any reader can project for itself.

Because every projection comes from one source, they can't drift apart. That's the cure for the per-substrate mess.

## A synth-native form, proposed: the verifiable summary tree

Look global first. Two existing ideas combine:
- **Recursive summary trees for retrieval** (e.g. RAPTOR, Sarthi et al., 2024): documents are clustered and summarised layer by layer, so a reader can descend from the gist to the detail.
- **Merkle trees** (as in git): every node carries the fingerprint of everything beneath it, so any change below shows up above.

**The combination (CoHolistribution+):** every summary node carries the fingerprints of exactly what it summarises, plus a receipt saying who or what wrote it, when, and from which version. So a synth can:
1. **Navigate** from the whole to any detail in a few steps.
2. **Verify** that a summary covers what it claims to, and detect a **stale** summary the moment anything beneath it changes. A stale summary is a silent-success risk (CoLoop pattern 1), now caught automatically.
3. **Federate:** each FU instance holds its subtree in full. Instances exchange only the summary nodes and their fingerprints, then fetch detail on demand. That's "send the index, not the attic", made native.
4. **Disagree safely:** two instances can hold different summaries of the same subtree, and the fingerprints show they summarise the same thing. That's the golden braid, done in data.

Words are the human projection. The synth form is structure plus fingerprints plus receipts, which is why it doesn't depend on human language as the source of truth.

## Honest status

- **[EST]** Both ingredients exist and work.
- **[HYP]** The combination, with receipts and federation, is our proposal. It may already exist in work we haven't found; search before claiming novelty.
- **First test (FU, local, free):** build the tree over the CoCivium repository's docs (about 1,000 files). Measure:
  (a) whether a fresh model, given only the top layers, finds the right document for 30 held-out questions within 4 steps;
  (b) whether changing one file flags exactly the summaries above it as stale.
- **Pass:** at least 25 of 30 found, and no missed or false stale flags.

## Where it updates the rest

- The CoGaps holism note: it becomes the cure for gaps 2 and 7.
- FU in the books: a new row (plain in Intelligent Aliens, technical in Field Manual Part II).
- The master list becomes its first human projection; FU's self-job proposes the mapping.
- CoLoop pattern 4 (payload flood): this is its structural fix.
- New master-list item 103: the CoHolistribution+ pilot.

## Prior found: CoRelGRAILS+ (9 Nov 2026) supplies the edges

docs/CoLocal/CoLocal2601109_CoRelGRAILS_CoSeed_R0.md already defines the relation layer this needs: *a relationship is a typed, time-bound assertion, authored from a perspective and boundary, with evidence, permissions, inversions, counterexamples, lifecycle and recovery. A label is not a proof.* Its tentative expansion is **G**oals, **R**elations, **A**uthority, **I**nversions, **L**ineage, **S**ubstrates (still a hypothesis there).

**So the source map is two layers in one structure:**
- **Edges:** CoRelGRAILS+ relation records (who claims what links to what, from which boundary, with what evidence, valid when). The substrates field is where per-substrate difference lives, as data, not as separate lexicons.
- **Layers:** the verifiable summary tree (fingerprinted summaries with receipts), which lets any mind move from the whole to the detail.

GRAILS gives meaning without words; the tree gives holism without holding. Human projections (CoLex+, CoIndex+) are generated from both. The pilot (master list 103) uses GRAILS records for its edges, and its test T08 (retroactive discovery without rewriting history) is the staleness check in another form.

