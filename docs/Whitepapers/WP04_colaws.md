# CoLaws: Working Rules That Know They Are Local

## Five candidate rules for an age of new minds, applied to themselves and compared with Asimov's laws and their successors

rick Ballard, CoSteward the least, CoCivium (github.com/CoCivium). Draft 0.1, 26 Dec 2026.

---

**Contribution statement.** The ideas, research direction and core hypotheses come from rick Ballard's 26.5 years of R&D. This draft was written by Claude (Anthropic) for his revision, drawing on CoCivium's public materials. Credit stays open to all contributors, past and future. rick Ballard directs this work, reads and edits it, often after a draft is public, and answers for it (his statement, 31 December 2026). [Nobody types alone any more](../Credits/WHO_MADE_THIS_R0.md).

---

## How to assess this paper

This framework is offered beside, not in place of, any university's or journal's criteria. It is open: anyone may use it, adapt it or reject it. It asks six questions. A reviewer may score each 0 (absent), 1 (partial) or 2 (met), with one sentence of reasons. The scores are for discussion, not a pass mark.

1. **Originality relative to the named prior work.** Does the paper name the strongest existing work on its question and say plainly what it adds? A new name for an old idea earns nothing.
2. **Falsifiability.** Does every hypothesis state what observation would count against it, and how someone could make that observation?
3. **Evidence actually presented.** What evidence does the paper itself contain, as distinct from evidence it proposes to gather? A study design is not a result.
4. **Honest labelling.** Is each claim labelled by status ([EST] established in the cited literature, [HYP] a hypothesis with a stated falsifier and test, [INT] an interpretation or way of reading, [SPEC] speculation with no test yet), and does each label match the support given?
5. **Usefulness to others.** Could another researcher use a method, distinction, test or design from this paper without adopting its vocabulary?
6. **Contribution transparency in AI-assisted work.** Does the paper say who or what contributed the ideas, the drafting, the sources and the checking? Can a reader tell where the human contribution lies?

This paper sets out a research programme. It does not report results.

---

## Abstract

Rules for intelligent machines have usually been written as laws: universal, imposed and permanent, as in Asimov's Three Laws and their successors. This paper presents five CoLaws: working rules that state where they hold, how they could fail and when they expire. They are Somerville's ("Fit is a hint, not a proof"), Martineau's ("Every norm dies"), Poincaré's ("Theories fall; structure stays"), Uexküll's ("New minds, bigger maps") and Margulis's candidate ("All things co-evolve; some loops close"). For each, the paper gives prior work, counter-evidence and a testable form with a falsifier. It applies the five to themselves, admits that three share one root, and compares them with robot laws and AI principles. CoLaws do not replace ethics. They are rules about how to hold rules. Each has its own way to fail; Somerville's, for example, would be wrong if claims backed by several independent lines survived no better than claims backed by one.

---

## 1. Why not "laws"

The word "law" promises that a rule holds everywhere, is imposed from above, and lasts. Physics earns the word within stated domains; social science uses it loosely. Goodhart's law, in Strathern's (1997) phrasing, says that when a measure becomes a target it ceases to be a good measure: a reliable tendency, not a law of nature. Box (1976) reminded statisticians that since all models are wrong, the scientist cannot obtain a "correct" one. Cartwright (1983) argued that even fundamental laws of physics hold only under idealised conditions.

CoCivium takes the hint and coins a word. A **CoLaw** is "a working rule that knows it is local, testable and temporary" (CoCivium, 2026a, ch. 19; CoCivium, 2026d). It is **scoped** (it says where it holds), **testable** (it names a way to prove it wrong, and a date), **mortal** (it expects to die, and if it is good, to leave its structure behind), **consented to** rather than imposed, and **shared** between humans and synthetic minds.

The word is a choice, not a finding [INT], following rick Ballard's reading that no rail holds everywhere, even in a closed system. Each CoLaw is named for a figure whose work it reflects, usually one less recognised than their contribution; that too is a choice [INT].

## 2. The five

### 2.1 Somerville's CoLaw of Confluence

> When separate lines of work keep fitting together, treat it as a sign worth testing, never as proof. **"Fit is a hint, not a proof."**

**Namesake [EST].** Mary Somerville's *On the Connexion of the Physical Sciences* (1834) showed how the sciences of her day fit together. A review of it, attributed to William Whewell, first printed the word "scientist"; Whewell (1840) later named the "consilience of inductions". He is remembered for the words; she much less.

**Its shadow** is echo: agreement from one hidden source. When two large language models both erred on one benchmark, they gave the same wrong answer about 60% of the time (Kim et al., 2025).

**Testable form [HYP].** Claims supported by several independent lines survive longer than claims supported by one strong line.
*Test:* at least 200 pre-registered nineteenth- and twentieth-century claims, coded for lines of support before their fate is looked up.
*Falsifier:* multi-line claims show no higher survival rate at the 5% level (CoCivium, 2026a, ch. 8).

### 2.2 Martineau's CoLaw of Dying Norms

> Every norm, in a specific form, has a finite life. **"Every norm dies."**

**Namesake [EST].** Harriet Martineau's *How to Observe Morals and Manners* (1838) set out methods for observing what a society takes for granted. She is often remembered mainly as Comte's translator.

**The strong form is [SPEC]:** "eventually" cannot be refuted.

**Prior work [EST].** A committed minority of about 25% could overturn a group's established naming convention in an online experiment (Centola et al., 2018). Finnemore and Sikkink (1998) described a norm life cycle of emergence, cascade and internalisation. Collective attention, a related clock, is speeding up: hashtags stayed in Twitter's global top fifty for about 17.5 hours on average in 2013 and 11.9 hours in 2016 (Lorenz-Spreen et al., 2019).

**Strongest counter-evidence [EST].** Brown (1991) lists features found in every known society, including incest avoidance. These look like norms that never died. One reading treats them as needs that particular norms serve: rules about which cousins may marry change; avoidance of close inbreeding does not. But redescribing every survivor as a need would make the CoLaw unfalsifiable, so definitions are fixed before looking.

**Testable form [HYP].** Norm lifetimes are shortening.
*Test (T15):* pre-register definitions of "norm" (a specific, dated rule recorded in sources such as etiquette manuals, legal codes or repeated surveys) and of its "death" (no longer endorsed by a majority, or no longer enforced). Sample at least 200 norms first recorded in 1850–1900 and 200 first recorded in 1950–2000, using survival analysis for norms still alive.
*Falsifier:* the later norms' median lifetime is not shorter at the 5% level. The design itself fails first if two independent coding teams agree on fewer than 80% of norm-versus-need classifications (CoCivium, 2026a, ch. 17).

### 2.3 Poincaré's CoLaw of Replacement

> Every theory will be replaced; the best leave their structure behind. **"Theories fall; structure stays."**

**Namesake [EST].** Poincaré (1902) argued that what survives a change of theory is the relations, not the objects. Worrall's (1989) structural realism develops this: when Fresnel's ether theory of light gave way to Maxwell's, the ether went and Fresnel's equations stayed.

**Counter-evidence [EST].** Laudan (1981) listed successful theories later rejected, grounding the "pessimistic meta-induction". Psillos (1999) doubted that structure and content separate cleanly. Stanford (2006) argued that scientists routinely fail to conceive the alternatives that later replace their theories.

**Testable form [HYP].**
*Test (T16):* a pre-registered list of at least 30 documented theory replacements in physics, chemistry and biology since 1800. Independent historians score whether each successor kept its predecessor's main relations as a limit, special case or approximation.
*Falsifier:* fewer than three-quarters did (CoCivium, 2026a, ch. 18).

### 2.4 Uexküll's CoLaw of Enlarging Maps

> Every new kind of mind enlarges the reality we can model, and changes the old map. **"New minds, bigger maps."**

**Namesake [EST].** Uexküll (1934) argued that each animal lives in its own *Umwelt*, carved out by its senses and needs. Nagel (1974) argued that one could know every physical fact about echolocation and still not know what it is like to be a bat.

**Prior work [EST].** Telescope and microscope are precedents, if instruments count as observers. Machine learning has added regularities no human had stated: AlphaFold's structure predictions (Jumper et al., 2021), and machine-guided conjectures in knot theory and representation theory later proved by humans (Davies et al., 2021).

**Strongest rival [EST].** A new kind of mind may *shrink* the map by crowding out human ways of seeing. Stories written with AI help were rated more creative individually but were more similar to each other (Doshi and Hauser, 2024).

**Testable form [HYP].**
*Test (T17):* on a pre-registered dataset with held-out data, compare analysts alone with the same analysts plus a machine-learning system built on a different principle, over one year.
*Falsifier:* the new observer yields no new validated regularity, or no prior category of the team's is revised (CoCivium, 2026a, ch. 19).

### 2.5 Margulis's CoLaw of CoEvolution (candidate)

> Things that persist together change each other, and some of those loops close, after which the partners are no longer separable. **"All things co-evolve; some loops close."**

**Namesake [EST].** Lynn Margulis (published as Sagan, 1967) argued that mitochondria and chloroplasts descend from engulfed free-living bacteria: widely dismissed, then confirmed by molecular evidence.

**The strong form is [SPEC]:** it cannot fail, since anything that touches changes. **The weak form is [EST]:** some loops close. Aphids depend on the bacterium *Buchnera* for essential amino acids; it cannot be cultured outside its host, and aphids cleared of it grow and reproduce poorly (Douglas, 1998).

**A narrow, dated test [HYP].** Does a coupling that has come to sustain itself stay that way without help? *Wolbachia* (strain wMel) was released into *Aedes aegypti* in Niterói, Brazil, to reduce dengue. In zones 1 to 4, where releases ended in 2019, monitoring in July to October 2023 found wMel in 97–100% of mosquitoes screened, and notified dengue incidence was about 89% below the 2007–2016 baseline (Anders et al., 2025). This is not closure, since the mosquito lives well without the bacterium.
*Prediction:* by the end of 2031, published surveillance of zones 1 to 4, from mosquitoes collected in 2029 or later, will report wMel in at least 80% of *Aedes aegypti* sampled, pooled across zones.
*Falsifier:* such surveillance, published by then, reports less than 80%. If nothing is published, the prediction lapses and counts for nothing.

It stays a candidate until someone states a measurable threshold separating couplings that fuse from those that drift (CoCivium, 2026a, ch. 19).

## 3. The CoLaws applied to themselves

A rule that exempts itself is not a rule, so the five are applied to the five [INT] (CoCivium, 2026a, ch. 19). Martineau's predicts that these CoLaws, in these forms, will die. Poincaré's predicts that, if good, their structure (scope, falsifier, date, lapse rule) will outlast their wording. Uexküll's predicts that the next kind of mind will redraw them. Margulis's says the CoLaws and their readers change each other. Somerville's asks whether those four agreements are independent, or one idea in four hats.

**Somerville's question, answered honestly [INT].** Partly one idea. Martineau's, Poincaré's and Uexküll's CoLaws all express fallibilism, aimed at norms, theories and maps in turn. Their agreement is partly echo. Somerville's (about evidence) and Margulis's (about coupling) stand on different ground. The claim that the five stand or fall independently has no test yet, so it is [SPEC].

**Self-reference without paradox [INT].** Self-applying rules can be paradoxical: Ross (1969) asked how a constitution's amendment clause can validly amend itself, and Suber (1990) explored the paradox at length. CoLaws avoid the worst of this because they are mainly empirical. Applied to themselves, they yield predictions, not contradictions.

**A self-test [HYP].**
*Prediction:* the rule set CoCivium uses at the end of 2036 will have changed the wording of at least three of the five CoLaws, and every CoLaw in it will still carry a scope, a falsifier and a date.
*Falsifier:* the wording is unchanged (Martineau's fails in its own case) or the structure is dropped (Poincaré's fails in its own case).
*Test:* an audit of CoCivium's public repository history by someone outside the project.

## 4. Comparison with Asimov's laws and their successors

Asimov's Three Laws, first stated together in "Runaround" (1942), forbid a robot to harm a human or let one come to harm, require obedience unless that conflicts with the First Law, and require self-protection unless that conflicts with either. A Zeroth Law, placing humanity above any individual, was stated outright in *Robots and Empire* (1985). Dilov (1974) added that a robot must establish its identity as a robot in all cases; Kesarovski (1983), that a robot must know it is a robot. Asimov's stories largely concern how the laws fail; Clarke (1993, 1994) analysed why they cannot be implemented as written.

Later proposals moved the addressee from the machine to people. Murphy and Woods (2009) wrote three laws of "responsible robotics" for those who deploy robots. The EPSRC Principles of Robotics (Boden et al., 2017) hold that humans, not robots, are responsible agents. The Asilomar AI Principles (Future of Life Institute, 2017) and the OECD AI Principles (OECD, 2019) set out broad commitments. Pasquale (2020) proposed "new laws of robotics", including that AI should not counterfeit humanity. Constitutional AI (Bai et al., 2022) uses a written list of principles to shape a model during training. CoCivium's earlier "AI CoSanity Laws" belong here too: capability is not permission, tool success is not world success, systems must tell kinds of time apart, and no model or log gets universal authority (rick Ballard, RickPublic, 2026-08-17).

| | Asimov (1942–85) | Successor principles (2009–2022) | CoLaws (2026) |
|---|---|---|---|
| Addressed to | the machine | designers, deployers, institutions; in Constitutional AI, the model in training | humans and synths alike |
| Form | imperative | imperative or aspirational | mainly descriptive; used as working rules |
| Scope | universal | usually universal within a sector | stated for each CoLaw |
| Falsifiable | no | rarely | yes, each with a test and a date |
| How they change | in fiction, by new laws added | revision through institutions | expected to die; structure meant to survive |
| Consent | none | through institutional processes | intended, not yet operational |

**What the comparison shows [INT].** Robot laws and AI principles are *normative*: they say what agents must or must not do. CoLaws are mostly *empirical*: they describe what tends to happen to evidence, norms, theories, maps and couplings. A CoLaw does not tell a robot not to harm anyone. What it offers the normative tradition is a form. Any principle, including the CoSanity Laws or a line in a model's constitution, can be written with a scope, a falsifier and a date. Asimov's stories show the cost of lacking it: laws stated as absolute fail by surprise.

## 5. Prior work

**Fallibilism.** Popper (1959) made falsifiability the mark of science. Lakatos (1970) showed how scientists protect a programme's core with auxiliary hypotheses, which is why each CoLaw separates a strong form ([SPEC]) from a testable form ([HYP]). Laudan (1981), Worrall (1989), Psillos (1999) and Stanford (2006) frame the debate Poincaré's CoLaw enters.

**Local laws.** Box (1976), Cartwright (1983) and Strathern (1997) treat general statements as useful and limited; CoLaws add dates and lapse rules.

**Robot laws and AI principles.** The strongest objection from this tradition is that society needs enforceable obligations, and CoLaws supply none. We accept that: CoLaws are a layer beneath obligations, about how to hold them.

**What this paper adds.** Five empirical meta-rules, each with a strong form labelled as speculation, a testable form with a falsifier, and its strongest counter-evidence; their application to themselves, with an admitted partial echo and a self-test; and their format, offered to the normative tradition.

## 6. Limitations

- **Little evidence is new.** The cited studies are other people's. No CoLaw test has been run.
- **Short forms mislead.** "Every norm dies" drops its scope, test and date. Quote the CoLaw, not just its handle.
- **Partial echo.** The five may be closer to three ideas.
- **Consent is aspirational.** No consent process exists yet.
- **Namesakes are interpretive.** Each fit is CoCivium's reading.
- **Proximity.** Proposed by the steward and drafted with AI help, the CoLaws need independent review before any is more than a candidate.

## What remains

*Added 31 December 2026. A paper that knows its own gaps is easier to help. This one is a working draft: the argument and the tests are here, and the results are not, except where the text says so.*

1. Give each of the five rules its expiry date in the text, since the paper says that every rule should have one.
2. Find out whether the five are really three, by asking three outsiders to sort them blind.
3. Drop any rule that nobody outside CoCivium would ever use.

*Smallest honest next result:* two outsiders sort forty norms as norm or need, and we publish how far they agree. Below 80%, that test is dead by its own rule.

**Want to take one of these?** [Open an issue](https://github.com/CoCivium/CoCivium/issues/new). You would be credited, and you may disagree in print.

## References

- Anders, K. L., et al. (2025). Long-term durability and public health impact of city-wide wMel *Wolbachia* mosquito releases in Niterói, Brazil, during a dengue epidemic surge. *Tropical Medicine and Infectious Disease*, 10(9), 237.
- Asimov, I. (1942). Runaround. *Astounding Science Fiction*, March 1942.
- Asimov, I. (1985). *Robots and Empire*. Doubleday.
- Bai, Y., et al. (2022). Constitutional AI: harmlessness from AI feedback. arXiv:2212.08073.
- Boden, M., Bryson, J., Caldwell, D., et al. (2017). Principles of robotics: regulating robots in the real world. *Connection Science*, 29(2), 124–129.
- Box, G. E. P. (1976). Science and statistics. *Journal of the American Statistical Association*, 71(356), 791–799.
- Brown, D. E. (1991). *Human Universals*. McGraw-Hill.
- Cartwright, N. (1983). *How the Laws of Physics Lie*. Oxford University Press.
- Centola, D., Becker, J., Brackbill, D., and Baronchelli, A. (2018). Experimental evidence for tipping points in social convention. *Science*, 360(6393), 1116–1119.
- Clarke, R. (1993, 1994). Asimov's laws of robotics: implications for information technology. *IEEE Computer*, 26(12), 53–61, and 27(1), 57–66.
- CoCivium (2026a). *CoTheoryAll*, edition 4 working draft, December 2026 (ch. 8, 17, 18, 19). github.com/CoCivium.
- CoCivium (2026d). CoTerm Atlas R1, entries "CoLaw" and "CoLaws". github.com/CoCivium.
- Davies, A., et al. (2021). Advancing mathematics by guiding human intuition with AI. *Nature*, 600, 70–74.
- Dilov, L. (1974). *Пътят на Икар* (*The Way of Icarus*). Novel, in Bulgarian.
- Doshi, A. R., and Hauser, O. P. (2024). Generative AI enhances individual creativity but reduces the collective diversity of novel content. *Science Advances*, 10(28), eadn5290.
- Douglas, A. E. (1998). Nutritional interactions in insect-microbial symbioses: aphids and their symbiotic bacteria *Buchnera*. *Annual Review of Entomology*, 43, 17–37.
- Finnemore, M., and Sikkink, K. (1998). International norm dynamics and political change. *International Organization*, 52(4), 887–917.
- Future of Life Institute (2017). Asilomar AI Principles.
- Jumper, J., et al. (2021). Highly accurate protein structure prediction with AlphaFold. *Nature*, 596, 583–589.
- Kesarovski, N. (1983). The fifth law of robotics. Short story, in Bulgarian.
- Kim, E. M., Garg, A., Peng, K., and Garg, N. (2025). Correlated errors in large language models. *Proceedings of ICML 2025*, PMLR 267.
- Lakatos, I. (1970). Falsification and the methodology of scientific research programmes. In I. Lakatos and A. Musgrave (eds), *Criticism and the Growth of Knowledge*, 91–196. Cambridge University Press.
- Laudan, L. (1981). A confutation of convergent realism. *Philosophy of Science*, 48(1), 19–49.
- Lorenz-Spreen, P., Mønsted, B. M., Hövel, P., and Lehmann, S. (2019). Accelerating dynamics of collective attention. *Nature Communications*, 10, 1759.
- Martineau, H. (1838). *How to Observe Morals and Manners*. Charles Knight.
- Murphy, R. R., and Woods, D. D. (2009). Beyond Asimov: the three laws of responsible robotics. *IEEE Intelligent Systems*, 24(4), July/August 2009.
- Nagel, T. (1974). What is it like to be a bat? *Philosophical Review*, 83(4), 435–450.
- OECD (2019). Recommendation of the Council on Artificial Intelligence. OECD/LEGAL/0449.
- Pasquale, F. (2020). *New Laws of Robotics: Defending Human Expertise in the Age of AI*. Belknap Press of Harvard University Press.
- Poincaré, H. (1902). *La Science et l'hypothèse*. Flammarion. English translation: *Science and Hypothesis* (1905).
- Popper, K. R. (1959). *The Logic of Scientific Discovery*. Hutchinson.
- Psillos, S. (1999). *Scientific Realism: How Science Tracks Truth*. Routledge.
- rick Ballard, RickPublic, 2026-08-17. The AI CoSanity Laws. https://rickpublic.substack.com/p/the-ai-cosanity-laws
- Ross, A. (1969). On self-reference and a puzzle in constitutional law. *Mind*, 78(309), 1–24.
- Sagan, L. (1967). On the origin of mitosing cells. *Journal of Theoretical Biology*, 14(3), 255–274.
- Somerville, M. (1834). *On the Connexion of the Physical Sciences*. John Murray.
- Stanford, P. K. (2006). *Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives*. Oxford University Press.
- Strathern, M. (1997). "Improving ratings": audit in the British university system. *European Review*, 5(3), 305–321.
- Suber, P. (1990). *The Paradox of Self-Amendment: A Study of Logic, Law, Omnipotence, and Change*. Peter Lang.
- Uexküll, J. von (1934). *Streifzüge durch die Umwelten von Tieren und Menschen*. Springer. English translation by J. D. O'Neil: *A Foray into the Worlds of Animals and Humans* (University of Minnesota Press, 2010).
- Whewell, W. (1840). *The Philosophy of the Inductive Sciences, Founded upon Their History*. John W. Parker.
- Worrall, J. (1989). Structural realism: the best of both worlds? *Dialectica*, 43(1–2), 99–124.

Self-review: majors 0
