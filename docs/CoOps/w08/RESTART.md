# W08 CUSTODY restart manifest
Updated 2026-11-18T20:14Z. Worker W08; session_instance_id `w08si-e20663833bac46c2` (opaque, local).
ExState: **LOCAL_ONLY / LANDING_HOLD**. Nothing here is pushed, received, integrated or public.

## Objective
Exact-object custody receiver and readback tests (work queue W08, namespace custody).

## Verified source refs
- Base commit `a07f1544f83ccf13fad224328558fe77a176223b` (dispatch R0).
- Shared inputs at `2f8b5d2cb0d3dccc13651344315de52b0fe7e06c` on `candidate/copre-cof2b-release-rail-20261118`. Blobs: contract `bccd5deb…`, queue `861b527c…`, bootcard `1f8ccc15…` (`readbacks/input_*.json`).

## Jobs
| Cycle | Job | Commit (local) | Result |
|---|---|---|---|
| C1 | J1 protocol R0, 4 reject receipts, validator | 034da416 | done, superseded by J2 |
| C2 | J2 R1 validator, closes 4 R0 weaknesses | aa920ed1 | 26 tests OK |
| C2 | J3 independent git readback + real readbacks | 47950d46 | 4 real HASH_VERIFIED; negative controls OK |
| C2 | J4 canary writer + simulated vault tests | 502a2686 | 8 tests OK x5; race liveness bug found and fixed |
| C2 | J5 envelopes, this manifest, bundle | (this commit) | see landings/ |

## Re-verify (from a fresh copy)
```
git clone w08.bundle w08 && cd w08/docs/CoOps/w08
python3 -I -B test_covault_readproof.py && python3 -I -B test_canary_sim.py
sha256sum -c SHA256SUMS
python3 -I -B landings/make_envelopes.py --verify
```

## Blockers (scoped HOLDs)
- HOLD_NO_WRITE_TRANSPORT. Authentication: no GitHub account linked to the session. The proxy refused to inject a credential (403) for CoCivium/CoCivium.
- HOLD_NO_RECEIVER. CoVault is private or absent (credential prompt). No receiver identity or attestation method is named.
- Acceptance: 0 of 3 independent challenges.

## Narrowest permission needed
Link the GitHub account, then grant push to CoCivium/CoCivium limited to branch `claude/w08-custody-20261118`, and read+write on CoVault limited to `canary/`. No main, no settings, no other repos.

## Next eligible jobs
1. **J6 push + independent readback** (needs transport): push the branch, then run `readback_git.py` on every file from another session and compare with SHA256SUMS. Gives SOURCE_VISIBLE / HASH_VERIFIED.
2. **J7 real canary** (needs CoVault access): section 5 of the protocol.
3. **J8 attestation verifier** (needs a named key registry): verify the SSH-signed landing commit against the registry to fill `receiver.attestation`.
4. **Independent challenge pack** (no gate): other workers or providers attack the validator and writer; preserve objections.
