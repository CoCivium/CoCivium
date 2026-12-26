# CoBoogie+ and CoRegroup+ R2: what they mean now, and their first run on the books

Status: R2 candidate, 25 Dec 2026. Evolves R1 (docs/Architecture/COBOOGIE_REGROUP_RELATIONAL_RETURN_R1.md) without replacing it. R1's rules stay in force: `COBOOGIE_NE_BLIND_RESCAN`, `COREGROUP_NE_NEWEST_WINS`, `TIME_ELAPSED_NE_BOOGIE_REQUIRED`.

## Plain twins (for the books and the Atlas)
- **CoBoogie+**, *notice what changed*: a short, bounded look across every thread that matters, to find what drifted, broke, appeared or went stale. It produces a list of changes, not a verdict.
- **CoRegroup+**, *settle what's true now, and the smallest next step*: works through that list, keeps the old record, marks what is current, holds what is unresolved, picks one next move per area, writes it somewhere durable, and stops.

Together they make one dance step, echoing the CoTog: **look around, gather in, step on.**

## What R2 adds
1. **Not just sessions.** The pair now applies to any living thing CoCivium keeps:
   - **Books:** every living edition opens with a CoBoogie on its sources, links, priors, reviews and reader notes, and closes with a CoRegroup into one deep wave (design rules 22 and 23; see the steward's note "don't waste an evo round").
   - **Priors:** essays, Substack posts and old sessions get CoBoogied for what has aged, then regrouped into living-source summaries.
   - **People and relations:** after an absence, a CoBoogie of the relationship (what changed for them, what we owe, what is stale) comes before asking anything of anyone. Private details never go public.
   - **The federation (FU):** many nodes report their CoBoogies, and a CoRegroup fans them back in.
2. **Braid view (Golden Braid R1.1).** A CoBoogie walks along every thread of the braid. A CoRegroup re-braids them: on the CoRelagram staff, a CoBoogie is the fan-out and a CoRegroup is the fan-in, which ends on a double bar when the loop closes or on a snap when a thread is honestly left open.
3. **CoSong view.** These are the rhythm's two beats, listening and gathering. A healthy commons alternates them; one that only fans out frays, and one that only fans in freezes.
4. **Three kinds of beings.** Where possible, a CoRegroup's final decision is checked by a different kind of mind from the one that ran the CoBoogie (a human, or another AI lineage) so that the regroup isn't marking its own homework.
5. **Honesty dispositions** (new, alongside R1's): `CLAIM_DOWNGRADED` (a statement was truer than the evidence and is now corrected) and `NOT_YET_READ_BY_STEWARD` (the work is directed but unread).

## First run: the ten books, 25 Dec 2026

**CoBoogie (the changes found):**
- Four Claude review rounds found 26+ majors. The most common was claiming that the steward had read, edited or reviewed a book (`CLAIM_DOWNGRADED` across all ten).
- Phone readers split boxes across pages and squeezed tables, and SVG pictures showed as empty boxes. Fixed in kit R2 and R3.
- CoTheoryAll cites 59 outside links. About 10 refuse automated checks (mostly bot blocks), and CoCivium's own priors are barely cited.
- The steward's Substack essays have aged; the Trump essay should not be cited by the books, and an updated version is to be drafted with a calmer tone.
- The tune claim (that it works as a round) was false and has been corrected.
- Kids' book: the fr/es editions lag behind. The repo history holds a child's initials and a local path, now cleaned from the current tree.

**CoRegroup (what is true now, and the next steps):**
- `KEEP_CURRENT`: all ten books at their latest point editions (CTA 5.2, CC 0.8.2, OCN 4.2, AA 4.2, SL1 4.2, SL2 3.2, RTT 3.2, TWQ 5.2, CoPip 1.14.2, Godspawn 13.2), on GitHub, in the ebooks folder and on the phone. `NOT_YET_READ_BY_STEWARD`.
- `HOLD_MISSING_EVIDENCE`: an independent (non-Claude) review. Next: ChatGPT, after its reset on 26 Dec at 18:10 ET.
- `ROUTE_TO_LOCAL_EXECUTION`: the history scrub for CoCivium and CoPip, in a quiet window.
- One next move per area:
  1. books: a cross-lineage review, then D2D;
  2. pictures: ChatGPT plates from the manifests;
  3. priors: harvest the Substack essays into living sources, plus drafts of updated versions for the steward;
  4. kids: a depth round and fr/es;
  5. FU: a sonification prototype forked from Listen to Wikipedia.
- The detailed list lives in docs/Handoffs/COREGROUP_R0.md (resume point R0.1 and later).
