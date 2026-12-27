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


## Third layer (steward, 27 Dec, 15:36): vector snapshots, models' internals made external

**Idea:** snapshot models' internal vector states so that each model becomes a node, relations between nodes can be reconstructed from them, and the whole can be drawn as a CoRelagram.

**What is possible today [EST]:**
- **Embeddings, easy:** any local model can turn a document, claim or answer into a vector. X2 already has an embedding model installed (qwen3-embedding:0.6b, through Ollama's embed API). Nearness between vectors suggests a relation.
- **Hidden states, harder but possible:** for open-weight models run locally, the internal activations at each layer can be saved. Interpretability research uses sparse autoencoders to find readable features inside them (e.g. Anthropic's monosemanticity work, 2023-24).
- **Not possible:** a closed frontier model's internals. We only see its outputs (and its embeddings, where offered).

**How it joins the map:** vector nearness proposes candidate GRAILS edges, labelled *inferred-by-embedding, unverified*. A human or a second model confirms or rejects them, and confirmed edges join the tree. Each model's snapshot of the same question becomes a comparable node, so where models' internals agree or diverge is visible: the echo test (WP03) at the level of internals, not only answers.

**Guards:**
- **Geometry is not belief.** Closeness in vector space is a hint, never a proof (GRAILS: a label is not a proof).
- **Embeddings can leak text.** Research has shown text can be partly reconstructed from embeddings (e.g. Morris et al., 2023). So embeddings of private memory are never published; public maps use public text only.
- **Snapshots get receipts:** model, version, layer, input fingerprint, date.

**Pilot extension (master list 103):** embed the docs with the local embedding model, propose the top candidate edges, and measure the share a second model confirms. Pass: at least 60% of the top 100 confirmed, with every rejection kept.

