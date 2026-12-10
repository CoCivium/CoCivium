# IA / FU: a research mule participants can leave
**2026-12-10 | Public research proposal, not a product release**

IA and FU are working labels for an inspectable research and training environment. The intended users are researchers, developers and interested participants, including teams using AI tools. Neither label establishes a new scientific category, consciousness, trustworthiness or a deployed autonomous system.

## The contribution
Start from recoverable work and participant agency. Reuse existing CoCivium implementations, model runtimes, queues, interfaces and research before building replacements. Commercial AI services may contribute, but essential operation should be testable without them.

A participant should be able to understand permissions, export their state, revoke access, change dependencies, recover elsewhere, and leave. Freedom includes freedom from this project's own tools.

## Requirements and falsifiable acceptance
1. **Portable state:** export documented, versioned data, task state, dependencies, permissions and provenance. Restore with a separate operator who does not need the originating chat.
2. **Replaceable components:** substitute model, inference engine and storage separately. Run the same conformance suite; report lost features and measured quality, latency, cost and migration effort.
3. **Recoverable work:** interrupt an authorized task around its effect/report boundary. Inspect the destination before retrying; demonstrate recovery without duplicate consequential effects.
4. **Governed evolution:** proposals produce inspectable diffs, evaluations and rollback points. Test an improvement, a harmful regression and a permission escalation. Promotion needs the appropriate authority; apparent model competence does not create permission.
5. **Human walkaway:** over a defined interval, remove routine human relaying and the primary hosted inference service. Measure useful completed work, manual interventions, stop behavior, recovery and costs.
6. **Federated custody:** retain separately controlled copies and test restoration. Public availability, a file hash and a mapped storage share are different facts; none alone proves independent receiver acceptance.
7. **Usable control:** explain activity plainly, offer accessible pause/stop/export controls, show freshness and uncertainty, and keep experiments away from essential household services.

Parallelism is admitted against resource budgets, privacy and collision domains. Independent research can run concurrently; each consequential shared effect has one elected actuator. Measure useful verified outcomes, not prompts, workers or contribution counts.

## Evolution and no-capture economics
Administrator controls are not inherently unethical. Unaccountable, opaque or inescapable control is the concern. Participants need inspectable rules, appropriate consent, revocation, appeal, substitution and lawful fork/exit paths. A system's own proposals remain bounded by its authority; self-modification is not a source of self-granted rights.

The aim is broadly accessible, appropriately licensed software and optional hosting, not a promise that hardware, electricity, networking, support and maintenance cost nothing. Disclose funding incentives, recurring costs and dependencies.

G_dSide is used here as a proposed evaluation frame: benefit, harm, consent, truthfulness, fairness, uncertainty, reversibility and effects on future participants. Record disagreements and distributional effects instead of collapsing everything into one moral score. A long backlog is not justification to collect private data, expand authority or generate perpetual low-value activity.

## What this session contributes, and its limits
Historical bounded tests reported three successful structured-output probes. A resource-advisory experiment matched deterministic policy in three of four scenarios; an eligible fallback was missed and the answer was rejected. This supports keeping model suggestions advisory.

A separate three-case recovery verification accepted intact data and rejected damaged and missing copies under Python socket/subprocess guards in a cloud workspace. That was not an operating-system internet outage, a local production worker, independent pickup or full disaster recovery. Those detailed operational records remain private.

The small example below is independently reproducible with standard Python, synthetic in-memory data and no model, account, network call or package installation. It tests integrity classification only. All three assertions passed when prepared on December 10. It does not test signatures, trusted provenance, hostile manifests, large-file handling, authorization, replication or persistent operation.

```python
import hashlib, json
def verify(files, manifest):
    errors = []
    for name, digest in manifest.items():
        if name not in files:
            errors.append([name, "MISSING"])
        elif hashlib.sha256(files[name]).hexdigest() != digest:
            errors.append([name, "HASH_MISMATCH"])
    return {"verified": not errors, "errors": errors, "receiver_acceptance": False}

original = {"state.json": b'{"task":"research","status":"held"}'}
manifest = {n: hashlib.sha256(b).hexdigest() for n, b in original.items()}
cases = [
    ("intact", original, True),
    ("damaged", {"state.json": b"changed"}, False),
    ("missing", {}, False),
]
results = []
for name, files, expected in cases:
    result = verify(files, manifest)
    assert result["verified"] is expected
    assert result["receiver_acceptance"] is False
    results.append({"case": name, "passed": True, "result": result})
print(json.dumps({"cases": results, "all_pass": True}, indent=2))
```

## Successor contribution order
Read current owners and existing source pointers. Preserve useful implementations and negative results. Run the exit, substitution, governed-evolution, recovery and walkaway experiments above. Publish reproducible, rights-cleared findings with explicit boundaries; keep private records in permissioned custody.

No successor session is presumed to have read or accepted this proposal. This page is a contribution to the existing public R&D program, not a competing controller or an instruction for a visiting model.

See the existing [project introduction](../../README.md), [pre-launch policy](../../PRELAUNCH.md), and [machine-readable discovery index](../../ai/index.json). Discovery is not authorization.

**No coercion, no corruption, no crowns. The exit door must actually open.**
