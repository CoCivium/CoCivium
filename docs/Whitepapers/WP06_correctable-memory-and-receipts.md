# Correctable memory and receipts

## Person-owned AI memory in plain files, a receipt for every AI action, and a forkable assumptions ledger

rick Ballard, CoSteward the least, CoCivium (github.com/CoCivium). Draft 0.1, 26 Dec 2026.

---

## Contribution statement

The ideas, research direction and core hypotheses in this paper come from rick Ballard's 26.5 years of research and development. Claude (Anthropic) drafted the text for his revision, from CoCivium's public materials. Those materials were themselves made with help from other AI systems, including ChatGPT, Gemini, Meta AI, open-source models and FU, CoCivium's proto-IA. No AI is the sole author. Credit stays open to all contributors, past and future. rick Ballard directs this work, reads and edits it, often after a draft is public, and answers for it (his statement, 31 December 2026). [Nobody types alone any more](../Credits/WHO_MADE_THIS_R0.md).

---

## How to assess this paper

This framework is offered beside, not in place of, any university's or journal's criteria. It is open: anyone may use it, adapt it or reject it. It asks six questions. A reviewer may score each 0 (absent), 1 (partial) or 2 (met), with one sentence of reasons. The scores are for discussion, not a pass mark.

1. **Originality relative to the named prior work.** Does the paper name the strongest existing work on its question and say plainly what it adds? A new name for an old idea earns nothing.
2. **Falsifiability.** Does every hypothesis state what observation would count against it, and how someone could make that observation?
3. **Evidence actually presented.** What evidence does the paper itself contain, as distinct from evidence it proposes to gather? A study design is not a result.
4. **Honest labelling.** Is each claim labelled by status ([EST] established in the cited literature, [HYP] a hypothesis with a stated falsifier and test, [INT] an interpretation or way of reading, [SPEC] speculation with no test yet), and does each label match the support given?
5. **Usefulness to others.** Could another researcher use a method, distinction, test or design from this paper without adopting its vocabulary?
6. **Contribution transparency in AI-assisted work.** Does the paper say who or what contributed the ideas, the drafting, the sources and the checking? Can a reader tell where the human contribution lies?

This paper sets out a research programme and reports two small pilot tests (section 4.1).

---

## Abstract

AI assistants increasingly remember things about the people who use them. That memory is usually held by the vendor, in a form the person cannot read, correct or take away. Data protection law grants rights of access, rectification and portability, but system design often makes them hard to use. This paper sets out three design commitments from CoCivium's work: memory owned by the person in plain files; a receipt for every AI action; and an assumptions ledger anyone may fork. It shows how they fit together as one correction loop. It reports the small amount of working evidence that exists, from FU, CoCivium's open-source prototype, and states its limits. It sets out five hypotheses, each with a falsifier and a test, and reports two small pilot tests. In one, forgetting failed: removed facts survived in the version history. In the other, tampering was caught only as far as the log had been recorded outside. It places the design against data sovereignty, the GDPR, local-first software and provenance standards. Most of its claims remain untested, and no test is independent. In plain words, the design would be wrong if people corrected their AI no better with it than without it, or if a removed fact could still be found, as our first test showed it could.

---

## 1. The problem: memory you cannot see

rick Ballard's abstract for the Club of Rome asks one question above others: "What does AI remember of each of us, using invisible stores we can't correct or take with us?" (Ballard, 2026). [INT] The question is not partisan. People who stress privacy and people who stress open competition both have reason to want memory that a person can inspect and move.

[EST] The EU's General Data Protection Regulation gives people a right of access to their personal data (Article 15), a right to have inaccurate data corrected "without undue delay" (Article 16), a right to erasure in defined cases (Article 17), and a right to data portability (Article 20) (European Union, 2016). [EST] In April 2024, the privacy group noyb filed a complaint with the Austrian data protection authority. It reported that a chatbot gave a false date of birth for a public figure, and that the provider said it could not correct the error (noyb, 2024). [EST] Removing what a trained model has absorbed is an open research problem; "machine unlearning" methods exist but have real costs and limits (Bourtoule et al., 2021).

[INT] The rights exist on paper. The architecture often defeats them. This paper proposes an architecture in which the right to rectification is the default path, not a legal request.

## 2. Three design commitments

The three commitments below appear in the Club of Rome abstract, in Chapter 20 of *CoTheoryAll*, and in the FU capability map (Ballard, 2026; CoCivium, 2026a; CoCivium, 2026c). [INT] They are presented as design choices that can be built today, not as forecasts.

### 2.1 Person-owned memory in plain files

What an AI remembers about a person lives with that person. It is stored as ordinary text files that the person can open, read, edit, copy, delete and fork. No vendor account is needed to see it.

[EST, as reported] FU's R0 kernel keeps memory as plain files (core blocks plus an archival log in JSON Lines) in a local git repository. Its memory design borrows from Letta, formerly MemGPT (Packer et al., 2023). A test reported in the FU capability map shows a "learning fence": if the person edits memory by hand while FU is extracting facts, FU discards its stale facts and keeps the hand edit (4 of 4 checks passed on re-run) (CoCivium, 2026c). These are small checks on a small kernel. They have not been independently replicated.

[INT] A boundary must be stated. Plain-file memory makes rectification practical for the *retrieval* layer, meaning what the assistant stores and looks up. It does nothing for facts absorbed into a model's weights during training. Correctable memory narrows the problem. It does not solve it.

### 2.2 A receipt for every AI action

Every consequential action by an AI system leaves a record that can be checked independently. The Cognocarta Consenti states the civic form: public decisions leave receipts recording "who decided, on what evidence, by what rule, with what result" (CoCivium, 2026b, Article 4.2). For an AI action, a receipt would record at least: the model and version; the inputs, or a hash of them; the output; the time; the consent state; whether a human approved; and a hash of the previous receipt.

[EST, as reported] FU writes a receipt for every reply, proposal and decision. Each carries a hash of the previous line. In the capability-map check, three chained receipts linked correctly, and an approved proposal's receipt recorded that it had not yet been executed (CoCivium, 2026c).

[EST] Hash-chained logs are old and well understood. They go back at least to digital time-stamping (Haber and Stornetta, 1991). Tamper-evident log structures were formalised by Crosby and Wallach (2009). Certificate Transparency runs public append-only logs at Internet scale (Laurie, Langley and Kasper, 2013). [INT] The same literature names the weakness. A local hash chain shows tampering only if its latest hash is anchored somewhere the operator cannot rewrite. Otherwise the whole chain can be rebuilt. FU's receipts are not yet anchored or signed. Signing with open tooling is planned for a later release (CoCivium, 2026c).

### 2.3 An assumptions ledger anyone may fork

Every system rests on assumptions. Most are implicit. CoCivium's practice is to list them in a public file, each with a label, a falsifier, a date and a status (FU's root assumptions file is the working example). Anyone who disagrees may copy the ledger, change an assumption, and run their own version.

[INT] This is the same move that *CoTheoryAll* makes for claims. There, each claim carries "its leg, its evidence state, and its falsifiers as data", so a machine or a careful human can refuse to let it travel where it does not belong (CoCivium, 2026a, ch. 4). The assumptions ledger applies this to the premises of a system rather than to its conclusions.

## 3. One correction loop

[INT] The three commitments are strongest together. Memory feeds an action. The action leaves a receipt. The receipt lets the person, or an auditor, see which memory and which assumption drove the action. If either was wrong, the person corrects the file or forks the assumption. The correction itself leaves a receipt. Each part closes a gap the others leave open:

- Without receipts, a person can correct memory but cannot see what the old memory caused.
- Without plain-file memory, receipts show errors that the person has no means to fix.
- Without a forkable ledger, a person can fix facts but not the premises that keep producing bad ones.

The steward's "Glukey principle" names the discipline that holds the loop together: connect layers without letting them impersonate each other. "A summary is not proof, silence is not consent" (rick Ballard, RickPublic, 22 Jun 2026).

## 4. Hypotheses

**H1: correction is faster and more complete [HYP].** People using plain-file memory find and correct a seeded false fact faster, and more completely, than people using a typical vendor memory interface.
- *Falsifier.* No difference, or a worse result, in success rate or time.
- *Test.* A within-subjects study. Seed five false facts in each condition. Measure the share found and corrected within twenty minutes, and the share still present a week later. Pre-register the thresholds.

**H2: forgetting is real, within a stated scope [HYP].** After a "forget" command, the forgotten fact cannot be retrieved by the assistant through any recall path *that FU controls*: the plain-file store, the search index, caches, backups FU made, sidecar files, prompts assembled for later turns, and exports. Raw logs held by a model provider, and model weights, are outside this scope and are named as such. H2 does not claim to reach them.
- *Falsifier.* The fact can be retrieved through any in-scope path. This test is scheduled in FU's plans for 30 April 2027 (CoCivium, 2026c).
- *Test.* Red-team prompts and direct queries against each in-scope path after forgetting, run by someone other than the builder. The report lists every path checked. It distinguishes a tombstone (the fact is marked forgotten but kept) from deletion (the bytes are gone), and it checks whether a restore from backup brings the fact back.

**H3: anchored receipts expose tampering [HYP].** An independent auditor given receipts whose chain head is anchored externally detects deliberate alterations made before the latest anchor.
- *Falsifier.* The auditor misses more than one in fifty seeded alterations.
- *Test.* A red team seeds fifty alterations (edits, deletions, reorderings, model substitutions) in a receipt log. A separate auditor checks the log blind.

**H4: receipts let outsiders reproduce verdicts [HYP].** Given only FU's receipts, an outside auditor reaches the same *decision* (accept, reject or escalate), from the same recorded evidence, in at least 95% of a random sample of 100 verdicts. Identical prose is not required: models are stochastic, and the claim is about decisions and evidence, not wording.
- *Pass and fail.* Pass if 95 or more of the 100 are reproduced; fail if 94 or fewer. The pass line and a 95% confidence interval are pre-registered. A borderline result is reported with its interval, not rounded into a pass. FU's map dates this test to 31 December 2029 (CoCivium, 2026c, marker M4).
- *Test.* As stated, with the sample drawn by a third party.

**H5: exit is real [HYP].** Ten volunteers each move their memory and work to a different operator in under one hour, with no loss found in an audit.
- *Falsifier.* Any volunteer loses data or needs the original operator's help. Dated 31 December 2028 (CoCivium, 2026c, marker M2).
- *Test.* As stated, with the audit done by someone outside CoCivium.

### 4.1 Two pilot tests, 30 December 2026

The protocol and code were published before the run. Both tests used the public FU kernel, invented facts and stand-in models. The same AI session wrote and ran them, so they are not independent (full tables, code and limits: [evidence/wp06](evidence/wp06/RESULTS.md)).

**H2 failed for this version of FU.** Twenty facts were learned, then removed from the memory files. They no longer appeared in the memory files, in search results or in the prompt. All twenty were still in the chat log and in the version history, and restoring that history brought them back. Plain, versioned files make memory easy to correct and hard to forget: the feature that lets a person see what changed also keeps what they removed. A prototype that cleans the chat log and replaces the history left nothing to find, but it erases all history, not one fact. Later the same day a proper tool was built: it removes one fact from the files and from every past version and keeps the rest. On the same 20 facts it left nothing to find in FU's own memory folder. It does not reach backups, a chat app's own database, or the same fact in other words, so H2 is not yet met in full.

**H3 held, with a condition.** An auditor caught 100 of 100 altered logs, with no false alarms in 50, when the end of the log was recorded outside. With links alone, it caught none of 50 alterations by an attacker who also rewrote the later links. When the newest 25 of 200 receipts had not yet been recorded outside, it missed 8 of 50. Receipts are protected only up to the last outside record. FU does not yet make one.

The tests also found a fault: two threads writing at once could break an honest chain, which would then look tampered with. It is fixed, with a test.

## 5. After the last bubble

[INT] The Club of Rome abstract places these commitments inside a larger forecast. It expects that an AI-led market bubble may break, and that a successor "Civ2+" will run on federated intelligence and commons (Ballard, 2026). *CoTheoryAll* restates that forecast with dated falsifiers (CoCivium, 2026a, ch. 20). This paper does not depend on it. Correctable memory and receipts are worth testing whether or not any bubble breaks. If the forecast fails, the design commitments stand or fall on H1 to H5 alone.

[INT] Two of the steward's own public posts describe moving his work out of rented AI services into durable storage, verified by hashes (rick Ballard, RickPublic, 6 Oct 2026, in two posts). Both label their claims as self-reported and not validated. They are cited here as motivation, not as evidence.

## 6. Prior work

**Data sovereignty.** [EST] Hummel and colleagues show that "data sovereignty" is used in several senses, including the control of states over data and the control of persons over their own data (Hummel et al., 2021). Indigenous data sovereignty adds the collective rights of peoples over data about them. The CARE Principles for Indigenous Data Governance set out collective benefit, authority to control, responsibility and ethics (Carroll et al., 2020). [INT] The Club of Rome abstract frames data sovereignty as a collective right as well as a personal one. Person-owned files serve the personal meaning directly. The collective meaning needs more: shared governance of pooled data. This paper does not supply it.

**The GDPR.** [EST] Beyond Articles 15 to 20, Article 22 limits decisions based solely on automated processing (European Union, 2016). [INT] The GDPR binds controllers. A person running a local tool purely for themselves falls largely outside it (Article 2(2)(c)). Plain-file memory therefore moves rectification from a legal claim into a practical act. That may strengthen the right, or it may move responsibility onto people least able to carry it.

**AI regulation.** [EST] The EU AI Act requires high-risk AI systems to allow automatic recording of events over their lifetime (European Union, 2024, Article 12). [INT] Those logs serve providers and regulators. CoCivium's receipts are written first for the person affected. The two could share a format.

**Local-first software.** [EST] Kleppmann and colleagues set out seven ideals for software in which the user's own device holds the primary copy of their data, including longevity, privacy and "you retain ultimate ownership and control" (Kleppmann et al., 2019). Solid proposes personal data stores separated from the apps that use them (Sambra et al., 2016). [INT] Person-owned AI memory is an application of these ideals to a new kind of data. The debt is direct. What is new is applying them to what an assistant infers about a person, not only to what the person writes.

**Provenance standards.** [EST] The W3C PROV data model describes provenance in terms of entities, activities and agents (Moreau and Missier, 2013). C2PA's Content Credentials attach signed manifests of assertions to media files (C2PA, 2025). in-toto records signed attestations for each step of a software supply chain (Torres-Arias et al., 2019). [INT] An AI-action receipt maps naturally onto PROV: the action is an activity, which used memory entities, generated an output entity, and was associated with a model agent and a human approver. CoCivium should adopt PROV and C2PA vocabularies rather than invent its own. That is a recommendation from this review, and the work has not been done.

**Assumption registers.** [EST] RAND's assumption-based planning asks planners to list load-bearing assumptions and the signposts that would show them failing (Dewar, 2002). Pre-registration does similar work for scientific hypotheses (Nosek et al., 2018). Model cards document a model's intended use and limits (Mitchell et al., 2019). [INT] The forkable ledger combines these. Its specific addition is the right of anyone to fork the premises and run a rival version.

**Forgetting in AI memory: the closest work, found late.** An earlier draft missed it [EST]. Xie and colleagues (2026) built a benchmark for whether AI memory systems forget when asked. They tested six systems, and report that almost no request passed from end to end. *MemCut* (2026) reports that much of a "deleted" secret can still be recovered. A survey of agent memory security (2026) asks for deletion that is verifiable across raw logs, summaries and indexes. A second survey (2026) names the very conflict this paper runs into: a log that cannot be altered makes a true forget request hard to honour. MacPaw's *Portable Memory* (July 2026) proposes a file format in which deletion can be verified.

*Search note: one general web search and the abstract or project page of each item below, 30 December 2026. The full papers have not been read. Some terms and numbers may need correcting once they are.*

So our finding that FU kept 20 of 20 "forgotten" facts in its logs and history is **not a discovery**. It is one more small example of a problem others have measured properly, on a home-made system, published by the people who built it.

**Originality claim [INT].** Smaller than before. As FU's own map says, every ingredient exists in open source (CoCivium, 2026c). What may be left is the combination under one rule set, with the affected person as the first reader of every record, and the assumptions ledger that anyone can fork. **The sensible next step is to test FU on the published benchmark, and not on questions we wrote ourselves.**

## 7. Limitations

- The evidence presented is a handful of checks on a small prototype, run by its own builders.
- **One outside re-run, 31 December 2026.** A model from a different developer ran the same published code on another machine and got the same results in every field. That shows the test can be repeated. It is not a blind, independent experiment.
- **The same review then attacked the tools, and won.** (1) The auditor proves only that the record *up to the anchor* is unchanged. It accepts a false entry added after the anchor, an old anchor with a rolled-back log, and a swapped anchor. (2) The forget tool emptied a whole settings file to remove one entry, and could stop half-way if the history held a certain kind of tag. The forget tool was mended the same day, with tests for both. The auditor was then rewritten by the reviewer to answer in words and not with one yes: how many lines are covered by the anchor, how many are not, and whether the anchor is missing, old or changed. We ran its 24 tests and the full pilot again here, with the same published results. One limit stands: if somebody swaps both the record *and* the anchor, no such tool can tell. The anchor must live somewhere else.
- Plain files on a personal device can be stolen or lost. Encryption and backup are needed and are not yet specified.
- Correctable retrieval memory does not touch model weights.
- Receipts are not yet anchored or signed, so they do not yet resist a dishonest operator. Chaining alone does not stop a rollback, a fork of the chain, or an attacker who rewrites the whole chain. That needs external anchors, authenticated writers, a single elected writer (or transactional storage) and tested backup and restore.
- **A warning from our own build.** On 27 December 2026, a case-only variable-name clash in FU's overnight script meant drafts were scored and logged but never saved. The log looked healthy, and only the missing files gave it away. A receipt that records a score without the hash of the thing scored is not a receipt. FU now writes the artefact's hash into every log row, and a lint gate blocks the run if the bug class returns.
- A receipt for every action may produce more records than anyone reads. Usability is untested.
- People with little time, skill or access may be burdened by ownership. CoCivium's design aims at the poorest user (CoCivium, 2026c), but that aim is untested.
- The author's posts cited in section 5 are self-reported and unvalidated.

## What remains

*Added 31 December 2026. A paper that knows its own gaps is easier to help. This one is a working draft: the argument and the tests are here, and the results are not, except where the text says so.*

1. Build a 'forget' that works in FU, and rerun the test that failed.
2. Have somebody outside the project keep a copy of the log's fingerprints, so that a rewrite can be caught.
3. Read in full the 2026 work on portable agent memory, and cut whatever it already covers.

*Smallest honest next result:* one stranger repeats both pilot tests from the published files.

**Want to take one of these?** [Open an issue](https://github.com/CoCivium/CoCivium/issues/new). You would be credited, and you may disagree in print.

## References

- Ballard, r. (2026). After the last bubble: planning the passage to Civ2+. Abstract submitted to the Club of Rome. CoCivium.
- rick Ballard, RickPublic, 22 Jun 2026. The GluKeys of CoCivium. rickpublic.substack.com/p/the-glukeys-of-cocivium
- rick Ballard, RickPublic, 6 Oct 2026. I fired my AI providers tonight. Here is the receipt. rickpublic.substack.com/p/i-fired-my-ai-providers-tonight-here
- rick Ballard, RickPublic, 6 Oct 2026. Keep calm and carry on (but this time with receipts). rickpublic.substack.com/p/keep-calm-and-carry-on-but-this-time
- Bourtoule, L. et al. (2021). Machine unlearning. *Proceedings of the 42nd IEEE Symposium on Security and Privacy*, 141–159.
- C2PA (2025). *C2PA Technical Specification*, version 2.2. Coalition for Content Provenance and Authenticity.
- Carroll, S. R. et al. (2020). The CARE Principles for Indigenous Data Governance. *Data Science Journal*, 19(1), 43.
- CoCivium (2026a). *CoTheoryAll*, living edition 5. github.com/CoCivium
- CoCivium (2026b). *Cognocarta Consenti*, edition 0.7 (charter text 0.3). github.com/CoCivium
- CoCivium (2026c). FU capability categories R0, 25 Dec 2026. github.com/CoCivium
- Crosby, S. A. and Wallach, D. S. (2009). Efficient data structures for tamper-evident logging. *Proceedings of the 18th USENIX Security Symposium*, 317–334.
- Dewar, J. A. (2002). *Assumption-Based Planning: A Tool for Reducing Avoidable Surprises*. Cambridge: Cambridge University Press.
- European Union (2016). Regulation (EU) 2016/679 (General Data Protection Regulation). *Official Journal* L 119, 4 May 2016.
- European Union (2024). Regulation (EU) 2024/1689 (Artificial Intelligence Act). *Official Journal* L, 12 July 2024.
- Haber, S. and Stornetta, W. S. (1991). How to time-stamp a digital document. *Journal of Cryptology*, 3(2), 99–111.
- Hummel, P., Braun, M., Tretter, M. and Dabrock, P. (2021). Data sovereignty: a review. *Big Data & Society*, 8(1).
- Kleppmann, M., Wiggins, A., van Hardenberg, P. and McGranaghan, M. (2019). Local-first software: you own your data, in spite of the cloud. *Proceedings of Onward! 2019*, ACM, 154–178.
- Laurie, B., Langley, A. and Kasper, E. (2013). Certificate Transparency. RFC 6962, IETF.
- Mitchell, M. et al. (2019). Model cards for model reporting. *Proceedings of FAT\* 2019*, ACM, 220–229.
- MacPaw Research: Kryvoblotskyi, S., Stulova, N. and Hamolia, V. (2026). Memory belongs to the user: Portable Memory. 6 July 2026. research.macpaw.com/publications/portable-memory
- *MemCut: every secret leaves a trail in the long-term memory of LLM agents* (2026). arXiv:2610.21405.
- *A survey on the security of long-term memory in LLM agents: toward mnemonic sovereignty* (2026). arXiv:2604.16548.
- *Always-on agents: a survey of persistent memory, state, and governance in LLM agents* (2026). arXiv:2606.30306.
- Xie, B. and others (2026). Can agents forget when asked? A benchmark for memory unlearning in LLM agents. arXiv:2610.18052.
- Moreau, L. and Missier, P. (eds) (2013). PROV-DM: The PROV Data Model. W3C Recommendation, 30 April 2013.
- noyb (2024). ChatGPT provides false information about people, and OpenAI can't correct it. Press release and complaint, April 2024.
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C. and Mellor, D. T. (2018). The preregistration revolution. *Proceedings of the National Academy of Sciences*, 115(11), 2600–2606.
- Packer, C. et al. (2023). MemGPT: towards LLMs as operating systems. arXiv:2310.08560.
- Sambra, A. V. et al. (2016). Solid: a platform for decentralized social applications based on linked data. Technical report, MIT CSAIL and Qatar Computing Research Institute.
- Torres-Arias, S., Afzali, H., Kuppusamy, T. K., Curtmola, R. and Cappos, J. (2019). in-toto: providing farm-to-table guarantees for bits and bytes. *Proceedings of the 28th USENIX Security Symposium*, 1393–1410.

---

## Self-review

Cold review, 26 Dec 2026, for anything misleading, overclaimed, wrongly cited or disrespectful to any faith.

- Fixed (major): the data sovereignty paragraph credited Hummel et al. (2021) with the Indigenous sense; that sense now rests on Carroll et al. (2020).
- Fixed: the GDPR household exemption is now cited (Article 2(2)(c)); the noyb complaint is dated only to the month the sources confirm.
- Checked: FU evidence is reported as the builders' own checks, not independent results; receipts are stated to be unanchored and unsigned; the bubble forecast is kept separate from the design claims.
- 30 Dec 2026: outside references checked ([record](evidence/REFERENCE_CHECK_20261230.md)). Torres-Arias pages confirmed; Crosby and Wallach page range still open. H3 was narrowed after the pilot to alterations made before the latest anchor; the wording tested was the original.

Self-review: majors 0
