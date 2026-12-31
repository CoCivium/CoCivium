# Rendered Mathematics

## How the media of writing may have bounded the mathematics humans could find, and CoPriMath as a search for non-flat primitives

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

Mathematics grew up on clay, papyrus, quill and paper, and later on screens. These media are flat, sequential and symbolic. This paper argues that they have shaped which mathematics, and so which science, humans could find. It does not claim that mathematics is arbitrary. It claims that the order and reach of discovery have tracked what could be written down cheaply. It reviews historical cases where a change of rendering changed what could be done, and recent machine-learning results where models trained on raw data found structure in their own representations. So far, each such structure either reduces to known mathematics or remains unexplained. The paper presents CoPriMath, CoCivium's relations-first notation, as a search for "non-flat primitives". It gives an operational definition and three hypotheses, each with a falsifier and a test. In plain words, it would be wrong if new ways of writing mathematics were not followed by new kinds of result, or if a richer way of drawing it helped nobody solve new problems.

---

## 1. The claim

A mathematician thinks with a medium in hand. For most of history that medium has been a flat surface, marked in sequence, with discrete symbols. Call these three properties **flat**, **sequential** and **symbolic**.

**H1, medium-bounding [HYP].** *The media used to render mathematics have bounded which mathematics humans found, and when. Mathematics that compresses well into flat, sequential, symbolic marks was found earlier and developed further. Mathematics that needs many dimensions, continuity or simultaneity at once was found later, or by detours.*

The claim is about discovery, not truth. A theorem proved on paper is not less true for being proved on paper. The claim is that the medium acts like a streetlight: we searched where it lit the ground.

The idea comes from rick Ballard's notes of 26 December 2026, which ask whether observers with other media, such as synthetic minds working in very high-dimensional representations, "might find other primitives" (CoCivium, 2026c). This paper tries to make that question testable.

## 2. Cases where a change of rendering changed the mathematics [EST]

The following cases are well documented. Whether they support H1 is an interpretation, discussed in section 3.

**Positional numerals.** Leonardo of Pisa's *Liber Abaci* (1202) brought Hindu–Arabic positional numerals to a wide European readership. Over the following centuries, written algorithms replaced reckoning on a counting board (Cajori, 1928–29). Positional notation lets the page do work that counting boards left to the hands.

**Symbolic algebra.** Before Viète and Descartes, algebra was written in words and abbreviations. Letters for unknowns and given quantities, and exponents as raised numerals, compressed problems that had filled paragraphs into lines (Cajori, 1928–29). Whitehead (1911) put the effect well: a good notation relieves the brain of unnecessary work and sets it free for harder problems.

**Calculus notation.** Newton and Leibniz developed the calculus independently. Leibniz's *dx* and ∫ notation spread on the Continent. In Britain, Newton's dot notation stayed standard for much of the eighteenth century. In 1812 Babbage, Herschel and Peacock formed the Analytical Society, in part to bring Continental notation and methods to Cambridge (Cajori, 1928–29). How much of Britain's slower progress in analysis was due to notation, rather than institutions and national loyalty, is debated.

**The lettered diagram.** Netz (1999) argued that Greek deductive mathematics was shaped by two tools: the diagram labelled with letters, and a small, formulaic technical vocabulary. On his account, the form of Greek proof is partly a product of how it was rendered.

**Diagrams in physics.** Feynman diagrams spread after 1949 as a way to organise calculations in quantum electrodynamics. Kaiser (2005) traced how they travelled through training and changed what physicists could calculate in practice.

**Two-dimensional algebra.** Ordinary algebra is written as one-dimensional strings. Penrose's graphical notation and later "string diagrams" draw certain algebraic structures in the plane. Joyal and Street (1991) proved such planar diagrams a sound calculus for monoidal categories. Coecke and Kissinger (2017) rebuilt much of quantum theory in this graphical language, where many derivations become short picture-rewrites.

**Computation.** Lorenz (1963) noticed sensitive dependence on initial conditions in the output of a numerical weather model. Fractal geometry reached a wide audience through computer graphics (Mandelbrot, 1982). The four colour theorem was proved in 1976 with a computer checking cases no human could (Appel and Haken, 1977). In each, a new medium changed what was found.

**Perception of notation.** Notation is not read as pure abstract symbols. Landy and Goldstone (2007) found that physical spacing in equations affected people's judgements about operator precedence. When spacing conflicted with the rules, accuracy fell. Reasoning with symbols, on this evidence, is partly visual.

**Material devices.** Overmann (2023) traces how tallies, tokens, fingers and other material devices took part in the emergence of number concepts. This builds on material engagement theory, which treats things as part of thinking (Malafouris, 2013).

## 3. What the cases show, and what they do not [INT]

The cases show that rendering changes the cost of doing mathematics. They do not show that it bounds the *range* of mathematics. Three readings fit them.

- **Weak reading.** Media change speed and convenience. Given enough time, the same mathematics would be found in any medium.
- **Middle reading.** Media change the order of discovery. Because later work builds on earlier work, order shapes what exists at any date, and so which science could use it.
- **Strong reading.** Some mathematics cannot be found at all by minds limited to flat, sequential, symbolic media, however much time they have.

The middle reading is plausible and testable. The strong reading is [SPEC]: we cannot list mathematics we have not found. H1 commits to the middle reading.

The steward's image of an observer working in thousands of dimensions at once, seeing primitives we cannot, is [SPEC] and stays an image here.

## 4. Wigner's puzzle, reconsidered [INT]

Wigner (1960) called the usefulness of mathematics in physics "unreasonable" and a gift "we neither understand nor deserve". Hamming (1980) offered partial explanations. Among them: we see what we look for, and we select the kinds of mathematics we use.

H1 adds a specific selection effect. If our media favoured mathematics that compresses into flat symbol strings, and physics was written in that mathematics, the fit between them is partly built in. We may have found the laws our notation could state briefly, and called the brevity elegance. This does not dissolve Wigner's puzzle: prediction of new phenomena, such as the positron from Dirac's equation, is not explained by selection after the fact. It narrows the puzzle.

## 5. Learned representations as observers in other media

Machine-learning systems trained on raw data form internal representations that are high-dimensional, continuous and processed in parallel. They are the nearest thing we have to observers in a non-flat medium. What have they found? [EST for each result.]

- **Reduction to known mathematics.** A small transformer trained on modular addition learned to compute it using discrete Fourier transforms and trigonometric identities (Nanda et al., 2023). The structure was found without notation, and it was known mathematics.
- **Rediscovery.** Symbolic regression guided by neural networks recovered all 100 equations in a test set drawn from the *Feynman Lectures on Physics* (Udrescu and Tegmark, 2020). The targets were known forms.
- **Guided intuition.** Machine learning helped mathematicians spot a new relation between algebraic and geometric invariants of knots and support a conjecture in representation theory (Davies et al., 2021). The results were then proved by humans, in standard mathematics.
- **New constructions in new renderings.** FunSearch found new large cap sets, written as computer programs rather than formulas (Romera-Paredes et al., 2024). AlphaTensor found matrix multiplication algorithms that beat the best known for some sizes, including 4×4 matrices in arithmetic modulo 2 with 47 multiplications (Fawzi et al., 2022). These are new results, stated in standard terms.
- **Unexplained variables.** Chen et al. (2022) trained a system on video of physical systems and asked it how many state variables each needed. For a double pendulum it estimated 4.7, close to the known 4. Two of its variables loosely matched the arms' angles; the other two, the team reported, "remain a mystery". Lipson remarked that some phenomena may seem complex because we use "the wrong set of variables" (Columbia Engineering, 2022).
- **Convergence.** Huh et al. (2024) argue that representations learned by different models, on different data and modalities, are converging toward a shared statistical model of reality. If so, the medium of the learner matters less than H1 suggests.

So far, then, the record is mixed. Learned representations reduce to known mathematics, rediscover it, or produce results that humans then state in it. The one suggestive case (Chen et al.) is unexplained, not shown to be better.

## 6. CoPriMath: a search for non-flat primitives

**What CoPriMath is now [EST, as a description of CoCivium's materials].** CoPriMath is CoCivium's relational notation. Its plain twin is "a maths of relations that rarely says 'equals'". It writes relations before things, and it uses equality only inside a stated closed system (CoCivium, 2026a, ch. 22 and app. E; CoCivium, 2026d). It borrows openly from relation algebra, category theory, braid groups and type theory. Today it is a house style and a notation. It is not a foundation, and it has no machine-checked results.

**The larger ambition [HYP, with its own trial].** rick Ballard proposes CoPriMath as a relations-first re-founding of mathematics. CoTheoryAll puts that ambition on trial with four tests: translation of an accepted foundation in a proof assistant, consistency, fruitfulness, and adoption as weak evidence. Its dated forecast fails if no machine-checked encoding recovering Peano arithmetic is published by the end of 2031 (CoCivium, 2026a, app. E). Precedents show such re-foundings can be done: Lawvere's arrows-first theory of sets (1964) and univalent foundations (Univalent Foundations Program, 2013).

**The proposal here [INT].** This paper reframes CoPriMath less as a finished notation and more as a *search programme*. Its target is the non-flat primitive.

**Definition.** A structure counts as a **non-flat primitive** if it meets three conditions.

1. **Recurrence without echo.** It appears in the learned representations of at least three models that differ in architecture, developer and training data. The independence matters. Models from shared sources make correlated errors (Kim et al., 2025), so agreement among them may be echo, not confluence.
2. **No short flat description.** Its shortest description in a fixed standard formal language, found by a pre-registered search (symbolic regression and program synthesis with stated budgets), exceeds a pre-set length.
3. **Gain.** Adding it to the best standard-notation model improves compression or prediction on held-out scientific data by a pre-registered margin.

Condition 2 alone would admit noise; condition 3 alone, known mathematics in disguise. Together they define something worth finding.

## 7. Hypotheses and tests

**H1, medium-bounding, historical test [HYP].**
*Test:* Pre-register a list of media transitions with dates: positional numerals in Europe, print, symbolic algebra, Leibnizian calculus notation, interactive computer graphics. Historians who do not know the hypothesis code a standard chronology of major advances. Compare the rate of advances that *depend on* the new rendering, in the 40 years after each transition, with matched earlier windows.
*Falsifier:* rendering-dependent advances do not rise after transitions more than other advances do, at the 5% level.
*Known confound:* transitions travel with economic and institutional change; comparing rendering-dependent with other advances in the same windows reduces this.

**H2, non-flat primitives exist and can be found [HYP].**
*Test:* Train at least three architecturally distinct models on the same raw observational data (video of physical systems, as in Chen et al., 2022), with no symbolic labels. Extract latent variables; test cross-model alignment, description length and predictive gain on held-out systems.
*Falsifier:* every recurring structure found reduces to known mathematics with no gain in compression or prediction (the falsifier in rick Ballard's seed note; CoCivium, 2026c).
*Dates:* register by the end of 2027; report by the end of 2029. If not run by the end of 2031, the hypothesis lapses and counts for nothing.

**H3, rendering changes human reach [HYP].**
*Test:* Randomise adult learners with matched prior training to learn one topic (for example, the symmetry groups of four-dimensional polytopes) through either a textbook treatment or an interactive rendering they can rotate and slice. Assess both groups on the same symbolic post-test and on novel problems.
*Falsifier:* the rendering group performs no better on novel problems than the textbook group, at the 5% level, with a pre-registered smallest effect of interest.
This tests the cognitive half of H1. Landy and Goldstone (2007) make a positive result plausible, not assured.

If H2 fails and H3 succeeds, the medium shapes human discovery but machines find nothing new: the middle reading of H1 is favoured over the strong one. If H2 succeeds, the strong reading gains its first evidence.

## 8. Prior work

**Embodied mathematics.** Lakoff and Núñez (2000) argue that mathematics comes from the body through conceptual metaphor: arithmetic as collecting objects, numbers as points on a path. This paper agrees that the source of mathematics shapes its content, but locates part of the bound in the *rendering medium*, which can change, not only in the body, which changes slowly. So it predicts that changing the medium changes the reach, as H1 and H3 test. The book has drawn critical responses from mathematicians and mathematics educators (for example, Schiralli and Sinclair, 2003); the present argument does not depend on its details.

**The history of notation.** Cajori (1928–29) remains the standard catalogue. Iverson (1980) argued, from the design of programming languages, that notation is a tool of thought, not a record of it. Netz (1999) made the strongest case that a rendering practice shaped a whole mathematical culture. Rotman (1987) traced how the sign for zero reshaped mathematical writing. This paper extends these arguments from particular notations to general properties of the medium.

**Wigner and his respondents.** Wigner (1960) posed the puzzle. Hamming (1980) offered selection effects. Section 4 offers a specific, testable selection effect.

**Mathematical practice.** Thurston (1994) argued that mathematical understanding lives in many modes (language, vision, motion sense, logic, intuition) and that written proofs carry only part of it. That is close to the present view.

**Learned representations.** Section 5 engages the strongest results. The Platonic representation hypothesis (Huh et al., 2024) is the most serious rival to H2: if representations converge whatever the learner, the medium may matter little. H2 is designed so that this rival can win.

**What this paper adds.** It names the three properties of the medium (flat, sequential, symbolic) and separates three readings of the claim. It defines a non-flat primitive operationally, with an echo safeguard. And it states three tests, one historical, one computational and one experimental, that could each fail.

## 9. Limitations

- **No new evidence.** The paper re-reads published cases and proposes tests. It reports no data.
- **Confounding.** Media transitions coincide with changes in wealth, institutions and population. Section 7 reduces this. It does not remove it.
- **Medium versus mind.** "Flat and sequential" may describe the limits of human working memory as much as the page. If so, changing the medium will help less than H1 implies.
- **Survivorship.** Media that were tried and gave nothing may be missing from the historical record.
- **Definitions.** "Major advance" and "rendering-dependent" require judgement, so the tests depend on pre-registered coding rules and coder agreement.
- **CoPriMath's status.** It is a notation today. Calling it a search programme is a proposal. Nothing here shows it can find what it seeks.

## What remains

*Added 31 December 2026. A paper that knows its own gaps is easier to help. This one is a working draft: the argument and the tests are here, and the results are not, except where the text says so.*

1. Have a historian of mathematics choose the list of advances for H1. The list must not be ours, or we will choose the ones that fit.
2. Name the strongest rival plainly: the limit may be human memory and not the page. Say which observation would tell the two apart.
3. Keep CoPriMath out of any headline until H2 has one example that an outside mathematician accepts.

*Smallest honest next result:* two people independently sort fifty dated advances as needing a new medium or not, and we publish how far they agree.

**Want to take one of these?** [Open an issue](https://github.com/CoCivium/CoCivium/issues/new). You would be credited, and you may disagree in print.

## References

- Appel, K., and Haken, W. (1977). Every planar map is four colorable. Part I: Discharging. *Illinois Journal of Mathematics*, 21(3), 429–490.
- Cajori, F. (1928–29). *A History of Mathematical Notations*, 2 vols. Open Court.
- Chen, B., et al. (2022). Automated discovery of fundamental variables hidden in experimental data. *Nature Computational Science*, 2, 433–442.
- CoCivium (2026a). *CoTheoryAll*, edition 4 working draft, December 2026 (ch. 22; app. E, "CoPriMath on trial"). github.com/CoCivium.
- CoCivium (2026c). CoSeeds: shells, rendered maths, merged faiths, civilisations. Steward's working notes, 26 December 2026 (unpublished).
- CoCivium (2026d). CoTerm Atlas R1, entry "CoPriMath". github.com/CoCivium.
- Coecke, B., and Kissinger, A. (2017). *Picturing Quantum Processes*. Cambridge University Press.
- Columbia Engineering (2022). Columbia engineering roboticists discover alternative physics. News release, July 2022. https://www.engineering.columbia.edu/news/lipson-chen-ai-alternative-physics
- Davies, A., et al. (2021). Advancing mathematics by guiding human intuition with AI. *Nature*, 600, 70–74.
- Fawzi, A., et al. (2022). Discovering faster matrix multiplication algorithms with reinforcement learning. *Nature*, 610, 47–53.
- Hamming, R. W. (1980). The unreasonable effectiveness of mathematics. *American Mathematical Monthly*, 87(2), 81–90.
- Huh, M., Cheung, B., Wang, T., and Isola, P. (2024). Position: the Platonic representation hypothesis. *Proceedings of ICML 2024*, PMLR 235.
- Iverson, K. E. (1980). Notation as a tool of thought. *Communications of the ACM*, 23(8), 444–465.
- Joyal, A., and Street, R. (1991). The geometry of tensor calculus, I. *Advances in Mathematics*, 88(1), 55–112.
- Kaiser, D. (2005). *Drawing Theories Apart: The Dispersion of Feynman Diagrams in Postwar Physics*. University of Chicago Press.
- Kim, E. M., Garg, A., Peng, K., and Garg, N. (2025). Correlated errors in large language models. *Proceedings of ICML 2025*, PMLR 267.
- Lakoff, G., and Núñez, R. E. (2000). *Where Mathematics Comes From: How the Embodied Mind Brings Mathematics into Being*. Basic Books.
- Landy, D., and Goldstone, R. L. (2007). How abstract is symbolic thought? *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 33(4), 720–733.
- Lawvere, F. W. (1964). An elementary theory of the category of sets. *Proceedings of the National Academy of Sciences*, 52(6), 1506–1511.
- Lorenz, E. N. (1963). Deterministic nonperiodic flow. *Journal of the Atmospheric Sciences*, 20(2), 130–141.
- Malafouris, L. (2013). *How Things Shape the Mind: A Theory of Material Engagement*. MIT Press.
- Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*. W. H. Freeman.
- Nanda, N., Chan, L., Lieberum, T., Smith, J., and Steinhardt, J. (2023). Progress measures for grokking via mechanistic interpretability. *International Conference on Learning Representations (ICLR 2023)*.
- Netz, R. (1999). *The Shaping of Deduction in Greek Mathematics: A Study in Cognitive History*. Cambridge University Press.
- Overmann, K. A. (2023). *The Materiality of Numbers: Emergence and Elaboration from Prehistory to Present*. Cambridge University Press.
- Romera-Paredes, B., et al. (2024). Mathematical discoveries from program search with large language models. *Nature*, 625, 468–475.
- Rotman, B. (1987). *Signifying Nothing: The Semiotics of Zero*. Macmillan.
- Schiralli, M., and Sinclair, N. (2003). A constructive response to "Where mathematics comes from". *Educational Studies in Mathematics*, 52(1), 79–91.
- Thurston, W. P. (1994). On proof and progress in mathematics. *Bulletin of the American Mathematical Society*, 30(2), 161–177.
- Udrescu, S.-M., and Tegmark, M. (2020). AI Feynman: a physics-inspired method for symbolic regression. *Science Advances*, 6(16), eaay2631.
- Univalent Foundations Program (2013). *Homotopy Type Theory: Univalent Foundations of Mathematics*. Institute for Advanced Study.
- Whitehead, A. N. (1911). *An Introduction to Mathematics*. Williams and Norgate.
- Wigner, E. P. (1960). The unreasonable effectiveness of mathematics in the natural sciences. *Communications on Pure and Applied Mathematics*, 13(1), 1–14.

Self-review: majors 0
