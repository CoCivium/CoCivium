# From Serial Science to CoScience

## Fan-out, fan-in inquiry as a complement to one-variable-at-a-time practice, and how to test when it wins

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

Much scientific practice is serial: one hypothesis, one analysis path, one variable changed at a time, one paper read line by line. This paper asks whether that habit owes something to serial media, and whether a parallel style of inquiry that fans out across many hypotheses, analyses, models and teams, then fans back in through a disciplined, pre-stated aggregation, could do better on some problems now that AIs make the fan-out cheap. Much of this style already exists under other names: factorial design, ensemble methods, many-analysts studies, multiverse analysis, platform trials. The paper gathers these as one pattern, called CoScience, and gives serial control its due: fanning out without a disciplined fan-in is a known route to false findings. It states hypotheses with falsifiers, and reports, as self-report only, rick Ballard's experience of thinking in many parallel "channels" alongside AIs, and proposes how such claims could be measured. No data have been collected. In plain words, it would be wrong if trying many paths at once gave answers no more accurate than following one path with care.

---

## 1. The claim

**H0, the media origin of serial practice [INT].** Reading in lines, writing in sequence and arguing step by step have shaped how science is done. WP02 argues that flat, sequential, symbolic media influenced which mathematics humans found (rick Ballard, 2026). This paper applies the same reading to method. Scholars have long argued that print and literacy changed thought and scholarship (Ong, 1982; Eisenstein, 1979), and others have shown how contested and uneven those changes were (Johns, 1998). H0 is a reading, not a result, and nothing below depends on it.

**The working claim [HYP, tested by H1 to H3].** Whatever its origin, serial practice is a choice, not a law of method. A parallel style that fans out and fans back in could beat it on some classes of problem and lose on others. The question is which.

## 2. Two styles, defined

**Serial practice.** One question, one design, one analysis, then the next. Its clearest form is one-factor-at-a-time (OFAT) experimentation: hold everything fixed, vary one factor, observe, repeat.

**CoScience** (CoCivium's name, offered for convenience; nothing below depends on it) has three parts.

1. **Fan out.** Generate many candidate hypotheses, designs, analysis paths, models or teams, and run them in parallel. Make them as independent as possible: different methods, data handling, model families and people.
2. **Fan in.** Combine the results by a rule stated *before* the results are seen: an ensemble average, a specification curve, a pre-registered adjudication, or an explicit report of the spread.
3. **Receipt.** Record every branch, including the ones that failed, so others can audit the fan-in.

CoCivium's term **echo** names the main hazard: agreement that comes from a shared hidden source rather than independent checking (CoCivium, 2026). Near-copies do not make a fan-out.

## 3. What is already known

### 3.1 The case against one factor at a time [EST]

Fisher wrote in 1926 that the common advice to "ask Nature few questions, or, ideally, one question, at a time" was "wholly mistaken", and that Nature "will best respond to a logical and carefully thought out questionnaire" (Fisher, 1926). Factorial designs vary several factors at once. They estimate each effect with the same runs and reveal interactions that OFAT cannot see (Fisher, 1935; Box et al., 2005). Czitrom (1999) worked through engineering examples in which designed experiments needed fewer runs than OFAT, gave more precise estimates and found interactions that OFAT missed.

Medicine uses the same logic. ISIS-2 randomised 17,187 patients with suspected heart attack in a two-by-two factorial design, testing streptokinase and aspirin in one trial; each reduced vascular deaths, and the combination did better than either alone (ISIS-2 Collaborative Group, 1988). Platform trials test several treatments under one master protocol, adding and dropping arms as evidence accrues (Woodcock and LaVange, 2017).

### 3.2 Ensembles [EST]

In machine learning, combining many models often predicts better than the best single model, provided their errors are not too correlated (Dietterich, 2000; Breiman, 1996). Weather services run ensembles of forecasts from perturbed starting conditions to estimate uncertainty as well as the most likely outcome (Leutbecher and Palmer, 2008).

### 3.3 Many analysts, many paths [EST]

When 29 teams analysed the same data on whether football referees give more red cards to dark-skinned players, their estimated odds ratios ranged from 0.89 to 2.93; 20 teams found a significant positive effect and 9 did not (Silberzahn et al., 2018). When 70 teams analysed one brain-imaging dataset, their conclusions on the same hypotheses varied substantially (Botvinik-Nezer et al., 2020). In a study of 73 teams testing one social-science hypothesis on the same data, the analytic decisions the organisers coded left most of the variation in results unexplained (Breznau et al., 2022).

Multiverse analysis makes the same point inside one study: run the analysis under every reasonable combination of data-processing choices and report the whole set (Steegen et al., 2016). Specification curve analysis does the same for model specifications (Simonsohn et al., 2020).

These studies show that a single analysis path hides real uncertainty, and that fanning out reveals it.

### 3.4 Teams [EST]

Teams increasingly dominate the production of knowledge, and team-authored papers are more highly cited on average (Wuchty et al., 2007). But large teams tend to develop existing ideas, while small teams more often disrupt them (Wu et al., 2019).

### 3.5 Machines that fan out [EST]

A mobile robot chemist ran 688 experiments over eight days in a ten-variable search for better photocatalysts and found mixtures about six times more active than the initial formulations (Burger et al., 2020). Multi-agent AI systems now generate and rank hypotheses (Gottweis et al., 2025) or attempt whole research cycles (Lu et al., 2024); these are early systems whose output still needs expert validation.

## 4. Why serial control exists [EST]

Serial practice exists for good reasons.

- **Causal attribution.** Changing one thing makes it clear what caused a difference. When factors do not interact and runs are cheap, OFAT is simple and often adequate.
- **Forking paths.** Trying many analyses and reporting the one that "works" inflates false positives. Simmons et al. (2011) showed that undisclosed flexibility in data collection and analysis can make almost any result significant. Gelman and Loken (2014) showed that the problem arises even without deliberate searching, whenever the analysis depends on the data. These mechanisms are among the explanations offered for the replication crisis. In a large replication project, about a third to under half of 100 psychology findings replicated, depending on the criterion (Open Science Collaboration, 2015).

The lesson is sharp. **Fan-out without a disciplined fan-in is a recipe for false findings.** Many-analysts and multiverse methods work because they *report the whole fan*. Cheap AI fan-out makes the forking-paths problem worse unless the fan-in is fixed in advance.

- **Correlated machines.** Language models often share mistakes: on one benchmark, when two models both erred, they agreed on the same wrong answer about 60% of the time (Kim et al., 2025). A fan-out across models from one lineage may be echo.
- **Diversity is not magic.** A well-known model suggested that diverse groups of problem solvers can outperform groups of the best individuals (Hong and Page, 2004); a mathematical critique argued that the result does not support that broad reading (Thompson, 2014). Claims that parallel diversity always helps should be treated with the same care.

## 5. Hypotheses

**H1, fan-out with fixed fan-in beats a single path on hard inference [HYP].** For published empirical claims whose replication outcomes are known, an AI-orchestrated fan-out (many analysis paths across models from at least three developers, combined by a pre-registered rule) predicts the replication outcome better than a single, competent analysis path.
*Falsifier:* across at least 100 such claims, the fan-out's accuracy (measured by Brier score) is not better than the single path's by a pre-registered margin.
*Test:* use claims from completed large replication projects; run both procedures blind to outcomes; publish all branches.
*Contamination guard:* completed replication outcomes may already be in the models' training data, so blinding the prompt is not enough. The main test therefore uses (a) claims whose replications are prospectively registered and finish after the models' training cut-offs, and (b) synthetic control claims with known answers. Published outcomes are used only as a secondary arm, with an overlap audit. Both procedures get matched compute, cost and latency budgets, and model lineage is recorded. The fan-in rule (for example, lowest score, a calibrated vote, or vote-with-abstain) is fixed in advance and compared on paired uncertainty. Interaction strata are declared in advance, so a lucky subgroup is not reported as the finding.

**H2, independence, not number, drives the gain [HYP].** A fan-out across model families gives more accurate fan-in than a fan-out of the same size within one family.
*Falsifier:* no difference in accuracy, or the within-family fan-out does better.
*Test:* nested within H1, varying only the source of the branches.

**H3, the boundary [HYP].** Serial practice matches CoScience at lower cost when factors do not interact and analytic choices are few; CoScience wins only when interactions or analytic choices are many.
*Falsifier:* CoScience shows a pre-registered advantage on problems coded in advance as low-interaction, few-choice; or no advantage on problems coded as high-interaction, many-choice.
*Test:* a benchmark of simulated optimisation and inference problems with known structure, coded before any run.

## 6. The steward's "channels": a self-report, and how to measure it

rick Ballard describes his experience of thinking in many parallel "channels" alongside AIs. This is a **self-report** and is offered here as a source of hypotheses, **not as evidence**. People often cannot report the causes and processes of their own thought accurately (Nisbett and Wilson, 1977).

The cognitive literature gives grounds for doubt about parallel thinking in the narrow sense. When people try to do two demanding tasks at once, performance on at least one usually suffers, which suggests a central bottleneck (Pashler, 1994). A small minority, about 2.5% of one sample, showed no measurable cost when driving while doing a demanding memory and maths task (Watson and Strayer, 2010). Heavy media multitaskers performed worse on task-switching measures in one influential study (Ophir et al., 2009), though later findings have been mixed (Uncapher and Wagner, 2018).

The most likely reading of the self-report is therefore that the parallelism lives in the *coupled system*, not in the head [INT]. The person switches quickly between channels while the AIs keep each one moving, much as a ship's navigation team computes what no single member holds (Hutchins, 1995). That reading is testable.

**How to measure it.**

1. **Logs.** Count how many distinct lines of work a person advances in a fixed period, using timestamped logs of AI sessions and outputs, and how quickly they switch.
2. **Quality per channel.** Blind raters score outputs from parallel and from matched serial periods of the same person's work.
3. **Experience sampling.** Prompt the person at random moments to report what was in mind just before the prompt (Hurlburt and Schwitzgebel, 2007); compare the number of channels reported with the number active in the logs.
4. **Dual-task probes.** Measure the switching cost with and without AI partners keeping context alive.

**H4, the system, not the head [HYP].** In a person who reports parallel channels, the number of channels sustained with AI partners exceeds the number sustained without them, while the dual-task cost in the person alone stays within normal ranges.
*Falsifier:* the number of channels sustained does not differ with and without AI partners, or the person shows an unusually low dual-task cost, which would point to an individual capacity instead.
*Test:* a single-case design with repeated alternating phases, then replicated with volunteers who make similar reports. If rick Ballard is the first participant, the analysis team must have no stake in the result.

## 7. Prior work

Section 3 is the prior work, and it is strong. Design of experiments already settled the case against OFAT for interacting factors; CoScience inherits it whole. Ensemble research already showed that combining models works when errors are not too correlated; H2 tests that condition for AI fan-outs. The many-analysts and multiverse studies are the nearest prior work: CoScience adds little to their method, and proposes AI-orchestrated fan-outs as a cheap way to apply it routinely. H1 asks whether doing so improves accuracy, not only transparency. Metascience (section 4) supplies the reasons for discipline at the fan-in.

**What this paper adds.** It names one pattern across these literatures (fan out with independence, fan in by a fixed rule, keep receipts), applies it to AI-cheap inquiry, states the boundary where serial practice should win, and offers a way to test a common self-report about parallel thinking with AIs.

## 8. Limitations

- **No evidence is presented.** All four hypotheses are untested.
- **H0 is interpretive.** The media origin of serial practice cannot be tested well, and nothing else depends on it.
- **Replication outcomes are noisy targets.** H1 uses them because they are the best available ground truth, not a perfect one.
- **Cost.** Fan-outs use more compute and energy than single paths.
- **Self-report.** Section 6 rests on one account. A single person's report identifies a question; it is not evidence of capacity. It motivates H4 only.
- **Our own fan-out is not yet independent.** CoCivium's overnight lane (worker and grader from different model families, the lower of two grades kept, a known-bad calibration sample) is a small working instance of this design. Its grades are not evidence for H1 or H2 until they are checked against held-out tasks the worker has never seen, owned by someone other than the builder.
- **Author proximity.** The proposer is a possible first participant in H4.

## What remains

*Added 31 December 2026. A paper that knows its own gaps is easier to help. This one is a working draft: the argument and the tests are here, and the results are not, except where the text says so.*

1. Add the result of the small panel test in [WP21](short/WP21_three-minds-or-one.md). It is a first, tiny look at H2, and **it went against H2**: a mixed panel lost to its best member asked three times, though its mistakes were more varied.
2. Run H1 on a set of claims whose replication results are already public.
3. Report the electricity used by both ways, not only the accuracy.

*Smallest honest next result:* thirty published claims, one path against a fan-out, with the rule for combining fixed in advance.

**Want to take one of these?** [Open an issue](https://github.com/CoCivium/CoCivium/issues/new). You would be credited, and you may disagree in print.

## References

- Botvinik-Nezer, R., et al. (2020). Variability in the analysis of a single neuroimaging dataset by many teams. *Nature*, 582, 84–88.
- Box, G. E. P., Hunter, J. S., and Hunter, W. G. (2005). *Statistics for Experimenters: Design, Innovation, and Discovery* (2nd ed.). Wiley.
- Breiman, L. (1996). Bagging predictors. *Machine Learning*, 24(2), 123–140.
- Breznau, N., Rinke, E. M., Wuttke, A., et al. (2022). Observing many researchers using the same data and hypothesis reveals a hidden universe of uncertainty. *Proceedings of the National Academy of Sciences*, 119(44), e2203150119.
- Burger, B., et al. (2020). A mobile robotic chemist. *Nature*, 583, 237–241.
- CoCivium (2026). CoTerm Atlas R1, entry "Echo". github.com/CoCivium.
- Czitrom, V. (1999). One-factor-at-a-time versus designed experiments. *The American Statistician*, 53(2), 126–131.
- Dietterich, T. G. (2000). Ensemble methods in machine learning. In *Multiple Classifier Systems*, LNCS 1857, 1–15. Springer.
- Eisenstein, E. L. (1979). *The Printing Press as an Agent of Change*. Cambridge University Press.
- Fisher, R. A. (1926). The arrangement of field experiments. *Journal of the Ministry of Agriculture of Great Britain*, 33, 503–513.
- Fisher, R. A. (1935). *The Design of Experiments*. Oliver and Boyd.
- Gelman, A., and Loken, E. (2014). The statistical crisis in science. *American Scientist*, 102(6), 460–465.
- Gottweis, J., et al. (2025). Towards an AI co-scientist. arXiv:2502.18864.
- Hong, L., and Page, S. E. (2004). Groups of diverse problem solvers can outperform groups of high-ability problem solvers. *Proceedings of the National Academy of Sciences*, 101(46), 16385–16389.
- Hurlburt, R. T., and Schwitzgebel, E. (2007). *Describing Inner Experience? Proponent Meets Skeptic*. MIT Press.
- Hutchins, E. (1995). *Cognition in the Wild*. MIT Press.
- ISIS-2 Collaborative Group (1988). Randomised trial of intravenous streptokinase, oral aspirin, both, or neither among 17,187 cases of suspected acute myocardial infarction: ISIS-2. *The Lancet*, 332(8607), 349–360.
- Johns, A. (1998). *The Nature of the Book: Print and Knowledge in the Making*. University of Chicago Press.
- Kim, E. M., Garg, A., Peng, K., and Garg, N. (2025). Correlated errors in large language models. *Proceedings of ICML 2025*, PMLR 267.
- Leutbecher, M., and Palmer, T. N. (2008). Ensemble forecasting. *Journal of Computational Physics*, 227(7), 3515–3539.
- Lu, C., Lu, C., Lange, R. T., Foerster, J., Clune, J., and Ha, D. (2024). The AI Scientist: towards fully automated open-ended scientific discovery. arXiv:2408.06292.
- Nisbett, R. E., and Wilson, T. D. (1977). Telling more than we can know: verbal reports on mental processes. *Psychological Review*, 84(3), 231–259.
- Ong, W. J. (1982). *Orality and Literacy: The Technologizing of the Word*. Methuen.
- Open Science Collaboration (2015). Estimating the reproducibility of psychological science. *Science*, 349(6251), aac4716.
- Ophir, E., Nass, C., and Wagner, A. D. (2009). Cognitive control in media multitaskers. *Proceedings of the National Academy of Sciences*, 106(37), 15583–15587.
- Pashler, H. (1994). Dual-task interference in simple tasks: data and theory. *Psychological Bulletin*, 116(2), 220–244.
- rick Ballard (2026). Rendered mathematics. CoCivium white paper WP02, draft 0.1.
- Silberzahn, R., et al. (2018). Many analysts, one data set: making transparent how variations in analytic choices affect results. *Advances in Methods and Practices in Psychological Science*, 1(3), 337–356.
- Simmons, J. P., Nelson, L. D., and Simonsohn, U. (2011). False-positive psychology: undisclosed flexibility in data collection and analysis allows presenting anything as significant. *Psychological Science*, 22(11), 1359–1366.
- Simonsohn, U., Simmons, J. P., and Nelson, L. D. (2020). Specification curve analysis. *Nature Human Behaviour*, 4(11), 1208–1214.
- Steegen, S., Tuerlinckx, F., Gelman, A., and Vanpaemel, W. (2016). Increasing transparency through a multiverse analysis. *Perspectives on Psychological Science*, 11(5), 702–712.
- Thompson, A. (2014). Does diversity trump ability? An example of the misuse of mathematics in the social sciences. *Notices of the American Mathematical Society*, 61(9), 1024–1030.
- Uncapher, M. R., and Wagner, A. D. (2018). Minds and brains of media multitaskers: current findings and future directions. *Proceedings of the National Academy of Sciences*, 115(40), 9889–9896.
- Watson, J. M., and Strayer, D. L. (2010). Supertaskers: profiles in extraordinary multitasking ability. *Psychonomic Bulletin & Review*, 17(4), 479–485.
- Woodcock, J., and LaVange, L. M. (2017). Master protocols to study multiple therapies, multiple diseases, or both. *New England Journal of Medicine*, 377(1), 62–70.
- Wu, L., Wang, D., and Evans, J. A. (2019). Large teams develop and small teams disrupt science and technology. *Nature*, 566, 378–382.
- Wuchty, S., Jones, B. F., and Uzzi, B. (2007). The increasing dominance of teams in production of knowledge. *Science*, 316(5827), 1036–1039.

## Appendix Z: Beyond flat-pack

This paper argues against serial habits in a serial form. WP02 names the properties of that form (flat, sequential, symbolic) and proposes testing whether richer renderings change what people can do (rick Ballard, 2026). The suggestions below are [SPEC] unless marked.

**What the flat form loses here.** A fan-out is a shape: one question splits into branches that run side by side, then converge or fail to. Section 3.3 gives 29 teams' estimates as a range in a sentence, hiding the spread, clusters and outliers that are the point.

**What a CoRelagram would show.** Each branch of a fan-out as its own staff line, starting from a shared question. Branches that reach the fan-in end with a double bar; branches abandoned on purpose end with a snap, kept visible rather than deleted. Echo would be visible too: branches drawn from one source would share a colour, so a reader could see when apparent agreement came from one lineage.

**What an interactive model would show.** A live multiverse: the reader toggles each analytic choice and watches the estimate move. The H1 benchmark could be released this way, each branch with its receipt.

**What CoPriMath notation would add.** The pattern, stated compactly with equality avoided:

```text
⊂ CoScience := fan_out(independent) ⊗ fan_in(rule_fixed_before_results) ⊗ receipts(all_branches)
⊂ agreement(branches) ∧ shared_source ⇒ echo, ¬confirmation
```

**What sound would add.** Parallel lines are what polyphony is made of. Each branch could be rendered as a voice; agreement would sound as consonance, spread as dissonance, and a branch that drifts would be heard leaving the chord. Whether listeners follow several voices more readily than readers follow several columns is itself testable.

**A test [HYP].** Present the same many-analysts result as a sentence, as an interactive specification curve or as a sonification, then ask readers to estimate the spread and spot the outliers. *Falsifier:* neither richer surface improves accuracy over the sentence by a pre-registered margin.

Self-review: majors 0
