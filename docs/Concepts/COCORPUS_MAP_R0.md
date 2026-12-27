# CoCorpus+: a holistic map of everything we have (R0 seed, 27 Dec 2026)

rick [said]: a holistic view of the corpus (CoCorpus+ rels) may already be in our priors as CoMap+, and could become a CoIndex+ with navigation that keeps evolving.

**Priors found (git grep, docs/):** CoMap 75 files; CoLex 54; CoIndex 18; CoCorpus 5 (incl. coterms/COTERM_ATLAS_R0.md, coall-history/colex_concepts_census.csv); CivOS 0 (new term).

**Shape (builds on CoHolistribution R0):** one source, many projections.
1. **Census:** every book, whitepaper, seed, CoTerm and pattern gets one row (id, title, edition, sha, status).
2. **Rels:** edges between rows (cites, evolves, contradicts, illustrates), CoRelGRAILS+ style, each with a receipt.
3. **Projections:** a CoIndex+ for humans (readable, backward compatible with CoLex+); a machine index for synths (summary tree plus hashes).
4. **Navigation:** "you are here" in every book's back matter, pointing to its neighbours.

**Larger frames, labelled [SPEC]:** CoFederation and CoStax+ as the way many maps share one index; "CivOS" as a name for the whole stack one day. Hold the name until there's something running under it.

**First step (Thursday or FU job):** build the census from the repo automatically; no hand-curation.
