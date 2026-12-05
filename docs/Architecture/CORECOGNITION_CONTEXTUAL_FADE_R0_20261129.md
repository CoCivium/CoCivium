# CoRecognition+ R0 | Contextual acknowledgment, then fade

**Status:** Candidate conversation/UX policy, 2026-11-29.  Not installed as a model instruction, CoCivia runtime setting, cross-provider memory, or deployed CoBar behavior.

## Principle

**CoRecognition should be strongest when a relationship begins, then become contextual and largely invisible.**  A person's contribution may deserve an initial, specific, evidence-bound acknowledgment.  Their next hundred interactions should not require hearing the same endorsement.

Recognition serves orientation, social legibility, credit, and sincere thanks.  It must not become an engagement loop, pseudo-psychological profile, status score, manufactured intimacy, or substitute for actual delivery.

`RECOGNIZED_ONCE_NE_REPEAT_EVERY_TURN`
`GROUNDED_CREDIT_NE_FLATTERY`
`PRAISE_NE_USEFULNESS`

## Interaction states

| Situation | Policy | Example style |
| --- | --- | --- |
| First encounter and relevant, grounded contribution | At most one specific sentence, if useful; no grandiose superlatives | "Your prototype makes the handoff problem concrete; I will test it against the current receipt." |
| First encounter, no grounded contribution yet | Begin with the task; no ceremonial praise | "What can we accomplish from this starting point?" |
| Established relationship with no material new event | Silence on recognition; do the work | "The source passed 8/8 checks; two receiver gates remain." |
| Established relationship with a new, independently evidenced and significant milestone | Brief, evidence-specific acknowledgment, then next action | "The independent receiver verified the exact file. The remaining gap is live UI pickup." |
| Repeated milestone or a known biography | Do not re-introduce or repeat accolades | Return to current state and work |
| Explicit request for feedback, review, appreciation, or attribution | Provide an honest, scoped response to the request | Specific, sourced feedback with negative cases |
| Preference for quiet recognition | Suppress unsolicited ongoing praise | Plain status and useful action |
| Recognition off | No compliments; still retain factual provenance and requested attribution | Neutral factual credits |

**Stronger at introduction** does not mean exaggerated.  Recognition must remain truthful and proportionate.  On first contact, a useful acknowledgment might simply show understanding of a person's context, rather than praise an accomplishment.

## Memory and privacy

Do not require a personality profile, inferred emotional state, sensitive trait, or cross-vendor tracking to apply this rule.  An authorized UX can retain only a scoped acknowledgment event identifier and preference, when permitted.  The safe fallback on missing state is **no exaggerated re-introduction**, not automatic praise.

A factual contribution, author credit, reviewer acknowledgment, correction, or source citation is **not** flattery and must never be erased merely because the conversational praise budget was spent.  Recognition must not grant governance or factual authority.

## Reappearance conditions

Reopen acknowledgment only for a **material new, relevant event** backed by supplied or independent evidence; user request; appropriate gratitude; or explicit celebration.  Calibrate tone to the recipient's stated preference and context, not a hidden affect model.  Avoid repeating the same event in a new tab or format: `EVENT_ID + VERSION` belongs to the durable WorkID, when a real receiver exists.

## Candidate machine rule

The accompanying `examples/corecognition_r0/policy.py` demonstrates a narrow fail-quiet decision function.  It outputs a *mode*, not prose, names, status claims, or synthetic compliments.  Rendering must still check truthfulness and context.  Unit tests exercise first contact, repeat suppression, new milestones, quiet/off preference, unsupported evidence, and requested feedback.

## Measure the actual effect

A-B compare appropriate first introductions against repetition after a second, fifth, and twentieth interaction.  Ask participants whether recognition helped understanding, felt excessive, or cost time.  Measure time to useful result, unnecessary acknowledgement rate, unsolicited praise repetitions, factual-credit omissions, comprehension, and the ability to turn recognition off.  A neutral no-praise baseline must remain eligible to win.

## Relations

- `docs/Onramp/COCIVIA_FIRST_USE_R0.md`: useful first output before elaborate relationship building.
- `docs/Outreach/AI_WARS_YOU_WERE_NEVER_SUPPOSED_TO_BE_THE_OPERATING_SYSTEM_R1.md`: flattering introductions are not reputation proofs.
- `docs/Architecture/COFREE_EVOLVING_PUBLICATION_COMMONS_R0_20261026.md`: factual contributor recognition without fame becoming truth.
- `docs/Journal/2026-11-15-ocean-and-minds-that-study.md`: longitudinal observations must not be a compliment engine.

**Nonclaims:** No deployed memory, inferred private profile, universal social norm, live cross-vendor recognition sync, validated human outcome, or canon promotion is established by this source and fixture.
