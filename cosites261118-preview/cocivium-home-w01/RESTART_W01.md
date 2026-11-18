# W01 restart manifest

**Objective:** make the CoCivium.org front-door candidate usable by a first-time visitor (brief CoW01.261118; queue entry W01, "CoCivium front-door navigation and accessibility").
**Identity:** worker W01. Envelope session_instance_id `w01s-61dabd329c41`. Claude session `session_01MeMzzxXcrAYEAuJJuSBMqq`. Cycles C1–C3.
**ExState:** LOCAL_ONLY / LANDING_HOLD. Nothing is on GitHub. Every envelope is PREPARED.

## Verified source refs (git objects read 2026-11-18)
- Brief source: CoCivium/CoCivium `a07f1544f83ccf13fad224328558fe77a176223b`, R0 blob `cc4d437f…`
- Link pins: CoCivium `090c532627cd…` (reachable from main) · CoAcademy `615b0e99ad4f…` (master) · InSeed `1d0964637c68…` (main) · CoPolitic-site `0fb29d921fb9…` (main)
- Last seen candidate tip: `2f8b5d2cb0d3…` (adds R1 `946d7667`, queue, contract, bootcard)

## Branch `claude/w01-cocivium-front-20261118` (base a07f154; writes only to this folder)
938ec8e C1-J1/J2 page and tests → aa008e0 EXT_VER evidence → 40c380b C2 (re-pin, wording, 13 tests; preserved from an unobserved turn) → C3 commit (render suite, target-size fix, falsification report, envelopes, this file)

## Recover
```
git clone https://github.com/CoCivium/CoCivium.git && cd CoCivium
git fetch <path>/w01.bundle claude/w01-cocivium-front-20261118:claude/w01-cocivium-front-20261118
git checkout claude/w01-cocivium-front-20261118
python3 cosites261118-preview/cocivium-home-w01/test_w01.py          # stdlib; set W01_GIT_DIRS / W01_DEFAULT_REFS for live git checks
python3 cosites261118-preview/cocivium-home-w01/test_w01_render.py   # needs Playwright and Chrome, otherwise skips
```
Check hashes against `COLANDING_W01.json`. Each envelope_sha256 is SHA-256 over canonical JSON (sorted keys, compact separators, envelope_sha256 excluded).

## Blockers (exact)
- **Landing: authentication.** `add_repo`: "link your GitHub account to let Claude access repositories". `gh auth status`: "The token in GH_TOKEN is invalid." No other authorized write transport was found. Not retried.
- **Narrowest permission that would clear it:** a linked GitHub identity with `contents:write` on CoCivium/CoCivium, limited to the branch prefix `claude/w01-*`. No admin, Pages, merge or main access is needed.
- **HTTP link verification:** the shell proxy returns 403 for github.com web pages, and the web fetcher refuses them (not on its allowlist). Git-object checks pass.

## Next eligible jobs
1. **C4-J1 (blocked: landing).** Push the branch, then read back the commit and every file hash from GitHub (SOURCE_VISIBLE → HASH_VERIFIED).
2. **C4-J2 (ready).** Prototype the combined R2 described in FALSIFY_C3, in a separate W01 folder, with both test suites. Gate: the CoFanIn owner should confirm R2 belongs in W01's namespace, because the queue lists `cosites/cocivium` while the brief says `cocivium-home-w01/`.
3. **C4-J3 (ready).** Package the render suite as a reusable checker for the InSeed and CoPolitic candidates (W02/W03 namespaces are read-only to W01; offer it, don't apply it).
4. **C4-J4 (blocked: egress).** Check HTTP 200 for all 14 URLs from a host that can reach github.com.

## Non-claims
No push, no deployment, no independent review, no receiver readback, no Vault or CoEx custody, no ACK from any other worker.
