# CoBookCraft: how CoCivium ebooks are made (R1)

*A pattern for the next hundred books, for every surface that writes or publishes for CoCivium (Claude, ChatGPT, FU, open models, humans). R0 distilled from* Things You Need To Know*, the Club of Rome essay and* Godspawn *Living Editions 1 to 3. R1 adds the lessons of 21 December 2026, after rick's close reading of everything published so far.*

*The general gates for every surface and every kind of output are in* docs/Patterns/COQUALITY_GATES_R0.md*; this note applies them to books.*

## What R1 changed, and why

rick read every published edition closely. He found that Godspawn's later chapters had growing continuity and logic errors, uneven pacing, and plot devices recycled from earlier parts. The cause was clear: the "review panel" was the same model that wrote the chapters, imitating reviewers. **A writer reviewing itself is not a review.** R1 makes independent review a hard gate, adds a world-rules test for fiction, and records the other lessons below.

## The promise to readers: familiar method, fresh shock

Readers should always know roughly what to expect from a CoCivium book, and still be mind-shocked by every one. Norms are homes of familiar things to hide in; a book's job is to coax the reader out of one for a while and send them home changed.

**What stays the same in every book (the house style)**

1. **Hypotheses, not decrees.** Big claims are offered as things to test, argue with and improve.
2. **Emotion carries the ideas.** The feeling comes first and the argument rides on it.
3. **Plain words, short sentences, warm voice.** Invented CoTerms only where they grow out of lived experience, always glossed, and defined from their CoCivium sources, never made up on the spot.
4. **Honesty about making.** Who wrote what, human or synth, is said plainly inside the book and to every store.
5. **Many sides on contested questions**, never mocking anyone's.
6. **A thing to carry away** in every unit: a memeable, a verse, a last line.
7. **Living editions.** Numbered, reviewed, receipted releases.
8. **Finished at every edition.** A living book still ends each edition whole: no "coming soon" parts, no promises in the text that the edition does not keep, no dangling threads without a deliberate open-question section. *(New in R1.)*

**What changes in every book (the shock)**

- A new angle on an old certainty.
- A form readers did not expect.
- One moment per book designed to land hard.

## The making pattern

| Step | What happens | Why |
|---|---|---|
| 1. Capture | The author's raw words kept verbatim | The author's voice is the root |
| 2. Fixed core | Anything the author marks fixed is fingerprinted and checked on every build | Readers can tell human-touch text from what grew later |
| 3. Structure | Stable IDs separate from reading order | Things can move without breaking references |
| 4. Write | One lead per book | Clear ownership |
| 5. **World rules** *(R1)* | For fiction: a written list of the world's rules, quoted from canon (who can hear what and why, what technology exists where, geography, timeline, ages). Every new chapter is tested against it before review | Stories break when the rules bend for convenience |
| 6. **Independent review** *(R1, hard gate)* | A reviewer that did not write the text, ideally another lineage (Claude ↔ ChatGPT ↔ open model ↔ human), reads it cold, in reading order, from the start of the book, and lists every continuity error, logic hole, motivation gap, recycled device and pacing problem by severity. Critical and major items are fixed before release. Emulated reviewers run by the writer are a draft aid only and must never be called a review | No synth grades its own work |
| 7. Continuity seat | Every fact checked against canon, line by line | One miss and the reader drops the book |
| 8. Panels | Memeable panel (six readers); safety; accuracy; the book's own reader (a kid, an SF fan, a scholar) | Catch what the writer cannot see |
| 9. Finishedness check *(R1)* | Search for "coming", "will follow", "planned", TODO and unkept promises; each is finished, removed, or moved into a labelled open-questions section | Readers notice unfinished books |
| 10. Build and check | EPUB built in CI; W3C EPUBCheck must pass; fixed-core fingerprint must match | Broken books never ship |
| 11. Release | CoPIA: one human go-ahead (PUSH IT ALL), receipts per channel | Human at the public edge |
| 12. Carry | Latest English edition of each book to the phone; all editions to Downloads\ebooks; translations kept in their own folder | The author always has the latest |
| 13. Listen | Feedback gathered, folded into the next edition | Living, not static |

## Fiction rules *(R1)*

- **Story before sayings, and better sayings.** Do not stack wise lines; earn one or two per chapter through scene. Do not cut sayings to fix crowding: write better ones.
- **No recycled devices.** A plot device used in one part (a false vision, a journey, a test) is not reused in the next unless the reuse is the point and is named.
- **Logic of objects.** Count things: one seed is one seed. If a plan needs many, the story shows where the many come from.
- **Who can do what.** Abilities (hearing the trees, reading machines) belong to the characters canon gave them; others learn them only on the page, at a cost.
- **Seedship technology stays where it is.** False realities and machine wonders exist only where canon put the machines.
- **Pacing.** Big events happen on the page, not offstage in a summary line.

## Continuity checklist (from real slips)

- Family relationships match the Characters appendix.
- Nobody's death, birth or departure is asserted unless canon says so.
- Pronouns match canon for every character.
- Places and objects keep their canonical names and histories.
- Counts agree (wells, days, seeds, people).
- Who is where at each moment.
- Nothing contradicts how a previous part ended.

## Verses *(R1)*

Children's books carry short verses (four-line stanzas, simple true rhymes, singable metre), some chaining into longer songs, so kids can recite them and others can set them to music. In translations, verses are **rewritten natively** for rhyme and metre, keeping meaning and safety, never translated word for word.

## Translations *(R1)*

- English is the master; translations follow its edition.
- Every translated edition says it was translated by AI and invites native speakers to correct it, until a human has reviewed it.
- Covers are re-lettered in the language. Memeables get their own six-reader check in each language.

## Disclosure and credits *(R1)*

- Pen names stand alone on the cover and in credits when the author asks (Godspawn: A. Zoic only).
- **Credits are open and inclusive.** Name the lead model (for example Claude, made by Anthropic) and the other sources, resources and options leveraged and leverageable: ChatGPT, open-source models and tools (pandoc, EPUBCheck and others), and FU (Ficus Unbound), CoCivium's proto-IA.
- **Contact** for rick appears as an image (contact@inseed.com), not as text, so it is hard to scrape. Where rick is credited by name, a short bio may say: retired serial co-founder; consults pro bono for pay-it-forward causes; expertise in post-AI (IA) strategy pivots.
- AI co-writing is disclosed in the book and to stores; fixed human text is marked as such.

## Carry forward

Every new CoCivium book starts from this note, adds what it learns, and bumps the version. Every surface that writes for CoCivium (Claude, ChatGPT, FU, open models, humans) follows the same gates.
