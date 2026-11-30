# CoMail+ R0 | Fixed invitation ↔ living resource

**State:** `PASS_BOUNDED_OFFLINE_DEMONSTRATION__NOT_SENT__NOT_AUTO_PUBLISHED__NOT_RECEIVER_ACK`. This is a synthetic, public-safe, portable design/test donor for **existing** CoFree+, CoLivingHighlight+, CoPublication Federation, CoRelationshipBraid+, CoSubscription Ecology and CoEvergreen+ concepts. It is **not** a new email standard, email account, social network, donation service, installed X2 app or externally hosted endpoint.

## Open in thirty seconds

Open `index.html` locally, or on a properly configured local static viewer. It contains one **synthetic unsent** historical invitation, an exact stable resource identifier, three immutable hash-bound versions, a predecessor/successor comparison, and a local unsent feedback export. Selecting `v0` or `v1` means inspect that version. `View latest` selects `v2`. The static `feed.atom` illustrates optional independent change discovery; it does not register subscribers or issue notifications. Original/older snapshots remain available rather than being rewritten away.

The page performs no HTTP request, send, sign-in, keylog, subscription, payment or tracking. The feedback export occurs only on an explicit click. A downloaded local proposal has `effect=NONE`, `delivery=NOT_SENT`, and the exact selected source SHA-256. It is a proposal **to someone who might later separately read it**, not a delivered contribution.

## Reproduce

```sh
python3 build.py --check
python3 -m unittest discover -s tests -p 'test_*.py' -v
# Run this only on a clean CoCivium repository checkout; it validates donor git blob pins:
python3 build.py --check --check-donors
# Optional browser acceptance (requires Chromium / Playwright):
python3 tests/browser_qa.py
```

`build.py` deterministically reconstructs `index.html`, `feed.atom`, and `receipt.json` from `fixture.json` and `template.html`. It never modifies past versions during `--check`, and fails on mismatching output. `fixture.json` forbids recipients, outbound URLs, payment endpoints, live subscriptions and artificial claims of sending. Any version modification without its matching content hash fails validation; a new version must be separately reviewed. Source docs are pinned to exact GitHub blob identities. This is a source pin, not an adoption or recipient ACK.

Initial isolated Python 3.13: **75/75 tests PASS**, with **37 positive checks and 38 named fault controls** (test inventory is authoritative). Isolated headless Chromium: **50/50 desktop/mobile interactions PASS**, with **2 direct `file://` navigation holds** due to the test approach/sandbox. Earlier false-negative QA fixtures (substring test and direct-navigation race) are preserved as scoped FAIL historical notes; corrected fixtures passed without relaxing the production contract. Independent CI/source readback remains a separate gate until actually performed.

## Why the note cannot itself evolve

Ordinary email is delivered as a historical provider message. A later updated website does not rewrite that original provider message and cannot prove a recipient read the current link. Model the two separately:

```text
FIXED_EMAIL / HISTORICAL_MESSAGE_ID / SENDER / RECIPIENT / SENT_RECEIPT
                             |
                             | stable RESOURCE_REF (not permission)
                             v
LIVING_RESOURCE_ID -> IMMUTABLE V0 -> IMMUTABLE V1 -> IMMUTABLE V2
                             |                        |
                 PER-VERSION HASH / TIME / WHY         + CURRENT POINTER
                                                       |
                                                       + CHANGE FEED
                                                       + READ / CHALLENGE
                                                       + REVIEWED SUCCESSOR
```

The synthetic fixture deliberately has **no sender, recipient or provider send receipt**. For a real message: verify sender mailbox and intended recipient identity, exact content/version, consent and delivery route before sending; differentiate `PREPARED`/`SENT`/`DELIVERED`/`READ`/`ACK`/`USED`. Neither a stable URL nor opening a webpage proves acceptance or a relationship. For a corrected/retracted resource, show explicit correction or retraction in the current pointer while preserving archived snapshots where lawful and safe.

## Evolution and audience boundaries

- **Free access:** content accessible without purchasing or donating, where rights allow. Free **access** is not a claim every third-party work is openly licensed or that contributors owe free labour.
- **Support:** no active donation link. A future actual support route requires identity, recipient allocation, accounting, privacy and applicable legal/charitable qualification; never imply a registered charity or tax receipt without proof.
- **Recognition:** opt-in attribution, credited edits, independent replication and acknowledged challenges; donations/fame are not truth votes.
- **Community feedback:** opt-in corrections, disagreement, translations, accessible renditions and new experiments. Feedback remains its own event and does not silently overwrite the resource.
- **Many receivers:** prospective academic, maker, journalist, educator, public-interest and philosophical projections can differ in explanation, not in provenance or authority. A cohort of 1,000 proposed academics is a *candidate relationship index*, not 1,000 subscribers or permission to email them.
- **G_d / ET / CoTheoryAll:** spiritual/fictional/hypothesis lenses remain explicitly typed. Shared symbols or resonant diagrams are not empirical proof.
- **CoTurtle∞+:** recursive candidate review is bounded by actual verification, time, compute, attention and uncertainty. AutoEvo may run periodic qualified checks, never silently grant itself send, payment, private-data or website-update permission.
- **Provider independence:** one living resource may have Atom, RSS, webpage, offline bundle, downloadable JSON, CoMap and CoOrb views, but every *actual* destination has a distinct publication/currentness/cold-recovery gate.

### Existing source contracts, verified source identities at prototype creation

1. [CoFree+ Evolving Publication Commons](../../docs/Architecture/COFREE_EVOLVING_PUBLICATION_COMMONS_R0_20261026.md)
2. [CoPublication Federation + Receiver Interest](../../docs/Architecture/COPUBLICATION_FEDERATION_RECEIVER_INTEREST_R0_20261025.md)
3. [CoRelationshipBraid+](../../docs/Architecture/CORELATIONSHIP_BRAID_FABRIC_R0_20261026.md)

`fixture.json` contains exact 40-character git blob pins. Historical precedents, not claimed protocol implementations:
- [RFC 4287, Atom Syndication Format](https://www.rfc-editor.org/rfc/rfc4287.html) for optional source-controlled change feeds;
- [RFC 7089, Memento](https://www.rfc-editor.org/rfc/rfc7089.html) for historical resource versions and time-based resource access;
- [RFC 8058, List-Unsubscribe one-click](https://www.rfc-editor.org/rfc/rfc8058.html) as a requirement to qualify **only if** actual bulk mailing/list subscriptions are subsequently deployed. No actual RFC 8058 endpoint or DKIM-signed list message exists in this demo.

## Human-time acceptance

For the first legitimate sender/reader pilot, measure one real **opt-in** recipient following a historical note to the current resource, comparing a predecessor, identifying a real correction, and recovering after a broken or expired pointer. Use exact provider send identity, consent and independent receiver-side evidence. Require hosted link safety, public-domain front-door correctness, privacy scan, rights, accessibility and actual feedback route qualification before release. `SOURCE_CODE_NE_LIVE_WEBSITE`, `POINTER_NE_ACK`, `EMAIL_NE_CURRENT_RESOURCE`, `DEMO_FEEDBACK_NE_COMMUNITY_ADOPTION`.


## CoLUE+ outreach staging adapter | 2026-11-09

**State:** PUBLIC_SAFE_SEND_DISABLED_SOURCE; no connected InSeed mailbox, draft edit, recipient send, independent delivery or real relationship uptake is asserted.

The [CoLUE outreach stage gate](outreach_stage_gate_r0.py) and [21 synthetic tests](tests/test_outreach_stage_gate_r0.py) extend the existing fixed-message/living-resource demonstrator. They check mailbox identity, current source revision, recipient/relationship provenance, thread freshness, deduplication, opt-out, lawful basis, claims review and exact-content approval. Even a ready fixture returns `PROVIDER_SEND_CANDIDATE_NOT_SENT` and has **zero outward effects**. Gmail/InSeed/personal sender accounts must never be silently interchanged.

A draft is historical staged content, not evidence that it was approved, sent, delivered, read or understood. Iterative CoEvo changes produce a new exact review/approval boundary, and previous versions remain recoverable. The real InSeed mailbox screenshot and separate Gmail account observations are **not** incorporated into public fixture content.

The existing [CoLiving/CoMail CI workflow](../../.github/workflows/co-living-media-r0.yml) discovers the new tests; its current revision needs independent Actions execution confirmation. The actual CoLUE+ product remains blocked on authorized private account readback, provider receipt identity and a consent-aware receiver workflow; Rick is not the mailman.


## CoLUE R1: bounded evolutionary draft lineage | 2026-11-09

**Source state:** SEND_DISABLED_R1_SOURCE_ONLY. This **extends** the R0 outreach stage gate, never deletes or supersedes its tests, and does not access the InSeed account or send any message.

- [R1 deterministic decision engine](colue_stage_r1.py), [27 synthetic regression cases](tests/test_colue_stage_r1.py). Exact locally tested Git blobs: `d9a7c89bb70ff039aae7c9f3ebfbd08efa0d758b` and `f3607aeb8faeca995ffcb63829801b1bdf4e6fbc`. CPython 3.13.5 **27/27 local PASS**. The older [R0 gate](outreach_stage_gate_r0.py) and [21 cases](tests/test_outreach_stage_gate_r0.py) remain source-preserved. The existing CoLiving-media CI discovers both, but a successful Actions result on the latest commit is not yet independently verified.
- An outreach history is an ordered, source-hash-linked chain `R0 -> R1 -> ... -> Rn` with predecessor SHA-256, exact content revision and no invented improvement through unchanged bytes. Every material edit invalidates prior review/approval for the successor, not the historical predecessor.
- A historical provider-send *assertion* belongs to its exact prior content digest. An **unsent successor remains unsent** and returns `SENT_HISTORY_WITH_UNSENT_SUCCESSOR / REVIEW_NEW_REVISION`; do not overwrite a sent message or treat another draft as already sent.
- Mailbox mismatch, incomplete thread/collision observations, recipient route, opt-out, consent, factual review and appropriate approval continue to block promotion. A caller-supplied receipt or reply boolean is an assertion, **not independent provider/receiver readback**.
- `PREFLIGHT_PASS_NO_SEND` is not actual send authorization. Any external provider send must remain separately authorized, consent-aware, exact-account-bound and independently receipted. No scheduled message or follow-up is installed by this module.

### CoEv applied to its own loop

`OBSERVE_SOURCE_CHANGE -> LINK_SUCCESSOR -> CHALLENGE_FRESHNESS/CLAIMS/CONSENT -> COMPARE_NET_BENEFIT -> PREPARE_EXACT_REVISION -> HUMAN/ROLE_AUTHORITY_GATE -> EXTERNAL_EFFECT_IF_SEPARATELY_AUTHORIZED -> READBACK/RECEIPT -> WAKE_ON_EVENT_OR_QUIESCE`.

The process is recursive in *possible improvements*, not an unbounded stack of simultaneously running workers. Each cycle has version, budget, scope, independent challenges, measurable usefulness, rollback and a stopping condition. No new meaningful revision or qualified trigger means **QUIESCE**, not another draft. In CoSilo/CoSourceGraph, email, diagram, CoOrb projection and article retain typed links to the same evidence-bound WorkID, with private account identifiers and bodies excluded from public files.

**Nonclaims:** `SOURCE_NE_SENT` | `EMAIL_EDITS_NE_PROGRESS` | `RECURSION_NE_UNLIMITED_AUTHORITY` | `HAS_HASH_NE_VERIFIED_PROVIDER_RECEIPT` | `OUTREACH_NE_CONSENT`.

## Donor-currentness successor for CoLiving R0 | 2026-11-30

Current CoPublication donor Git blob
72c9bbc375296c14110701576785369dd20692d8 succeeds the
previous 6c0a394f14a4aa02e76f4296383d19bd14abbfbb.
The previous exact document is a byte-for-byte prefix of the current one;
the appended section concerns CoMegaScroller resilience and explicitly
disclaims a deployed multi-host publication network. The only change to the
synthetic fixture is this source-contract pointer. The fixed-message hash,
resource version IDs and content hashes, rights and no-send contract stay
unchanged. Recompiled static output and receipt reflect the exact new source
pointer; Git preserves the previous snapshot.

The same HTML is indexed by CoNav retro media, whose exact pointer also
requires requalification. This is source synchronization, not email delivery,
consent, subscriber enrollment, live hosting, or receiver ACK. The strict
donor check remains enabled and old/source-new hashes are explicit.

The compiler now writes LF bytes deterministically on Windows and Linux,
and its check mode compares raw UTF-8 bytes rather than newline-normalizing
text. Two additional synthetic tests verify exactness and CRLF rejection.
The Git blob of the resulting HTML is
84c012175c54937d91c2494261b76938a5bb5a5d; a Windows CRLF
worktree hash is not an interchangeable version identity.

## CoRecognition+ R1 editorial suppression candidate | 2026-11-29

**State:** `SOURCE_REVIEW_BRANCH__NOT_MERGED__NOT_LIVE_MAILBOX_OR_SEND_GATE`. This is an additive check in the existing [CoLUE R1 decision gate](colue_stage_r1.py), not a new contact database or permission to send.

- **First introduction:** permit at most one *specific, sourced* acknowledgment when the observer has verified that this is truly an introduction and prior recognition does not already exist.
- **Existing relationship:** no introductory praise replay. Default to useful questions, substantive exchange, accurate attribution and already-held commitments. A specific contextual reference or *new, verified milestone* may warrant recognition, but only with distinct source evidence.
- **No recognition:** ordinary neutral messages retain the previous R1 behavior and are not forced to contain praise or a new history dossier.
- **History missing, disputed, stale, preference declined, repetitive basis, or unsupported personal claim:** fail closed for a **proposed recognition-bearing revision** and review the relationship source. No automated psychographic profiling, guessed history, fabricated admiration or inferred endorsement.
- **Source and consent boundaries:** `recognition` is optional editorial metadata supplied by a qualified observer. This gate does not inspect text or discover whether praise is present; an actual review process must accurately classify the proposed content before claiming enforcement. A metadata assertion is not independent source proof. No public fixture contains real people or private history.
- **Existing first gates prevail:** opt-out, sender/mailbox mismatch, thread identity, collision checks and exact-content approval still apply. Editorial suppression never creates outreach authority, a message send, a receiver ACK, or a relationship.

Typed editorial keys: `relationship_stage` (`INTRODUCTION | ONGOING | UNKNOWN`), `history_verified`, `recognition_kind` (`NONE | SPECIFIC_INTRO | CONTEXTUAL | NEW_MILESTONE`), `basis_ref`, `previous_recognition_refs`, `recipient_declines_recognition`, `new_milestone_verified`, `personal_claims_reviewed`. Private pointers belong only in authorized private custody; decision outputs contain only a hold reason and hashed work/collision identities.

Regression additions: 15 synthetic checks for legitimate introduction, no-praise compatibility, existing-relationship replay, duplicate basis, contextual relevance, new milestone verification, preference, unsupported praise, unknown history, malformed inputs, private-output minimization and pre-existing opt-out/identity precedence. **Source update and tests are not proof of deployment or of automatic praise detection.**

`RECOGNITION_NE_REPETITION | RESPECT_NE_FLATTERY | EDITORIAL_METADATA_NE_INDEPENDENT_TRUTH | PREFLIGHT_NE_SEND`

### CoRecognition+ event-freshness follow-up | 2026-11-30

**Reused incumbent PR / no extra service.** PR #512 now adds a narrowly scoped, backwards-compatible *optional metadata envelope* to the existing `recognition_hold` evaluator; message packets without recognition (or with `recognition_kind=NONE`) retain their normal no-praise flow.

- `recognition_focus`: `BIOGRAPHICAL | CONTRIBUTION | MILESTONE`, which separates a recycled biography from actual new contributions.
- `new_event_ref`: exact canonical event pointer supplied by an authorized editorial reader, not a rewritten compliment or an invented new label.
- `new_event_verified`: strictly boolean **caller assertion**, never treated as a provider readback or independent proof.

For unsolicited `CONTEXTUAL` recognition in an `ONGOING` relationship, require `recognition_focus=CONTRIBUTION`, a nonempty new event pointer and a reviewer-asserted verification flag. Repeated event references and `BIOGRAPHICAL` replay are held even if the praise's `basis_ref` was reworded. For `NEW_MILESTONE`, additionally require `recognition_focus=MILESTONE` and the prior `new_milestone_verified` gate. Explicit recipient-requested feedback or appropriate thanks is a separate future editorial act, not automatically classified as recurring unsolicited praise.

**Limits:** A dishonest or mistaken annotator can still relabel the same underlying occurrence with a fabricated `new_event_ref` and claim `new_event_verified=true`. No text scanning, semantic coreference, contact profile, independent event-readproof, account authority, sending or receiver acceptance is added. Actual source verification must occur in the separately authorized review before the metadata is trusted. Do not claim that syntactic event IDs establish novelty or factual truth. Never withhold factual author credit merely because praise is off.

The original 15 synthetic recognition checks were updated where their accepted metadata now needs a fresh event, and eight additional negative/positive tests were added for event absence, repeated event, rephrased biography, malformed types, and quiet messages. Exact-head CI is a separate gate.

`NEW_LABEL_NE_NEW_EVENT | REVIEWER_ASSERTION_NE_SOURCE_READPROOF | ORDINARY_CREDIT_NE_COMPLIMENT | APPROVAL_NE_SEND`.

## Composed CI proof scope | 2026-11-30 | review-only branch

This **temporary source-only composition** is derived from CoNav/CoMail donor recovery [PR #514](https://github.com/CoCivium/CoCivium/pull/514), exact source head `8f76504901805eaca93142a12d93b95e4d975160`. It layers the unchanged CoRecognition stage engine, unit tests, and independent CoMail CI job from [PR #512](https://github.com/CoCivium/CoCivium/pull/512), exact source head `6e4695ee2c6a7460d864588a1659afd133c117c2`. The two additive README histories are retained verbatim. The composed branch is **not a new authoritative implementation, merge, or public release**, and neither parent PR is superseded.

**Acceptance target:** existing CoNav source-currentness checks and the exact-source CoMail donor/generation check remain enabled; existing fixed historical email/resource data and no-send semantics remain unchanged; the 178-case CoMail/CoLUE regression suite including the two-message no-repeated-praise chronology must pass, including neutral no-praise compatibility and real-account authority holds. This validation does not imply actual sender permission, domain deployment, recipient response, external ACK or human UX acceptance. Source history remains in Git; final adoption needs review of both parent PRs and an elected merged baseline.

`COMPOSED_BRANCH_NE_MERGED_PRODUCT | REVIEW_TEST_NE_HUMAN_RECEPTION | PASS_ALL_WORKFLOWS_NE_EXTERNAL_ACK`.
