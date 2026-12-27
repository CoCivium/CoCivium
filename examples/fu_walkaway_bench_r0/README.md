# FU / CoFU+ | Walk-away benchmark and successor research bridge R0

Status: publicly inspectable review candidate, not a live product, normative protocol, deployment, canon, independent replication or general security certification. 2026-12-10.

## Product thesis

An intelligent assistant should improve the participant's ability to leave it. FU is a proposed free-access, replaceable research and development IA/training mule. Prefer existing licensed open-source software and appropriately licensed model weights, deterministic software for exact checks, local/open models for suitable tasks, and explicitly optional external providers. The model is a replaceable collaborator, not the owner of work, consent, identity or the participant's future. Building the IA from first principles does not require rebuilding every library or training a foundation model from scratch.

Continue the incumbent product work under [#453](https://github.com/CoCivium/CoCivium/issues/453) and [#450](https://github.com/CoCivium/CoCivium/issues/450). This benchmark is deliberately not another chat UI, database, tray, listener, dispatcher, scheduler or runtime owner. It is a portable acceptance challenge usable by competing implementations, including FU's eventual replacements.

## Run the actual fixture

From this directory, with Python 3 and Node.js installed:

    python -B bench.py
    python -O -B bench.py

No model, provider credentials, network, package installation, private material or live services are needed. The Python producer writes fictional canonical JSON into a temporary directory and exits. The harness copies that packet into a separate receiver directory, deletes ONLY its own disposable producer directory, then invokes the Node reader in a fresh process with the packet and expected SHA-256. The reader projects the corrected participant account and the completed result, without inheriting dispatch permission or asserting a receiver ACK. Rereading is idempotent. Historical valid bytes remain historical, not present consent. Designed negative cases include wrong pin, missing bytes, corrupt result, ambiguous JSON keys, source drift, false ACK, inherited authority and machine substitution for the participant's account.

Actual local qualification, 2026-12-10, Python 3.13.5 / Node.js v22.16.0, Linux: 20 distinct checks passed in normal Python, 20 passed in optimized Python, identical output bytes. Exact tested source SHA-256 6879def48c361bd30f508424f78c8e0394dd1fd9e342bf79ad77a2e3e389a507; Git blob 6ce917acc49dbd2c7342707933120325db3ef3d6. [Recorded output](receipt.json), SHA-256 fbd848d312fbf1c4b7debd897d5d8dc60e42367c068fdb5b7f34765b33929e69. The two reports are byte-identical, so one is retained here; 40 executions do not mean 40 unique cases. Source and reports were mechanically reconciled locally (three exact objects, one duplicate-content group, zero warnings, no mechanical semantic-ingestion claim). Output receipt is an author-generated measurement, not an independent party's acceptance. No external effects; disposable local files are intentionally created and removed.

### Limits

Both runtimes are on one host, authored by the same assistant. The pin is passed by the harness, not authenticated by an independent authority. The source reference and blob are bound as expected strings, not fetched at runtime. Only one fictional WorkID, two revisions and a small ASCII JSON profile are exercised; the wire shape is a test fixture, not a new standard. No general parser hardening, real data classification, privacy guarantee, erasure, persistence service, concurrent writers, real restart of FU, model replacement quality, distributed failure recovery, production consent or real receiver acknowledgement is established. The reader checks after reading a disposable small file; it is not a hardened untrusted-file service. A valid content hash is not currentness or authorization. Capturing an updated consent record does not prove downstream enforcement or erasure. The next test needs an independently operated recipient that recovers actual authorized exported work on another failure domain, with the original runtime unavailable.

## Reuse and preserve

- [CoCarry browser-independent recovery contract](https://github.com/CoCivium/CoCivium/blob/4cc8b0d4bde2325cd81314039f2c0003f2e2b15b/docs/Evolution/COCARRY_BROWSER_INDEPENDENT_RECOVERY_R0.json), Git blob 2e7bac643cbfa4125e4c10a34cccbc986e817131: stable WorkID, durable trigger, fenced writer, explicit blockers and receiver evidence. This fixture extends the comparison space, not that schema.
- [CoGbx universal UX exemplar](https://github.com/CoCivium/CoCivium/tree/main/examples/cogbx_ux_exemplar_r0), README blob 448bd5cdeb4d93a7fa9dc724a0c8bd52875de16d: same in-page immutable work packet projected to human and machine views; not independent recovery.
- [Self-mining and continuity #519](https://github.com/CoCivium/CoCivium/issues/519): preserve accessible source coverage, corrections and rejected alternatives; no total recall claim.
- [Comparative human-AI research bench #539](https://github.com/CoCivium/CoCivium/pull/539): retained understanding, interruption, human review burden, consent and multiagent comparisons. Do not infer superiority from generation volume.
- [G_dSide+ #378](https://github.com/CoCivium/CoCivium/issues/378): plural candidate futures and option retention, uncertain weights, hard rights constraints, comparison against supply and demand.
- [AAIF traceability challenge #80](https://github.com/aaif/wg-observability-and-traceability/issues/80): distinguish execution from terminal result, delivery attempt, receiver observation and durable acknowledgement. Matching task IDs alone are not causal evidence. No A2A conformance claim from this fixture.

## Product acceptance backlog (one work owner; multiple replaceable implementations)

| Relation | Falsifiable product requirement | Hold / failure condition |
| --- | --- | --- |
| CoWalkAway / CoCarry | Export readable, versioned user-owned work, corrections, evidence and open obligations; independently restore with no original provider. | Missing data, proprietary-only dependency, old authority silently revived. |
| CoAgency / CoTruth | Preserve participant-authored records separately from AI interpretation; disputes, refusal and revocation propagate to the actual effect authority. | Conflicting state presented as fact; merely historical grant or sender self-ACK treated as permission. |
| CoBF / CoUX / CoGbx | Different devices and perspectives reconstruct the same work identity, uncertainty, corrections and safe next action. | Interface changes semantics, conceals unresolved evidence, or demands unpaid manual relay. |
| CoGuardian / CoEvo | Propose, test and version changes to components and rules; independent review, explicit scoped authority, staged adoption and rollback. | A component can promote its own privileges, disable exit or bypass affected participants. |
| CoParallel / CoSpeedo / CoMx | Distinguish duplicate proposals, unique validated work, execution, notification, delivery and accepted outcome. | Counting spans, workers, tokens or repeated heartbeats as useful completed work. |
| CoTheoryAll / CoAcademia | Compare human-only, AI-only, ordinary AI assistance, and recoverable participant-governed assistance, with matched task budgets and delayed unaided tests. | Improved immediate output but worse retained understanding or greater total human burden. |
| CoEconomics / G_dSide | Experiment with local compute, voluntary contribution, resource commons and a bounded exploration budget for neglected eligible work. | Hidden cost, coerced contribution, unsafe infinite queues, or preference declared objectively correct. |

## Evolution without capture

Commercial incentives can favor retention and lock-in, but neither open source nor nonprofit ownership guarantees trust. Treat ownership, licensing, funding, telemetry, permissions, ability to fork, data portability, independent verification, and concentration of infrastructure as distinct empirical dimensions. No crown does not mean no accountable authority. The authority to change a rule is different from the ability to generate a replacement. Permit governed, contestable evolution of the policy machinery; do not authorize a component to unilaterally remove safety, privacy, consent, or participant exit protections. Explicitly model who is affected, what changes, who can approve, what evidence is required, how to undo, and how dissenting implementations remain interoperable. Do not infer subjective experience or moral status from self-modification alone.

Free access is a design aim, not zero resource cost or unlimited service. Compare actual energy, compute, maintenance, review, opportunity and externality costs. Treat G_dSide as a plural, revisable research lens on possible beneficial futures, not divine commands, privileged truth or an authorization source. Include participants with little purchasing power without claiming their consent. Use finite eligible queues, budgets and reversible prioritization; reserve a bounded long-tail exploration lane and compare it against supply-, demand- and hybrid baselines. Publish negative outcomes; do not force a single objective score across nontradeable rights.

## Successor and federation

The public file, test and receipt are intended to remain independently retrievable beyond any chat. They may be mirrored or forked under applicable repository licensing and participant rights. Public visibility in one repository is not proof of independent replication, archival persistence, durable receiver pickup or public product release. Prefer a content-addressed snapshot with verified independent recipient readback and an independent restore drill. Do not put private mail, local device paths, credentials, raw conversation exports or participant data into a public mirror. Keep private material in controlled, redundant stores and publish rights-cleared semantic derivatives only.

Next: incumbent #453 owner runs an authorized user-owned export and independent cold reader against the actual application, without creating a rival interface. Existing research owners select matched tasks and review conditions before real participant studies. Invite independently operated human/AI reviewers to falsify the fixture, distinguish transport evidence from effect authority, and propose compatible alternatives. Merge, release and live integration remain owner decisions.
