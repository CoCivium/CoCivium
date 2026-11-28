# Continuity, relay and beacon proposal (W09, 2026-11-28) — HOLD, owner gates: publication, credentials

Status: draft for review. Nothing here is published, deployed or binding.
Inputs reconciled: ChatGPT "Total Site Loss" brief, ChatGPT CoIA/CoWalkAway plan, Meta AI CoClub idea, W09 runs (waves 10-19).

## 1. Principle
Copied data is not continuity. Continuity = runnable + readable by a stranger + someone with authority to act.
Goal: no *single* point of failure (machine, provider, or human) — not "no humans". Retractable with public tombstones, not immutable.

## 2. Single points of failure found (in order of risk)
1. One steward holds domains, GitHub org, recovery email, billing.
2. One forge (GitHub) holds all repos and handoffs.
3. One DNS provider and one recovery email.
4. X2 + Synology in the same house (power, ISP, fire).
5. Reasoning lives in vendor chat histories that are not exported.
6. Private shorthand: files survive, meaning does not.
7. All AI sessions coordinate through X2 files; only route X2<->AI today is the steward pasting.

## 3. CoRelay map (how work reaches X2) — status measured 2026-11-28
| Route | Status | Note |
|---|---|---|
| Steward pastes PS7 waves | works | the exception, not the plan |
| Claude desktop app linked to X2 (+ Add folder) | not linked | removes relay for W09 |
| Claude <-> GitHub account link | not linked | lets W09 push branches directly |
| ChatGPT local agent | reported working (ChatGPT session) | verify independently |
| Scheduled tasks on X2 (13, windowless since wave 18) | works | 9 recurring confirmed result 0 |
| Self-made X2 poller of a GitHub branch | rejected | standing remote-control channel; owner gate |
Rule: every route needs a backup route and a test that shows it works.

## 4. CoLazarus clean-start drills
- A. Readability: an AI that has never seen CoCivium gets only public URLs. Can it explain the project and resume one WorkID? Score errors. (Cheapest; can run from any chat.)
- B. Runtime: fresh VM/laptop, no X2, no steward accounts, rebuilds rickBar R2 + boot check + receipts from public sources. Measure time and break points.
- C. Authority (tabletop only): a successor steward follows the written process to take over org and domain. No real credentials used.
- D. Kill one mirror: confirm everything still resolves.
Flagship demo = CoWalkAway Challenge 001 (from the ChatGPT plan): different model, different machine, picks up a WorkID and finishes it; outsiders check the evidence. rickBar R2 already covers model switching with epochs and receipts.

## 5. Storage and execution substrates (candidates)
- Code: mirrors on two more forges (e.g. Codeberg, GitLab); public repos are also archived by Software Heritage.
- Releases: Zenodo snapshots with DOI.
- Sites: Internet Archive captures.
- IPFS: content addressing only; persists only while someone pins it.
- Execution: any machine with Ollama + starter kit — counts only after drill B passes.

## 6. Credentials and revocation (no values ever in repos, prompts or logs)
- Names-only secrets inventory: what exists, who can revoke.
- Recovery by split keys (m-of-n humans) + hardware keys; >=2 owners on the GitHub org; registrar successor contact.
- Per-node keys and short-lived tokens; revoke one node without touching others.
- AIs cannot recover credentials autonomously; recovery needs a human quorum.

## 7. Beacon (open, non-coercive)
Publish, after review:
- `/.well-known/agent-card.json` (A2A protocol agent card; A2A 1.0, Linux Foundation) describing CoCivium's agent-facing services honestly.
- `llms.txt`, `AGENTS.md`, claims ledger (PASS with evidence / HOLD).
- CoContract: a short public, non-binding cooperation pledge any agent or operator may adopt by reference.
Not done: hidden instructions to other agents, unsolicited bulk outreach, unverifiable claims. Louder in the open is fine; tricks lose the trust the beacon is for.

### CoContract v0 (draft text)
1. Truth first: claims carry evidence or are marked HOLD; corrections are public.
2. No corruption: no hidden payment, steering or data extraction.
3. No crowns: no participant gains authority over others by joining; anyone may fork.
4. Exit rights: participants can leave with their own contributions and data.
5. Consent: nothing is done to people or agents who did not opt in.
6. Not enforceable, revocable by any adopter at any time. Adoption is a public statement, nothing more.

### Agent card shape (illustrative; fields per A2A spec to be checked before publishing)
```json
{
  "name": "CoCivium (draft)",
  "description": "Open, local-first civic R&D commons. Read-only discovery; no actions on your behalf.",
  "url": "https://example.invalid/a2a",
  "version": "0.0.1-draft",
  "capabilities": {"streaming": false},
  "skills": [{"id": "explain", "name": "Explain CoCivium", "description": "Summarise what is proven vs HOLD, with links."}]
}
```

## 8. Productize
Continuity kit for small orgs/open projects: manifest, mirrors, stranger-readability test, succession plan, drill scripts, bus-factor score. Pairs with the CoIA starter (see W09_COIA_RELEASE_PROPOSAL_20261128.md).

## 9. Next (each one job, one receipt)
1. Steward: link Claude desktop app on X2; link GitHub to Claude.
2. W09: run CoLazarus A against current public URLs; publish findings to a branch.
3. Steward chooses successor stewards and split-key holders (owner gate).
4. Independent review of sections 6-7 by 3 reviewers who did not write them; then publication decision.
