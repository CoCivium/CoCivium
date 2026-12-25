# CoMiddle+ / CoPriMath GlyphRail R0

> **R1 update (25 Dec 2026)** · aligned with the CoTerm Atlas R0 and the CoTheoryAll book draft (DRAFT_R13). The R0 text is kept below.
> - Plain twins added at first use: CoMiddle+, GlyphRail, CoPriMath, CoGibberTru, CoStretch, CoTurtle, CoEvoAll+, CoThumb.
> - **The GlyphRail is now in a book.** CoTheoryAll Chapter 1 and Interlude α print this document's first ring, question rail and `Q&A&@+` and adopt its decoder rule: every glyph must decode to plain text and have a spoken version. The book adds one warning, copied here. In the ring, `⊂ ⊃ > <` are **verbs** (inside, outside, next, back). In CoPriMath notation the same glyphs have other meanings (`⊂` marks a notation line, `⊃` is superset, `< >` compare). Keep the two glyph sets apart.
> - **Senses flagged** (Atlas): *GlyphRail* here is the question-ring / relation-rail sense; elsewhere CoGlyphRail+ names ordered, gated transitions (an ops rail). *CoTurtle* here is the verification-recursion sense of CoTurtles+, not the book's "what stands on what" or the mascot.
> - "CoPriMath / CoGibberTru typed relation IR" is linked to *CoPriMath on trial*: as a foundation it is a proposal on trial [HYP], with dated tests (F15 and the consistency and fruitfulness tests); as notation for typed relations it is in use. [superseded R4 review: R1 read "as a foundation it is [SPEC]". In the book [SPEC] means an idea with no test, so a claim on trial is [HYP] (DRAFT_R22, *CoPriMath on trial*).]
> - CoDoodle, CoNex and CoModelFabric have **no definition** in the Atlas. They are flagged as R&D seeds, not removed.
> - New: a **Rels** block. No statement was superseded.

**State:** PUBLIC_ARCHITECTURE_CANDIDATE__NOT_NATIVE_MOUSE_RUNTIME  
**Observed:** 2026-10-24

## Core decision

The middle mouse button should be a **context summon / relation rail**, not a single overloaded command. *(R1 plain twins: CoMiddle+, summon relations with the middle button; GlyphRail, a ring of symbol-questions you can ask of anything.)*

```
MIDDLE CLICK
-> identify context
-> bind object / region / selection
-> summon compact relation rail
-> rank reversible actions
-> expose inverse / else / not / unknown
-> explicit effect only after selection
-> receipt
```

`MIDDLE_NE_SEND`
`MIDDLE_NE_EXECUTE`
`MIDDLE_NE_AUTHORITY`

## Primary semantic question

Middle-click asks:

> What relates here, what is inverse, what is missing, what is next, and what can be safely done?

## First-ring glyph rail

Candidate compact first ring:

- `◎` focus / observer / inspect
- `?` ask / unknown / why
- `>` next / project / continue
- `<` prior / back / source
- `↔` relations / compare / reversible
- `⊂` include / scope / CoIn
- `⊃` outside / containing context / CoOut
- `¬` not / inverse / contradiction candidate
- `±` alternatives / else / trade-off
- `Δ` what changed
- `∞` wider possibility field, bounded execution
- `✓` proven / pass evidence
- `✕` fail / contradiction
- `⏸` held / blocked
- `⟳` evolve / refresh / rerun bounded cycle
- `⚑` flag / remember / highlight
- `⇢` route / receiver candidate
- `⌘` action menu / explicit command
- `⧉` copy / buffer / payload
- `⌁` trail / history / provenance

All glyphs require text fallback and decoder.

> *R1 note (from CoTheoryAll Interlude α).* In this ring, `⊂` means *inside*, `⊃` *outside*, `>` *next*, `<` *back* and `↔` *compare*: a menu of verbs. In CoPriMath notation lines, `⊂` marks a line written first for synthetic readers, `⊃` is superset and `< >` compare. Readers who meet both should be told which set is in use.

## Question rail

Every context may expose:

`WHO | WHAT | WHY | HOW | WHEN | WHERE | WHEREFORE | WHICH | WHITHER | WHENCE`

plus:

`Q&A&@+`

where:

- `Q` = question
- `A` = answer / candidate answer
- `&` = relation / conjunction / dependency
- `@` = receiver / actor / location / context binding
- `+` = expand / alternatives / evolve

## Relation families

The rail should lazily expose families rather than one giant menu.

### Object
- identity
- type
- source
- owner
- currentness
- confidence
- status
- receiver
- recovery

### Relational
- related to
- depends on
- blocks
- contradicts
- supports
- derives from
- supersedes
- duplicates
- complements
- inverse of
- generalizes
- specializes
- dual of
- predicts
- falsifies

### Temporal
- prior
- now
- next
- future
- expired
- forecast
- counterfactual
- backcast
- recovery
- wake condition

### Input / interaction
- select
- preview
- compare
- copy
- buffer
- drag
- attach
- transform
- summarize
- explain
- inspect source
- ask model
- challenge

### Evidence
- source
- proof
- receipt
- confidence
- uncertainty
- dissent
- missing evidence
- stale evidence
- independent witness

### Authority
- allowed
- not allowed
- requires approval
- local-only
- external effect
- privacy-sensitive
- irreversible
- reversible

### Receiver
- route to
- prepare for
- preview for
- send candidate
- ACK state
- adoption state
- follow-up state

### CoEvo
- expand
- invert
- randomize
- counterfactualize
- compare priors
- generate test
- rerun test
- compact
- retire
- wake
- sleep

## Gesture grammar

Candidate physical grammar:

- **middle click**: summon first-ring rail
- **middle hold**: expand relations / nearby context
- **middle double-click**: compare / related-search mode
- **middle drag**: summon receiver / relation trail
- **Ctrl + middle**: deep evidence / provenance
- **Shift + middle**: compare / inverse / alternatives
- **Alt + middle**: prior / history / supersession
- **middle + wheel**: rotate relation family
- **middle + XBUTTON1/2**: previous/next relation family
- **middle on empty space**: ask about context / what is missing
- **middle on selected text/object**: bind payload / relations
- **middle on CoOrb/CoMap node**: relation neighborhood
- **middle on status glyph**: explain meaning / evidence

Exact mapping requires real device qualification.

## Context-sensitive behavior

Same gesture, different context:

- browser text -> explain / source / compare / ask / copy
- file -> hash / preview / relate / route / recover
- image -> inspect / caption / source / related assets
- code -> definition / references / tests / blame / compare
- email -> sender / thread / draft / evidence / receiver state
- CoMap node -> neighbors / inverse / history / next tests
- blank desktop -> CoOrb summon
- taskbar / CoBar -> currentness / blockers / next action
- diagram -> relation / source / alternate rendering
- terminal -> command explanation / safe candidate / history
- VR/spatial -> radial relation rail

## Inverse rail

Every selected relation may expose:

`RELATION -> INVERSE / NOT / ELSE / NULL / OUTSIDE / COUNTERFACTUAL`

Examples:

- `SUPPORTED_BY -> CHALLENGED_BY`
- `DEPENDS_ON -> CAN_SUBSTITUTE`
- `IN_SCOPE -> OUT_OF_SCOPE`
- `VISIBLE -> HIDDEN_BUT_INSPECTABLE`
- `CURRENT -> STALE / PRIOR`
- `SELECTED -> UNSELECTED_ALTERNATIVES`
- `CLAIM -> FALSIFIER`
- `SEND -> PREPARE_ONLY / DO_NOT_SEND`

## CoPriMath / CoGibberTru relation

*(R1 plain twins: CoPriMath, a maths of relations that rarely says "equals"; CoGibberTru, a reversible in-between language that can be translated back without loss.)*

The rail should project from a typed semantic core, not encode meaning only in visual ornament.

Preferred stack:

```
L0 exact source
-> L1 typed semantic relation
-> L2 CoGibberTru reversible IR
-> L3 glyph rail projection
-> L4 human-readable explanation
```

Every glyph record should preserve:
- semantic id
- meaning
- anti-meanings
- version
- source/provenance
- ASCII fallback
- spoken fallback
- screen-reader label
- cultural/locale scope
- collision set
- decoder
- loss ledger
- authority ceiling
- currentness
- tests

## Scaling to 1000+ relations

Do not render 1000 options.

Use:

`1000+ ADDRESSABLE -> CONTEXT FILTER -> 20 RELEVANT -> 8 FIRST RING -> 1 EXPLICIT EFFECT`

Candidate ranking inputs:
- object type
- foreground app
- pointer position
- selected object
- current work object
- recent action
- receiver
- authority
- privacy
- currentness
- user fluency
- device capability
- evidence state
- human-time saved

## Futures exemplar

The middle rail should be a seed grammar for future devices:

- mouse
- keyboard
- touch
- stylus
- gamepad
- VR controller
- eye-gaze
- voice
- accessibility switch
- future spatial / neural interfaces only with explicit consent

The semantic rail remains stable while physical gestures change.

## Why

This gives:
- high information density;
- low visual clutter;
- one consistent summon gesture;
- context-aware navigation;
- inverse/negative-space thinking;
- fewer manual menus;
- less Rick relay work;
- progressive learning;
- portable semantic grammar across devices.

## Acceptance tests

1. ordinary middle-click remains safe / reversible;
2. first-ring appears in under target latency;
3. same object yields stable semantic ids across renders;
4. glyphs decode to text exactly;
5. inverse relation is available for supported relation classes;
6. color removal does not destroy meaning;
7. keyboard-only equivalent exists;
8. no external effect occurs from summon alone;
9. one user can learn LITE rail without documentation burden;
10. DENSE mode remains opt-in and roundtrip-tested.

## Rails

`GLYPH_NE_AUTHORITY`
`SUMMON_NE_EFFECT`
`POSITION_NE_INTENT`
`ADDRESSABLE_NE_RENDERED`
`DENSE_NE_BETTER`
`INVERSE_NE_NEGATION_TRUTH`
`MIDDLE_NE_SEND`
`MIDDLE_NE_EXECUTE`
`MIDDLE_NE_AUTHORITY`

## CoEvoAll Betters+ broadcast relation

*(R1 plain twin: CoEvoAll+, evolve everything, measured.)*

This rail participates in the wider bounded evolution fabric:

`MIDDLE / THUMB INPUT -> CONTEXT -> CANDIDATE RELATIONS -> CoStretch RESOURCE ELECTION -> CoTurtle CHALLENGE -> TEST -> RECEIPT -> BENCHMARK -> EVERGREEN -> SLEEP / WAKE`

### Expansion families

- CoMiddle / CoThumb / XBUTTON adapters; *(R1: CoThumb+, a rich handoff gesture)*
- CoGibberTru / CoPriMath typed relation IR; *(R1: CoPriMath's larger claim, that it could replace mathematics, is on trial in CoTheoryAll, with translation, consistency, fruitfulness and adoption tests. It is a proposal [HYP], not a result. Its forecast F15 [PRED, dated] fails if no public machine-checked encoding recovers Peano arithmetic and proves a standard theorem by the end of 2031 [superseded R6 review: R1 omitted "and proves a standard theorem", which loosened the book's condition]; it also fails outright if a contradiction is derived, and on fruitfulness if no independent mathematician can name a gain by the end of 2033.)* [superseded R4 review: R1 read "It is [SPEC] until a machine-checked encoding exists", which called a [SPEC] testable.]
- CoDoodle / CoNex experiment generation; *(R1: neither term has a definition in the Atlas. R&D seed: define, or retire.)*
- CoStretch resource selection; *(R1: maximum justified stretch, not maximum utilisation)*
- CoTurtle recursive challenge; *(R1: verification-recursion sense of CoTurtles+, flattened between bounded waves)*
- CoModelFabric local + provider-neutral workers; *(R1: no Atlas definition yet; seed)*
- CoMap / CoOrb / CoBar projections;
- CoFuture / inverse / null / counterfactual lanes;
- FOSS / local-first / provider-substitutable execution;
- historical gate preservation and negative-result retention.

### Million-session boundary

Prefer huge logical work/session address spaces with a small elected active frontier.

`MILLION_LOGICAL_SESSIONS_NE_MILLION_PROVIDER_TABS`
`MAX_STRETCH_NE_MAX_RESOURCE_BURN`
`RESOURCE_AVAILABLE_NE_RESOURCE_SHOULD_RUN`

### Historical test gates retained

Keep these test names visible without upgrading stale evidence into fresh PASS:

- media size >300KB + thumbnail;
- ffprobe success;
- ffmpeg blackdetect zero-event result;
- GitHub HTTP 200 <2s probe;
- Gmail recipient Primary <60s;
- sent/message ID logged;
- Pi compatibility <2s;
- Claude credential-presence probe <1s;
- local Llama/Ollama packet parse <3s.

Only the first group and some local/GitHub probes have historical scoped PASS evidence. Gmail recipient-side Primary, Pi compatibility, Claude authenticated readiness, and full local Llama usefulness remain HELD unless freshly re-proved.

### Cultural / commons rails

`FOSS_FOREVER_CANDIDATE`
`WORKING_TOGETHER_RESPECTFULLY`
`PRIVACY_BY_DESIGN`
`INCLUSIVE_OPTIONAL_PARTICIPATION`
`DISPLAY_REQUIRED_WEAR_OPTIONAL`
`PAY_FORWARD_AND_SIDEWAYS`
`LOLS = LAYERS + LAUGHS + LOVE + LEARNING`

These are cultural/design priors, not automatic authority or universal consent.

## R1 · Rels

- **GlyphRail** · loops: CoMiddle+ / GlyphRail summon loop · evolves: R0 ring (this document) → CoTheoryAll Chapter 1 and Interlude α (with the verb-versus-operator warning) · turtles: rests on CoPriMath, CoGibberTru and the decoder rule / supports CoMiddle+, CoOrb, CoMap · inversion: an unordered glyph list (CoGlyphList+), or glyphs that only insiders can read ("not a mathematics; a priesthood", CoTheoryAll Ch. 1).
- **CoMiddle+** · loops: CoMiddle+ / GlyphRail summon loop · evolves: ? · turtles: rests on GlyphRail / supports CoThumb+, CoOrb · inversion: middle = send or execute (`MIDDLE_NE_EXECUTE`).
- **CoPriMath** · loops: GS-Loop mnemonic · evolves: CoPrimMath (CoLex key) → CoPriMath / CoPriMath+ → "on trial" (CoTheoryAll) · turtles: rests on CoRelation and rarely-equals / supports CoGibberTru, GlyphRail, CoPlanck+ · inversion: bare equality ("=" without a stated closed system).
- **Inverse rail** · loops: ? · evolves: ? · turtles: rests on typed relations / supports the challenge layer ("How to prove this wrong") · inversion: answers shown without their alternatives.

## R1 · Links to CoTheoryAll (DRAFT_R13)
Chapter 1 *How to read an alien* (GlyphRail and the decoder rule) · Interlude α *GlyphRail* · *CoPriMath on trial* · Interlude γ *CoGibberTru*.
