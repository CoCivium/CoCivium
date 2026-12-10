# FU research lab R0: leave the assistant, retain the work

**Candidate experiment, not an installed IA, endorsed standard, or public product release.**

FU (CoFU+) is a proposed free-to-access, provider-neutral research IA. This lab is one concrete, inspectable first-use task: interpret synthetic agent telemetry, export the exact inputs and conclusion, then reconstruct that conclusion in a fresh process without the original conversation or model. No AI service account is required for this task. Source is offered under this repository's license; hardware, energy and optional third-party services still have costs.

## Try it

Use Python 3.10+ and a local copy of the **synthetic** inputs from the proposed [AAIF test kit PR 57](https://github.com/aaif/wg-observability-and-traceability/pull/57), exact fork commit [2cda31d4ce54ef7495c7ed83d683f5b77a4c69f9](https://github.com/astrogilda-forks/wg-observability-and-traceability/tree/2cda31d4ce54ef7495c7ed83d683f5b77a4c69f9/test-kit). The lab does not contact that site or copy its fixtures into this repository.

```sh
python fu_trace_lab.py read /path/to/records.otlp.json /path/to/basis.json
python fu_trace_lab.py export /path/to/records.otlp.json /path/to/basis.json portable.json --source "AAIF proposed PR57 pinned fixture"
python fu_trace_lab.py recover portable.json --sha256 <digest printed by export>
```

Use a new filename for the export. The file contains the original input bytes, not just a summary; do not export private, identifying or credential-bearing data in this public lab. To try a cold exit, take the exported file, exact digest obtained through a trusted separate channel, and this reader to another ordinary Python installation. Do not bring the conversation. No receiver is required to keep using FU.

Digest agreement establishes bytes, not authorship, permission, currentness or external effect. The mapping distinguishes a correlated service receipt from a visible execution attempt, a scripted approval and authenticated authority. Missing evidence is not proof of absence. Duplicate receipts are counted once in the scoped query; inconsistent tickets for the same receipt hold. Service and tenant labels are fixture labels, not verified identities. No signature check or live action is offered.

## Reproduce the comparative qualification

1. Obtain the four cases in the pinned proposed kit above, preserving exact bytes. Obtain the Python generator code block from [AAIF issue 82 comment 7571852572](https://github.com/aaif/wg-observability-and-traceability/issues/82#issuecomment-7571852572), save as export.py with LF endings and one final newline. Review it before running; the runner requires its exact SHA-256 and executes it only in a fresh temporary directory. The generator is not redistributed here.
2. Run `python qualify.py --kit /path/to/test-kit --generator /path/to/export.py`. It reconstructs the additional same-tenant/different-action challenge from [comment 7585613060](https://github.com/aaif/wg-observability-and-traceability/issues/82#issuecomment-7585613060). It uses the existing generator's synthetic SQLite operations, not actual stock agent-runtime telemetry.
3. Compare the emitted report with QUALIFICATION.json. The earlier reader remains alongside the evolved version as an explicit negative baseline.

Observed: earlier reader matched 6/9 published known answers; evolved reader 9/9; all nine bundles replayed in fresh isolated Python processes; six additional controls passed (no clobber, altered bytes, forged conclusion, inflated authority, incorrect input digest, conflicting receipt). The total bundle size exceeded the plain input bytes. No human time-saving or superiority over ordinary open file export has been demonstrated. Known-answer checks are not blind evaluation, live service assurance, independent human first-use, or AAIF adoption. The upstream kit is proposed, not a ratified standard. Two signature cases remain out of scope.

## Research direction: an IA that makes itself replaceable

- **Exit and portability:** a human or another independently authorized IA should be able to recover user-owned work, provenance, uncertainty, decisions, permissions and accessible source bytes without our account, service or model. Confidential state belongs in its own authorized custody, not in a public trace. Export is not consent to public sharing.
- **Open evolution:** prefer reusable open software, local models, ordinary deterministic tools and optional external model adapters. Let candidate reasoning, representations, policies and interfaces evolve through explicit versioned proposals, comparison, correction, independent evaluation and rollback. Self-modification must not silently expand privileges, override a stop or withdraw another participant's control.
- **Research commons:** CoTheoryAll, CoBF and CoUX may contribute alternative theories, falsifiers, evidence relations and accessible interfaces. CoGuardian should preserve bounded authority and an intelligible stop, not confer unchecked administrator or model power. A G_dSide research lens can include neglected needs, public goods and externalities that willingness to pay alone misses; these remain contestable priorities under resource and rights constraints, not proof of a metaphysical or economic theorem.
- **Pay-forward, not capture:** investigate sustainable funding independent of forced retention. Offer fair substitutes, explicit cost and energy accounting, no compulsory telemetry and practical departure. No model, owner or stakeholder is presumed intrinsically trustworthy; evaluate harm, correction and contestability.
- **Comparison:** challenge these hypotheses against ordinary software, open local models, commercial systems and strong information-flow-control architectures. Measure verified outcomes, human attention including checking/repair, delayed unaided comprehension, portability, source loss, false allows/holds, cost and energy. Allow simpler alternatives to win.

Related existing public work: [session self-mining #519](https://github.com/CoCivium/CoCivium/issues/519), [first-use #403](https://github.com/CoCivium/CoCivium/issues/403), [cross-surface receipts #317](https://github.com/CoCivium/CoCivium/issues/317), [resource-first evolution #225](https://github.com/CoCivium/CoCivium/issues/225). This is an additive candidate lab, not a new runtime owner, scheduler, canonical schema or claim of scientific novelty.

**Next external falsifier:** another consenting practitioner supplies their own independently observed synthetic runtime export, mapping and expected answers, then reconstructs the task using only the portable object and checks correctness/effort. Keep actor origin and effect evidence separate. A reproduced gap is a useful contribution. No upstream issue claim or submission is implied by this lab.
