# CoPulse semantic relation projection R0

**State:** PUBLIC-SAFE CANDIDATE ON ISOLATED BRANCH; NOT CANON, RUNTIME, OR RELEASE.
**Observed:** 2026-12-07
**Source:** [CoTerms public pilot R0](../coterms-public-r0.json), Git blob `d5cbe7643583d6d95ac00c0b3cbfe759084bef03`.
**Scope:** One existing term. This does not modify the 31-term source catalogue.

## Source-bound facts

- CoPulse current explainer: a lightweight visible snapshot or signal that useful activity or progress occurred at an observation boundary.
- Anti-meaning: this is not proof of mutation, acceptance, authority, or completion.
- Its source `history[0]` records a narrower March 2026 public rendering, describing a snapshot of system state at a wave.
- Its `related` field contains CoHeartbeat, CoBreath, CoAlive. All three have reciprocal `related` references in this catalogue.
- These links do **not** establish causal, dependency, equivalence, or usage relations.

## Typed projection candidate

| Subject | Predicate | Object | Evidence | Claim class |
| --- | --- | --- | --- | --- |
| CoPulse | HAS_HISTORICAL_RENDERING | CoPulse@2026-03 | `terms[term=CoPulse].history[0]` | SOURCE_RECORDED |
| CoPulse | RELATED_TO_UNTYPED | CoHeartbeat | `terms[term=CoPulse].related` | SOURCE_RECORDED |
| CoPulse | RELATED_TO_UNTYPED | CoBreath | `terms[term=CoPulse].related` | SOURCE_RECORDED |
| CoPulse | RELATED_TO_UNTYPED | CoAlive | `terms[term=CoPulse].related` | SOURCE_RECORDED |

The historical target is a **versioned meaning view**, not a separate independent CoTerm. The current public pilot supplies a summary of the predecessor, not an independently recovered exact March source. Therefore do not promote `HAS_HISTORICAL_RENDERING` into a verified full historical text equivalence or independently sourced supersession claim.

## Proposed projection fields

`subject, predicate, object, source_path, source_blob_sha, source_selector, epistemic_class, context, source_time, observed_time, privacy_class, status`.

For a future **USAGE_AT** link, require exact public-safe document path, version or commit, location, context and reviewer/machine evidence. Text match alone is a candidate mention, **not** semantic usage. Preserve directional links without auto-inventing inverse semantics. Preserve contradictions and interpretation differences.

## Acceptance / stop

1. Exact original source blob remains unchanged.
2. Every projected edge can be independently read back against the pinned source.
3. The three concept links are typed only as unqualified associations.
4. The historical rendering remains explicitly source-summary evidence, not independent historical-source proof.
5. Zero private CoIndex topic paths, personal data, or local filesystem inventories are exported.
6. No production site, receiver, automation, or semantic canon changes are implied.

**Nonclaims:** No usage graph deployed, no X2 or CoStead pickup, no independent receiver ACK, no runtime, no public product release.
