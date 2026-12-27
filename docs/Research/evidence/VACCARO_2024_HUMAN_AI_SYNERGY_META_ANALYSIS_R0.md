# Evidence note R0: Vaccaro, Almaatouq and Malone (2024)

**Source inspected:** Open-access Nature Human Behaviour article (2024), DOI https://doi.org/10.1038/s41562-024-02024-1 and https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/ . **Evidence class:** Published systematic review and meta-analysis, not a CoCivium evaluation. Main article inspected 2026-12-08; supplementary files not independently audited.

## Scope and baseline

Preregistered review of **106 experiments and 370 effect sizes**, from studies published January 2020 through June 2023. Inclusion required **human-only**, **AI-only** and **human–AI combination** conditions.

The authors distinguish:
- **Human augmentation:** combination versus human alone.
- **Human–AI synergy:** combination versus **the better of** human alone and AI alone. These are different tests. An augmentation gain is not proof of synergy.

## Published results (reported by authors)

| Comparison | Pooled effect, Hedges' g | 95% confidence interval | Interpretation |
| --- | --- | --- | --- |
| Combination vs best standalone performer (synergy) | **−0.23** | **−0.39 to −0.07** | On average, combined performance was worse than best standalone baseline |
| Combination vs human alone (augmentation) | **+0.64** | **+0.53 to +0.74** | On average, combined performance improved relative to humans alone |

Task type mattered: **decision tasks** were associated with synergy losses; **content creation tasks** with comparatively greater gains. When AI alone outperformed human alone, the combination often lost performance; when humans outperformed AI, combinations tended to gain.

About **85%** of the analyzed effect sizes concerned decision tasks and **10%** creation tasks. More than **95%** of sampled systems left the final decision to a human after AI input. Only **three** experiments examined predetermined delegation of distinct subtasks; their synergy estimate was not statistically significant. Therefore this paper **does not establish** that explicit subtask delegation or CoCivium-style parallel orchestration is beneficial.

The authors note possible publication bias, especially for human augmentation estimates, and substantial heterogeneity in experimental designs. Their analysis predates much of the current frontier-model landscape.

## Proposed CoCivium benchmark consequences (our hypotheses, not the authors' findings)

1. Always run at least **human-only**, **AI-only**, **human + one AI**, and **multiagent human–AI** conditions. Report both augmentation and best-standalone synergy.
2. Stratify by task type: decision, creative production, research synthesis, interruption recovery and consent management. Avoid averaging away adverse decision outcomes.
3. Measure verified task quality, catastrophic-error rate, active human minutes, inference cost, and delayed unaided understanding. Define composite criteria in advance.
4. Predeclare agent roles, source independence, elected actuator and recovery gates. Record duplicate proposals, contradictory results, and whether additional agents actually reduced human work.
5. Test **delegated subtasks** rather than merely presenting multiple full answers for human adjudication; treat the expected benefit as an unproven hypothesis.
6. Include publication and selection bias checks, uncertainty intervals and failure cases. No cherry-picking a single attractive performance number.

## Evidence boundary

No CoCivium experiment has been conducted here. This meta-analysis cannot establish that CoAll, CoEx, CoWalkAway or CoEvoAll+ outperforms any baseline. Supplementary statistical files and individual study-level replications remain unchecked. No external affiliation, independent review, ethics approval, merge, runtime or public product deployment.
