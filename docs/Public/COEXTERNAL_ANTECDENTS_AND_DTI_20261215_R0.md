# CoCivium origin/antecedent verification and FU portability frontier | 2026-12-15 | R0

**Public candidate research, not canon, legal priority adjudication, peer review, verified benefit or product integration.** This is a qualified external-source supplement to [the eight-work CoRoot antecedent crosswalk](../../examples/cohalo_evidence_lens_r0/EXTERNAL_ANTECEDENTS_R0.md) and [freeze-rescue bootcard](COFREEZE_RESCUE_20261215_R0.md).

## Primary-source chronology, checked within bounded scope

| Earlier independent work | Bounded date/status | Relevant CoCivium root distinction |
| --- | --- | --- |
| [W3C PROV-O](https://www.w3.org/standards/history/prov-o/) | W3C Recommendation, **2013-04-30** | Established `wasDerivedFrom`/`wasAttributedTo` semantics predate our graph/claim lens. Neither a document hash nor a graph label determines the world's earliest discoverer. |
| [ActivityPub](https://www.w3.org/TR/activitypub/) | W3C Recommendation, **2018-01-23** | Federated communication/social relationships had a prior interoperable standard; CoCivium is not inventing federation from scratch. |
| [Data Transfer Project](https://github.com/dtinit/data-transfer-project) | Its repository says **formed in 2017**; [2018 public launch](https://opensource.googleblog.com/2018/07/introducing-data-transfer-project.html). [DTI describes its project as created in 2018](https://dtinit.org/open). | Different formation/launch usages must stay distinct. Provider exit/portability is important prior work, not newly discovered by FU. |
| [Model Cards](https://research.google/pubs/model-cards-for-model-reporting/) | Published research, **2019** | Independent prior precedent for model-specific intended use, limitations and evaluation reporting. A CoHalo claim lens is not an evaluated model card. |
| [Solid Protocol](https://solid.github.io/specification/protocol) | Current linked draft **v0.11.0, Solid Community Group; explicitly not a W3C standard** | App/data separation, permissioned independent storage and user choice are independent established design objectives, but FU has not implemented Solid Pods. |
| [Open Badges 3.0](https://standards.1edtech.org/open-badges/specifications/standards/v3p0) | **Final released 2024-05-27**; revisions have continued | Evidence-bearing portable visual marks already exist. CoHalo's unsigned schematic is emphatically not a signed achievement badge or independently endorsed reputation score. |
| [W3C Verifiable Credentials Data Model v2.0](https://www.w3.org/standards/history/vc-data-model-2.0/) | W3C Recommendation, **2025-05-15** | A real issuer/holder/verifier credential ecosystem is a distinct standard. An unsigned project JSON claim is not such a credential. |
| [C2PA 2.4 provenance explainer](https://spec.c2pa.org/specifications/specifications/2.4/explainer/Explainer.html) | Specific publication-priority date not asserted in this bounded check | C2PA itself warns provenance alone does not establish the factual truth of an image. CoHalo must make the same distinction for logos, theories and company claims. |

**Correction to an older crosswalk gap:** The Open Badges 3.0 release date is now qualified from its official revision history (May 27, 2024); it should no longer be shown as wholly undated. Do not retroactively claim the original R0 was more complete than it was. The DTP 2017 versus 2018 description is a formation/launch ambiguity, not evidence of a newly discovered universal priority date.

## Newly identified FU alignment opportunity: a published AI conversation interchange schema

The [Data Transfer Initiative's AI Conversation History format](https://schemas.pub/schemas/24), added **2025-11-13**, describes structured export/import of AI conversations using `details`, `identifiers` and `messages`. Its public [source JSON Schema](https://github.com/dtinit/schema-refs/blob/main/dti/ai-conversation.json) exposes message text, sender, timestamp and context metadata. This is a concrete external interoperability candidate for FU's user-owned conversation-history portability.

**Do not conflate two object types:** FU's current `CoCivium.FU.PortableWork.R0` draft (name, goal, context, source, next deed, work ID and zero-authority flags) is a **work envelope**, not a verbatim multi-message DTI conversation history. No lossless conversion, DTI conformance, real provider export, credentials, participant consent or independent receiver test is established.

Next implementation candidate is a **quarantined, consent-aware DTI import probe**, not an automatic direct FU importer. Before implementation: record schema version and source URL; validate exact bytes and sender/timestamp preservation; reject malformed/duplicate data; carry arbitrary conversation text only in a private test fixture; keep `authority=NONE`, `consent=false`, `receiver_ack=false`, `execution=NOT_EXECUTED`; never infer real tasks or user preferences as authoritative from imported chat. Preserve a reversible export and an auditable refusal path. Importing a conversation is not permission to execute it or to publish it.

An independent prior-art reviewer should challenge the completeness of this list and distinguish antecedents, parallel convergence, adaptation and genuine bounded contributions. The goal is **CoCivium credited for work that survives correction**, not a logo claiming that roots predate all earlier research.

## Evidence classification and rights

- `SOURCE_OBSERVED`: externally published text/dates/status checked from linked primary sources.
- `RESEARCH_PROPOSAL_ONLY`: suggested relationship of those sources to CoCivium and FU; untested interop design.
- `NO_GLOBAL_FIRST`: there is no exhaustive scholarly or patent review establishing first discovery.
- `NO_STANDARDS_CONFORMANCE`: FU and CoHalo make no compatibility or accreditation claim.
- `NO_PRIVATE_TRANSCRIPT_INGESTION`: no user's conversation or provider archive was imported by this research.
- `NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_PRODUCT_RELEASE`.

Next safe action: a bounded open-source, synthetic DTI schema round-trip probe owned by the FU workstream, independently testable before any claim of provider migration.
