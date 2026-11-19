# W08 CUSTODY restart manifest
Updated 2026-11-19 (cycle C3). Worker W08; session_instance_id `w08si-e20663833bac46c2` (opaque, local; same session recovered, not restarted).
ExState: **LOCAL_ONLY / LANDING_HOLD**. Nothing here is pushed, received, integrated or public.

## Objective
Exact-object custody receiver and readback tests (work queue W08, namespace custody).

## Verified source refs
- Base `a07f1544f83ccf13fad224328558fe77a176223b`. Shared inputs at `2f8b5d2cb0d3dccc13651344315de52b0fe7e06c` (unchanged when re-observed 2026-11-19).
- MasterPlan `origin/main:plans/MasterPlan.md` blob `88d402f6…` (CoVault = LAN/NAS). Prior custody art `ops/downloads-custody-r1-20260923` @ `be15dc65`.

## Jobs
| Cycle | Job | Commit (local) | Result |
|---|---|---|---|
| C1 | J1 protocol R0, rejects, validator | 034da416 | superseded |
| C2 | J2 readproof R1 | aa920ed1 | 26 tests |
| C2 | J3 git readback + 4 real readbacks | 47950d46 | HASH_VERIFIED x4 |
| C2 | J4 git canary writer + sim vault | 502a2686 | 8 tests; race liveness fixed |
| C2 | J5 envelopes, manifest, bundle | 4f6b0084 | fresh-clone verified |
| C3 | J6 readproof R2: fs kind + P1 pointer-only | b3cb44af | 34 tests |
| C3 | J7 local fs canary kit | a5b3997a | 11 tests incl. 8-process races |
| C3 | J8 topology finding, docs, envelopes, bundle | (this commit) | see landings/ |

Envelope note: J5 envelope v2 `fa5f0839…` supersedes v1 `514d25f7…` (reported in C2). The only change is that the moving ref `@HEAD` became `@4f6b0084`; every output content hash is identical. v1 is retained at commit 4f6b0084. Envelopes now pin a commit only after that commit exists.

## Re-verify
```
git clone -b claude/w08-custody-20261118 w08-full.bundle w08 && cd w08/docs/CoOps/w08
sha256sum -c SHA256SUMS
python3 -I -B test_covault_readproof.py && python3 -I -B test_canary_sim.py && python3 -I -B test_fs_canary.py
python3 -I -B landings/make_envelopes.py --verify
```

## Blockers (scoped HOLDs)
- HOLD_NO_WRITE_TRANSPORT. Authentication: no GitHub account is linked, so the proxy returns 403 (re-probed 2026-11-19, unchanged).
- HOLD_NO_RECEIVER. Structural: CoVault is LAN/NAS by design and should not be reachable from cloud. It needs an elected local actuator.
- Acceptance: 0 of 3 independent challenges. Windows/SMB link-fallback errnos untested.

## Narrowest permissions needed
- GitHub: link an account; push to CoCivium/CoCivium limited to branch `claude/w08-custody-20261118`.
- Vault: none for cloud. The custody owner names (a) the receiver identity, (b) the local machine and actuator that may write `canary/` only, (c) the attestation and key registry, and (d) the retention authority.

## Next eligible jobs
1. **J9 push + independent readback** (gate: GitHub link). Run `readback_git.py` per file from another session and compare with SHA256SUMS.
2. **J10 local canary** (gate: custody owner elects the local actuator; run there, not from cloud). `covault_fs_canary.py write`, then `readback` from a second local session, then `assemble`, then the validator.
3. **J11 Windows/NTFS + SMB fallback test** (gate: same local machine; harmless temp dir, no vault).
4. **Independent challenge pack** (no gate; needs other provider or session lineages).
