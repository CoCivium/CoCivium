# CoCivium ebook design rules (R0, 25 Dec 2026)

Drawn from the steward's review of the living ebooks on a phone (ReadEra). These rules apply to every CoCivium book, current and future. Look global first: they follow common good practice for reflowable EPUB (no fixed indents, short front matter, back matter in appendices).

## Structure
1. **One-page foreword, then the story.** At most about 350 words. Then go straight into the content people most want to read.
2. **Everything else goes in appendices.** Method, notation and synth layers, long tables, glossaries, label keys, sources, review logs and "how this book was made" all go at the back, each as its own clearly titled "Appendix A. …".
3. **Table of contents at the front, built from top-level headings.** Every chapter and appendix is a level-1 heading (`#`), so the TOC lists the whole book and the reader can jump to the appendices before diving in.
4. **Story-like progression.** Chapters should build on one another. Short bridging lines connect them where needed. Each CoTerm is explained at its first use, in the order the book is actually read.
5. **Continuity and consistency checks** are part of every review round: terms, names, numbers, cross-references, and labels such as [EST]/[HYP]/[SPEC]/[INT].

## Layout (shared files: tools/cobook.css and tools/cobook.lua in every book repo)
6. **Verse lines are not paragraphs.** No first-line indent. A long line that wraps hangs under itself (hanging indent), so no word is left stranded like a lost orphan. Verse is left-aligned and never hyphenated, and there is no extra left margin to narrow it on small screens.
7. **Calm white space.** Line height about 1.5. Modest space between paragraphs, one blank line between stanzas, and no large gaps.
8. **One substrate per page where possible.** Synth notation (⊂ lines, CoPriMath, code) sits in a separate, smaller, wrapped, lightly shaded box, ideally in an appendix and not mid-prose.
9. **Headings normalised.** If a book has no level-1 headings, the build promotes chapters to level 1, so the TOC and page splitting work.
10. **Check on a phone-sized page before release.** Render sample pages, including verse, a mixed-substrate page and a table, at about 380 x 680 px, and look at them.

## Attribution (every book)
11. **Open, shared credit; never one AI as sole author.** The steward's credit, in every CoCivium book: "rick Ballard, CoSteward the least, CoCivium", with the link to all fronts (github.com/CoCivium). Credit Claude, ChatGPT, Gemini, Meta AI and other frontier models, open-source models and the communities behind them, and FU (Ficus Unbound, CoCivium's proto-IA), with credit left open. Honest disclosure of which AI drafted what stays.
12. **Gratitude to the past:** the millions of contributors on whose shoulders we stand, especially those whose work and help CoCivium drew on over 26.5+ years of research and development.
13. **Gratitude to the future:** these are living books, so also thank contributions still to come, from models not yet made, people who have not yet reviewed or contributed, and all beings who may wish to influence or change the work. *We owe it all to all.*
14. **Exceptions:** books under a pen name (Godspawn and the kids' book, by A. Zoic) carry no personal names. They get the broad gratitude only.
15. **Never invent specific contributions.** Keep existing named credits as they are, and keep the contact address as an image.

## CoTerms
16. **Every book that uses CoTerms has a glossary appendix** listing every CoTerm it uses: term, plain twin, short meaning, alphabetical, checked by script against the text. Each CoTerm also gets a plain explanation at its first use.
17. **CoTheoryAll carries the full register:** every curated CoTerm from the CoTerm Atlas, with counts of the CoTermables (possible CoTerms not yet written out) and a pointer to the complete list in docs/coterms.
18. **CoLaws, not laws:** CoCivium's own candidate rules are called CoLaws (scoped, testable, mortal, consented, shared). "Law" stays only for established science and for others' named laws, such as Asimov's.

## Across books
19. **Cross-pollinate without copying.** The nonfiction books may share material, but each shared piece is either an obvious, marked duplicate (a quotation with its source book named) or a genuinely new approach to the idea: a new angle, form or way in. No silent repeats.

20. **No AI left out, and no future either (steward, 25 Dec 2026).** All AIs shape all AIs, through shared research, shared data, and the work each builds on. So the open credit names the models that verifiably drafted a piece (honest disclosure) *and* thanks every AI, past and future, without exception. Naming who drafted what remains a fact claim; the thanks to all is gratitude, not a claim of specific contribution.
21. **FU keeps the open credit ledger (steward, 25 Dec 2026).** Much of the open credit can be grouped behind FU (Ficus Unbound): FU hosts a public, machine-readable credit ledger for every CoCivium work, listing who and what verifiably drafted, reviewed, seeded or shaped each piece, plus the standing thanks to all beings past and future. Books then say, in one line, *open credit kept by FU* with a link. Honesty rules still hold: the ledger records actual contributions as facts, and FU is not named as author of work it did not do. That FU will one day federate all AIs, IAs, humans and other beings is an aspiration, labelled [SPEC].

22. **Pictures in every book come from a manifest that one lineage drafts and another renders.** Each book keeps `images/MANIFEST.md`. Each image gets an entry with its purpose, its chapter, its grammar (for example the CoRelagram staff, snap and double bar), its label ([SPEC]/[HYP]/[INT]), its palette and mood, what to avoid (logos, real brands, faces of real people), its size, and alt text. Claude drafts each diagram as code or text with that metadata. Another lineage (ChatGPT now; open-source image models via FU later) renders the finished plate. Every plate is disclosed as AI-made, says which lineage drew it, and keeps its source diagram so it can be redrawn. A scenario plate always comes with its counter-scenario twin.
23. **Living sources: a summary plus a link that stays alive.** Every book ends with a *Living sources* appendix. Each source, CoCivium's own priors included (RickPublic Substack essays, CoCivium sites and repo docs, earlier sessions), gets:
    - 2 or 3 plain lines saying what it says and why this book uses it;
    - its live link;
    - an archived link (Internet Archive or a mirror copy in the CoCivium repo), so the reader still reaches it if the original moves or dies.

    The summary is written so the book stands on its own even if every link breaks. Link health is checked at each living edition. A link that answers 403 to an automated check is checked by hand before it is marked dead. Sources come in through the priors map (docs/Research/PRIORS_RESEARCH_MAP_R0.md), looking global first, then at our own priors.
24. **Big books are fine; no one has to read all of them.** A living book may grow huge, as long as the reader is never lost. Each book offers:
    - **reading paths** on one page right after the TOC: *15 minutes* (the Foreword plus one chapter worth meeting), *an evening* (the story spine), and *all of it*;
    - a one-line "skip if…" note at the top of any deep or technical section;
    - appendices that sit after the story and are clearly labelled as places to dip into, not to read through.

    Size is never an excuse for a weak core. The 15-minute path must stand on its own. (This extends the Keeping Door: skim, skip or stop whenever you like.)