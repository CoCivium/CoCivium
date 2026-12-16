# FU continuity donor: a receipt must not promote itself

2026-12-10. Public source contribution for review, not a product release or an installed runtime gate.

Reuse the existing [FU owner #541](https://github.com/CoCivium/CoCivium/issues/541), [research contract #543](https://github.com/CoCivium/CoCivium/issues/543), and [IA/FU research handoff](IA_FU_RESEARCH_HANDOFF_20261210_R0.md). This contribution adds a narrow executable negative-control fixture. It does not create another product, controller, scheduler, hypothesis registry or foundation-model training campaign.

## What to inherit

The originating continuity work found that checking a receipt's hash, task fields and answer can still leave the reported model-call duration unchecked. A later isolated historical validator rejected invalid or over-budget durations. Neither version established authenticated telemetry, current permission, an independent receiver, human benefit or live executor admission. Private operational records remain outside this public contribution.

The reusable lesson is to keep claims separate:

| Claim | Necessary evidence, depending on scope |
| --- | --- |
| Byte/record consistency | Exact expected bytes or a documented digest representation |
| Stipulated task consistency | Independent input, version and output expectations, including declared duration bounds |
| Authenticated origin | A separately qualified identity/provenance mechanism and threat model |
| Current permission | Authorized principal, resource, operation, scope, lease/epoch, expiry and revocation checks |
| Receiver acceptance | Exact receiver-origin disposition tied to the relevant object and version |
| Useful result | Task-specific quality and observed effect, not an output counter |
| Walkaway/recovery | Defined absence/interruption and useful continuation, with no duplicated consequential effect |

A source asserting `receiver_ack=true` is not receiver verification. An attacker can alter assertions and calculate a new unkeyed digest. Even a correct answer and consistent record cannot authenticate who performed work, whether elapsed time is truthful, or whether a permitted effect occurred.

## Reproduce this contribution

Run with standard Python 3; no package installation, model, account or network access is needed:

```sh
python3 experiments/cofu/receipt_claims_r0.py
```

The in-memory fixture covers 19 cases: unchanged data; changed data with the old digest; a resealed wrong answer; over-limit, negative, string, boolean, null and missing duration; duration boundaries; wrong work/input/model identity; a boolean answer; a non-object record; an invalid ceiling; a fabricated receiver acknowledgment; and nonfinite data. Intact invented assertions may pass the stipulated contract while origin, permission, receiver acceptance and runtime admission remain false.

Preparation run: 19/19 assertions passed in an isolated cloud Python process on December 10. Source SHA-256: `3d2c3da3d7343d22deb0f13ff7a9bd37f63f2a6f7f89d331e4edda27c142e1fd`. The first run had an incorrect test expectation for non-object integrity; that expectation was corrected. This is an author-run synthetic regression fixture, not independent replication, authentication implementation, production security review, local-model benchmark or human-participant study. The code and prose are newly prepared for this contribution; no private source bundle, transcript, correspondence, credential or device locator is included. Repository license applies; the script declares GPL-3.0-only.

## Successor action with an exit door

1. Recover the current FU owner and source revision before proposing integration. Run this fixture and preserve contrary findings.
2. Keep historical receipt validation separate from live admission. An executor must requalify actual authority, current Stop/revocation, source/config pins, resource budget and destination state before acting. Do not treat this classifier as that executor.
3. Use one source-pinned, useful, non-sensitive task. Persist its intent and permitted effects before execution, verify its result, interrupt around the commit boundary, and restore from exported files on a separately controlled runner without the originating chat or credentials. Inspect an ambiguous destination before retrying.
4. Compare conventional and FU-assisted recovery on correct decisions and total human attention, including setup, interruptions, review, correction and recovery. Include relevant human-only and AI-only baselines before claiming synergy. No such comparative study was run here.
5. Test model, inference-engine and storage replacement separately. Preserve license/source lineage and report lost functionality. A prompt derivative, retrieval change, adapter or quantization must not be mislabeled as newly trained weights.

## Governance and economics are also testable

No capture means participants can inspect, decline, export, revoke, substitute, fork where licensed, and leave. It does not require removing accountable administration. Evolution proposals need inspectable changes, isolated evaluation, independently authorized promotion and rollback; self-modification cannot mint rights over other participants. Mechanisms can be amended through accountable processes rather than made opaque or inescapable.

G_dSide may inform plural prioritization of neglected needs and future participants, with benefit, harm, uncertainty, opportunity cost and dissent recorded separately. It is not knowledge of divine intent or a privileged authority source. Compare it with demand-, supply- and mixed-priority baselines on matched budgets and permit it to lose.

A locally runnable, subscription-optional core is an objective. Hardware, power, maintenance and optional hosting still have costs. Public availability improves discoverability but does not prove durable federation. Qualify separately controlled mirrors, source-byte restoration, withdrawal boundaries and receiver receipts before claiming those properties. No successor is presumed to have picked up this contribution.
