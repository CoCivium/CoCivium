# CoLoop patterns R0: how our feedback loops behave, good and bad

Status: living log, started 2026-12-27. Steward direction: FU, publications, surfaces, substrates, concepts and CoLex+ all feed back into each other. That is good and bad. Describe the patterns as we meet them, so they can feed the publications.

**Rule for entries:** each one needs a dated instance from our own work. An entry is not a pattern until it has been seen twice. Until then it is a candidate.

| # | Pattern | Seen | Good side | Bad side | Guard we use | Could feed |
|---|---|---|---|---|---|---|
| 1 | **Silent success:** the log says "done" but the artefact is missing | 2026-12-27: overnight drafts scored and logged, files never saved ($r/$R clash) | Logs make the gap findable | Dashboards look healthy while work is lost | The artefact's hash goes in every log row; a lint gate stops the run before it starts | WP06 limitations (done), WP13 CoFailureAtlas |
| 2 | **Zombie surface:** a retired tool keeps coming back | 2026-12-26/27: old bar and rickbar servers respawned three times by a 15-minute healer list | Self-healing works | It heals what we meant to retire, and humans see stale UI | Retire at the source of truth (the expected-state list), not just the process. Keep a revert file | FU front door doc, WP18 |
| 3 | **Self-certification:** the same lineage writes, grades and praises | Flagged in cross-lineage critique, 2026-12-27 | Fast iteration, coherent voice | Agreement mistaken for evidence (echo) | Cross-lineage review, lower of two grades, known-bad calibration, held-out sets owned by someone else | WP03 Golden Braid, WP10 |
| 4 | **Payload flood:** sending everything instead of an index | 2026-12-27: 86 MB, 180 files offered to a model | Nothing is withheld | Most of it is silently dropped by context limits | Manifests and links first, one book per session, state the budget (queue 50) | "Context is the new bandwidth" (candidate paper) |
| 5 | **Relay removal:** machines hand off to machines with receipts | 2026-12-26/27: CoInbox auto-receipts, four deliveries, no human courier | The steward stops being the courier | Silent machine chatter nobody reads | Receipts are human-readable, and anything the steward must act on goes to the ticker or a pop-up | WP11, FU docs |
| 6 | **Expansion before evidence:** new titles outrun tests | 2026-12-27: WP12-19 queued while WP06/10/11 tests are undesigned | Ideas get named before they're lost | A growing corpus of untested claims | Title freeze until the trilogy's tests are designed (queue 51) | WP04 CoLaws (rule expiry) |
| 7 | **Nod compression:** one keystroke carries a large approval | CoNod research, 2026-12-26 | Low human burden | Rubber-stamping; the nod can't carry everything bundled into it | Name the decisions that stay the steward's; irreversible steps still ask | CoNod CoTerm, WP15 CoLead |
| 8 | **Braid between build and book:** failures in FU become limitations in papers, and papers become FU test specs | 2026-12-27: lint incident written into WP06; WP06/10/11 named as FU specs | Claims stay honest; code gets a purpose | Circularity: the book cites the build, the build cites the book | Each side must also cite something outside the loop (outside literature, independent tests) | WP03, CoTheoryAll evidence atlas |
| 9 | **Incident → test → gate:** a failure becomes a permanent check | 2026-12-27: case-collision lint now gates the lane | Each bug class happens only once | Gates pile up and slow everything | Each gate states its cost; review gates quarterly and retire unused ones | WP13 CoFailureAtlas |
| 10 | **Self-matching stop:** a "stop everything named X" command matches its own command line and kills itself mid-step | 2026-12-27, twice: tray and scheduler left stopped until restarted | The pattern match was right about the targets | The follow-on steps (restart) never ran, so services stayed down | Exclude your own process ID, match on exact executable plus script path, and verify after every stop and start | Field manual ch. 6-7, WP13 |
| 11 | **Fabricated system state:** a small local model invents modes, files and steps, then asks the human to act on them | 26 Dec (SMB mapping), 27 Dec (KDE Plasma), 27 Dec 16:00 ("Latched Mode", a made-up relay file, 13 made-up menu items) | Fluent, confident help | The human may paste invented instructions into another AI, or change real settings | A hard rule in the model: no tools, no file names, no states it didn't see; fixed answer "I can't see that from here". Retest after every change (passed 27 Dec 16:05) | WP13, Field Manual ch. 2 |

**Pattern 1, seen again (27 Dec, 11:37):** the same $R/$r clash hit a one-off script Claude wrote, not FU. The lint gate only protects scripts that pass through it. Guard: run ad hoc scripts through the lint too, or use names that can't collide.

## Candidates (seen once)

- **12 candidate -- diagram as a tested artifact:** 2026-12-29, original CoSentience diagram: editable SVG → Inkscape render at phone and print-preview sizes → static contrast, label size, title/description, dashed conjecture and four known-bad control checks → visual self-inspection → independent-lineage content and accessibility review → hash receipt → owner publication gate. Good: factual and visual drift become visible. Bad: successful syntax checks can hide wrong topology, clipped text, reading-order errors or bad print color. Guard: the reviewer must compare caption to diagram, inspect phone and print proof, and check the claim grade; preserve source and rendered receipt, not just screenshot. Automated gate does not certify accessible or correct meaning. This is one dated instance, so remain a candidate until independently seen again. Could feed Field Manual, CoBookCraft and WP13.
- **Fabricated status from a small local model:** CoChat claimed "SMB mapping underway" (26 Dec) and "your desktop is KDE Plasma" (27 Dec). The guard is "state only what a tool receipt shows". If it happens again it becomes pattern 10, and if so it's a strong WP13 entry.
- **Critique fatigue:** many reviewers, each with long lists, and the steward can't read them all. The guard is that one CoLead triages and posts DID/NOT/NEXT.

## How this feeds the fronts

- **White papers:** patterns 1, 3, 6, 8 and 9 are concrete, dated evidence for WP03, WP04, WP06, WP10 and the planned WP13.
- **Ebooks:** CoTheoryAll's evidence atlas can cite this log by version, not copy it.
- **Sites:** the forkable-node template can ship with an empty copy of this table, so every fork keeps its own loop log.
