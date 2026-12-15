# CoCivium CoRoot / CoHalo evidence lens R0

**Public draft review / no service deployed / not approved brand master / no certification.**

This folder implements a narrowly scoped **CoCivium-owned-surface prototype**: a quiet bottom-right three-halo schematic opens an evidence panel in which visitors can see what CoCivium claims, source links, nonclaims, held priority claims and a correction route. It is not a general reputation database.

## Files

- [index.html](index.html): entirely offline, single-file interactive demonstrator. Open directly in a browser; no server, app account, model or network required. External source links open only when selected by a person.
- [claims.json](claims.json): sole source for six machine-readable, project-specific claim records; includes explicit unsupported novelty/priority cases. No secret user data or signatures.
- [index.template.html](index.template.html) and [build.py](build.py): deterministic source embedding. Build only in a fresh empty target directory; the build deliberately refuses to clobber index.html.
- [test_contract.py](test_contract.py): deterministic Python contract/unit checks of the ledger and generated page.
- [test_browser_r1.cjs](test_browser_r1.cjs): exact-source-pinned Edge + Puppeteer desktop/mobile interaction test, 25 bounded checks. Isolated temporary profile and offline mode.
- [receipt_browser_qa_20261214_r1.json](receipt_browser_qa_20261214_r1.json): original actual X2 passing receipt. An earlier failed browser test was retained **privately** because its only failure was a bad key-order assertion, not an app misbehavior.
- [halo_schematic_r0.svg](halo_schematic_r0.svg): schematic gray three-arc stand-in only. Not an approved logo, certified seal, verified-credential issuer, or substitute for the historically sourced CoCivium master.
- [COCIVIUM_COROOT_COHALO_BRAND_CONTRACT_R0.md](../../docs/Brand/COCIVIUM_COROOT_COHALO_BRAND_CONTRACT_R0_20261214.md): root/derivative priority and attribution semantics, audiences, rights, nonclaims and existing public references.

**No original historical logo was copied from private archives to GitHub.** A known three-halo SVG was read and hashed on a permissioned private storage share; rights/master approval must be resolved separately. This demo's schematic is intentionally marked as provisional and should not be mistaken for a new canonical logo.

## R1 no-obstruction source correction (2026-12-14)

The original fixed corner control was found to cover page copy in a 320/390/1280px automated scroll audit. The revised example reserves an 84px bottom rail, keeps content in an accessible scroll region, and leaves the claim panel voluntary. **Do not treat an unobstructed viewport as human UX acceptance.**

The changed HTML passed 16/16 source/schema checks, 25/25 offline browser interaction checks and 24/24 accessibility/visible-occlusion checks. See [the bounded audit and preserved failure history](ACCESSIBILITY_NON_OCCLUSION_REVIEW_20261214.md), [new UI receipt](receipt_browser_qa_r2.json), [new access receipt](receipt_access_audit_r2.json), and [the source-pinned visibility audit](audit_access_r2.cjs). The original receipt remains a historical test of the original source, not the present HTML.

## R2 actual cited-source verification (2026-12-14)

The public six-claim ledger cites five distinct project documents through six source-reference edges. A new [source lineage verifier](verify_claim_sources.py) checks the actual content bytes and Git blob hashes at their immutable source commit, rather than merely checking for a 40-character hash. It also requires bounded literal witness terms and retains explicit no-priority/noncertification gates.

**Executed X2 results:** 5/5 exact project-source bytes and 6/6 source-reference edges PASS both from offline fixtures and from fresh anonymous GitHub retrieval. [Offline source receipt](receipt_source_lineage_offline_r0.json) and [fresh public-fetch source receipt](receipt_source_lineage_direct_r0.json). The [reproducible seven-control harness](test_lineage_negative_public.py) passed 7/7 in both [offline](receipt_lineage_negative_offline_r0.json) and [public-fetch](receipt_lineage_negative_direct_r0.json) modes. It rejects changed bytes, forged hashes, moving URLs, unearned priority, fraudulent signature status and foreign attribution.

Run from this directory with Python 3 and public internet available:

    python3 verify_claim_sources.py --ledger claims.json --online --receipt my_source_check.json
    python3 test_lineage_negative_public.py --ledger claims.json --online --receipt my_negative_check.json

Use new, unique receipt paths; both commands fail closed and refuse overwrites. The source-only results do **not** establish historical first discovery, a scientific theory, semantic truth, independent researchers' endorsement, human first-use, or a production CoHalo service. See [source-lineage scope and limitations](SOURCE_LINEAGE_AUDIT_20261214.md).

## Parallel R0 expansion: antecedents, builder integrity, uncoached first use

Three independent, bounded lanes were qualified on 2026-12-14, with **one GitHub draft-branch writer**. See [the external-antecedent crosswalk](EXTERNAL_ANTECEDENTS_R0.md) (eight primary-source examples; 13/13 schema checks, no global novelty claim), [the builder safety preflight](BUILD_PREFLIGHT_REVIEW_20261214.md) (17/17 unit controls and 7/7 real builder-process controls; valid index.html regenerated **byte-identically**), and [the independent first-use study protocol](FIRST_USE_CHALLENGE_PROTOCOL_R0.md).

The study now has a [plain-text evidence-link comparator](baseline_plain_evidence_link_r0.html), a [deterministic generator](make_baseline_portable.py), [machine-readable tasks](FIRST_USE_TASKS_R0.json), and a [43/43 source-bound offline browser comparison](90_COMPARATOR_QA_R0.json) tested using [this runnable harness](test_comparator_r0.cjs). **Zero real humans were enrolled or tested.** Functional equivalence does not show whether an icon improves comprehension or merely consumes attention.

The normal build.py now calls validate_ledger.py to reject unsafe evidence-link schemes, duplicate keys/claims, false signature or reputation metadata, and unearned promotions of HELD historical-priority claims. It does not certify the page. The actual generated candidate HTML remains unchanged and prior UI receipts remain valid for that exact source.

**Next owner gate:** external research credit challenge, brand-owner logo review, and a consenting independent first-use comparison. No automatic website publication, CI resource spending, brand mandate, provider authority, or CoEx inferred.

## 2026-12-15 cold-clone replay (preferred default for successor sessions)

**Why this exists:** Some older R0 tests use exclusive, fixed receipt filenames and the repository tracks those historical receipts. Running those test scripts directly from a new Git checkout raises `FileExistsError` *after* their checks. This is a **reproduction-path defect**, not proof that their earlier results were fabricated. Do not delete or overwrite historical test receipts to work around it.

[`verify_cold_replay_r0.py`](verify_cold_replay_r0.py) is the elected clean-replay entry point. It checks the exact tested HTML and A/B baseline SHA-256, stages a **disposable copy without historical result files**, bounds concurrency to at most five workers, reruns selected test suites, and writes exactly one new, exclusive receipt outside the source tree. Existing files and previous receipts remain unchanged.

On Windows with Python 3, Node, Edge and an **already installed** Puppeteer module:

    $env:FU_PUPPETEER_MODULE_PATH = 'C:\path\to\node_modules\puppeteer'
    python verify_cold_replay_r0.py --source . --output C:\Temp\cohalo_fresh_replay.json --browser --online --jobs 4

`--browser` enables the three offline Edge suites; `--online` explicitly retrieves five pinned, **public** GitHub source documents. Omit either to avoid its resource/network use. Without extra options, four Python suites and two exact regenerations run offline. Do not use a preexisting output path. No credentials, package installation, scheduler, mutation of a live website, or inference of independent receiver approval is needed.

Observed from a fresh public checkout on X2: **11/11 bounded jobs PASS**, including UI 25/25, sampled accessibility 24/24, A/B mechanics 43/43, schema 16/16, preflight 17/17, builder 7/7, prior-art contract 13/13, public source bytes 5/5 plus 6 reference edges, public lineage negative controls 7/7, and byte-identical page/baseline rebuilding. See [sanitized public receipt](91_PUBLIC_FRESH_REPLAY_SUMMARY.json); its original private full receipt remains on X2 and is hash-pinned by the public summary. This is **one physical host**, not a human first-use or off-host reproduction.

## Observed proof

- The generated page and ledger matched byte-precisely during local testing.
- 16/16 Python source and schema checks passed.
- 25/25 headless Microsoft Edge offline UI checks passed on X2 with the R1 test after a test-harness key-order error was corrected.
- Verified six claim cards and category filters, opening/closing, keyboard Enter/Escape, evidence links, structurally equal JSON export, no cookies/localStorage, no observed page HTTP(S), mobile 390 CSS-pixel fit, and visual screenshots.
- Screenshot files and raw X2 workstation evidence remain in the private CoFarm proof root, not released as public user-acceptance claims.
- No human study, site deployment, independent-host reproduction, third-party reputation scoring, licensed original mark, VC signature, or status promotion occurred.

## Run the available checks

Use Python 3 to run the static source/claim checks:

    python3 test_contract.py

The existing Node + Puppeteer harness requires an installed Edge browser and Puppeteer module, e.g. on Windows PowerShell with preexisting dependencies:

    $env:FU_PUPPETEER_MODULE_PATH = 'C:\path\to\puppeteer'
    $env:FU_EDGE_EXECUTABLE = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
    node test_browser_r1.cjs

The browser harness is pinned to the historical index.html SHA-256 shown in its source, refuses source drift, and creates a local receipt exclusively. Run from a fresh, disposable copy if you need to repeat it, because the prototype intentionally does not overwrite prior receipt files. This is not a cross-platform or cross-browser acceptance claim.

## Core distinction

The three halos give the project a **recognizable visual signature**, while the panel provides a *falsifiable claim grammar*. A Halo must not imply endorsement, universal trust, origin priority, proof of merit, or control over someone else's identity.

W3C PROV-O supplies useful external derivation and attribution vocabulary. W3C Verifiable Credentials 2.0 is a possible future standard for independently verifiable attestations; this example contains **none**.

**Next safe action:** incumbent design owner reviews mark fidelity/rights and the case for default surfaces; independent first-time users then test evidence comprehension and whether the badge obstructs work. Preserve their negative results.

Status: PUBLIC_SOURCE_CANDIDATE, UX_ACCEPTANCE_UNPROVEN, ORIGINAL_LOGO_RELEASE_HELD, NO_REPUTATION_CERTIFICATION, NO_CANON_COEX_RUNTIME_INFERENCE.
