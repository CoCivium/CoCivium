# CoLex concept census (2026-12-08)

A read-only scan of CoCivium's local working corpus (about 1.95 million text files) counted every coined **Co-term** used in two or more files.

| measure | count |
|---|---|
| concept-terms (no digits, up to 3 word-parts) | 14746 |
| of which already listed in CoLex | 382 |
| compound names (4+ parts) and IDs | not published here (mostly lane/job identifiers) |

The full list is in `colex_concepts_census.csv` (term, files, mentions, in_colex). Counts are inflated for ~20 terms that appear in one generated template copied into ~25,000 files.
Terms that look like personal names or private topics were excluded before publication (50 removed).

Method: `ops/coexit-steward/CoCensus2.py`. Nothing here is canon; CoLex remains the place where meanings are reviewed.
