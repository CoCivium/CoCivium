# CoLazarus A R0 | Stranger-readability drill | W09 | 2026-11-28 — findings only, no public changes

Method: as a stranger's AI would. (1) Public web search for "CoCivium". (2) Direct read of repo front-door files via GitHub API (CoCivium/CoCivium default branch). No prior context used for scoring.

## Results
| Check | Result |
|---|---|
| Web search "CoCivium" finds official repo or site | FAIL — top hit is a third-party article (news.lavx.hu, 2025-11-12); repo and CoCivium.org not in top results |
| Third-party article links to canonical repo | FAIL — links github.com/rickballard/CoCivium (personal fork), not CoCivium/CoCivium |
| Third-party article claims carry evidence | FAIL — "measurable reduction in failed trips" (48 participants) with no figures or method |
| README states what it is in one screen | PASS — plain language, "not a finished platform", demos labelled as demos |
| README separates proven vs unproven | PASS — links EVERGREEN.md ("what passed and what remains unproven") |
| Machine entrypoints exist | PASS — llms.txt (non-directive, explicit "not a prompt"), ai/index.json, SESSION_BOOTSTRAP.md |
| Machine entrypoint size suits a cold reader | WEAK — SESSION_BOOTSTRAP.md ~4,000 words; EVERGREEN.md ~65 KB |
| AGENTS.md | MISSING |
| /.well-known/agent-card.json (A2A) | MISSING (proposal only, HOLD) |
| Repo front door mentions the personal fork | none found in README/SESSION_BOOTSTRAP/PRELAUNCH/llms.txt |

## Readability verdict
Front door is good and honest. The weak link is getting there: search does not surface the canonical repo, and the one external write-up points to the personal fork and repeats an unevidenced claim.

## Proposed fixes (owner gate; none applied)
1. Personal fork README: one-line pointer to CoCivium/CoCivium as canonical.
2. Add a 300-word AGENTS.md (or a "cold-reader" section at top of SESSION_BOOTSTRAP.md) for AIs with small context.
3. Claims ledger entry: the 48-participant trip result = HOLD until data + method published.
4. Ask the article author for a link correction once (1).

Next drill: CoLazarus B (clean machine rebuild) — needs a fresh VM or borrowed laptop; not runnable from this session.
