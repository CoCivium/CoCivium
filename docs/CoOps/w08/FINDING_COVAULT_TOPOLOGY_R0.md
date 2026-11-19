# Finding: CoVault is specified as a LAN/NAS vault, not a GitHub repo (W08, cycle C3)
Status: EVIDENCE-LINKED CORRECTION, CANDIDATE. 2026-11-19. Not authority.

## Assumption under test
The W08 packet (C1) treated CoVault as `https://github.com/CoCivium/CoVault`. W08 R0/R1 designed for a git receiver.

## Evidence against it
`plans/MasterPlan.md` on `origin/main`, blob `88d402f6ebf9e060b244ec1f000ef32cf74fc8fb` (the same blob the dispatch packet cites):
- MP.CGT.0350 defines CoVault/server as the LAN/NAS vault for sensitive assets, crown jewels and offline-protected materials that don't belong in public repos.
- MP.CGT.0200 refers to `vault/CoVault/server` as LAN/NAS server state.
- The plan's sensitivity boundary keeps sensitive material in `vault/CoVault/server`, referenced from public repos only by hash or pointer.
Corroboration: `ops/downloads-custody-r1-20260923` (be15dc65) does custody as local exact-hash comparison against durable local roots, with rails HASH_MATCH_NE_RECEIVER_PICKUP and HASH_MATCH_NE_DELETE_SAFE.

## Consequences
1. HOLD_NO_RECEIVER for a cloud worker is **structural, not a credential gap**. A cloud session reaching an offline-protected crown-jewel store would itself be a CoGuardian concern, so W08-cloud should not ask for that access.
2. The correct actuator for a real canary is one elected **local** process on the LAN. Readback must come from a different local session (and, for A1, a different identity).
3. Public receipts must not disclose vault topology. Readproof R2 adds `landing_ref.kind = "fs"` with an opaque pointer, plus rule P1 rejecting raw paths and UNC shares.
4. The GitHub `git` receiver path (R1) stays valid for **candidate-branch landing** (SOURCE_VISIBLE / HASH_VERIFIED). It is not Vault custody.

## Preserved alternatives (not refuted)
- A private GitHub `CoCivium/CoVault` could also exist, for example as a pointer index. It is still UNKNOWN: the credential prompt can't tell private from absent.
- `CoShareVault` (LAN/NAS mirror of CoShare) might be the intended receiver for public-safe objects, rather than CoVault/server. The receiver choice belongs to the custody owner.

## What would falsify this finding
A governing document newer than blob 88d402f6 that places CoVault on GitHub or another cloud service, or a custody owner's statement naming a different receiver.
