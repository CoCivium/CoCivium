# CoHalo exact-source lineage audit | 2026-12-14

Status: BOUNDED SOURCE VERIFICATION for existing draft PR #569. Not product release, global priority research, an approved logo, verified credential, CoEx or canon.

## Why

The existing CoHalo contract test checked only the presence and length of Git blob hashes. A well-formed 40-character string alone could point to the wrong source. This new test checks actual source bytes against the ledger's pinned immutable revision.

## Verified observations

Five project documents are referenced through six claim-to-source edges in the six-claim public ledger. They were verified against their exact Git blob SHA-1 using public source documents at the pinned repository commit:

195245a8767d6742664cad2bff95a2f80f612e08

| Project-source path | Git blob SHA-1 | Bounded witness |
|---|---|---|
| docs/Public/IA_FU_RESEARCH_HANDOFF_20261210_R0.md | cade1132ac3b3048bdb6458123f37f35238ef129 | Portability, independent operator, consent, revocation |
| fu/ROOT_ASSUMPTIONS.md | 7c0cbf034e4ab436e6cd697712f3640ccad186cb | G_dSide needs without paying buyers and proposed tests |
| docs/Outreach/AI_WARS_YOU_WERE_NEVER_SUPPOSED_TO_BE_THE_OPERATING_SYSTEM_R1.md | d01d1ff74820c86d0f1ec88f1e78f1d7d4eb58a1 | CoHalo opt-in evidence of contribution/reputation |
| docs/Architecture/COCOPY_COACKREWISE_DAILY_CONTINUITY_R0_20261026.md | c0604230cb052bb3d3b639e3c8dc5abd0235594f | Separate CoHalo health/currentness/boundary visual projection |
| docs/Evolution/COFUTUREPULL_GDSIDE_R0.md | ca80842148aeb526955bd3e46b4857c0d7cf5d6a | Future-pull optimization metaphor; no verified physical force |

The AI Wars field note visibly dates itself October 23, 2026. The IA/FU handoff visibly dates itself December 10, 2026. Those are dated document claims, NOT evidence of earliest global discovery or publication of the underlying ideas.

Two additional external links, the FU testing PR and W3C PROV-O, were intentionally excluded from the five project Git-blob proof checks. They are not hidden.

### Execution receipts from X2

- Offline staged-source verification: 5/5 unique blobs and 6/6 reference edges PASS; receipt SHA-256 e257083d0d9f5b5e7669c28c1d247bcf8512e344abaed7fecb96a7b177a34cc1.
- Direct anonymous GitHub retrieval at exact pinned commit: 5/5 and 6/6 PASS; receipt SHA-256 12b6f9faed35b5ec93ed5357a64264abd9e9781c687397ba09b427c2e1a564b7.
- Negative-control suite with staged offline sources: 7/7 PASS; receipt SHA-256 d6b05f48bc5467c890543be8be56fb836d4996153aa1520a233d0bb957a13a31.
- Negative-control suite with anonymous fresh GitHub reads: 7/7 PASS; receipt SHA-256 4ac78dc3d872994d3c2daf151a37e651591bc2a43b977a7ca5a0120d32b7f49d.

Negative controls test valid source acceptance and rejection of: changed source bytes, a forged yet well-formed hash, a moving branch link, unearned held-priority promotion, false signed-credential flag, and foreign-repository attribution.

## Run it without private data or external dependencies beyond Python and public HTTPS

From examples/cohalo_evidence_lens_r0 in the candidate branch, with Python 3:

    python3 verify_claim_sources.py --ledger claims.json --online --receipt my_source_audit.json
    python3 test_lineage_negative_public.py --ledger claims.json --online --receipt my_negative_controls.json

Use unique output file names: both receipt writers refuse to overwrite. Offline mode substitutes --source-dir with a local folder holding the five exact source bytes under their original basenames. The default code only fetches a public, immutable source revision on explicit --online; it never requests private credentials or runs a model.

## Scope limitations

A matching Git blob demonstrates that those bytes were retrieved, NOT that the project invented ethics, provenance, cooperation, or any of its antecedents first. Literal term checks are not comprehensive semantic analysis, independent scholarly review or proof of real-world impact. A Git commit is not automatically a reliable global priority timestamp. Self-published project statements can be accurate records of a hypothesis without the hypothesis being empirically validated. The test does not adjudicate existing external research, priority disputes or legal inventorship.

No live CoHalo reputation service, historical original logo publication, independent receiver, human UX acceptance, signed credential or authorized site rollout is claimed.

Next: incumbent brand/research steward reviews fairness of attribution and each claim's limits; then an independently recruited reader challenges a source, including missing antecedents, through the interface. Existing draft PR #569 remains the single public review rail.

SOURCE_BYTES_VERIFIED != SEMANTIC_TRUTH
DOCUMENT_DATE != WORLD_FIRST_DISCOVERY
PUBLIC_DRAFT != MERGED_PRODUCT_OR_COEX
