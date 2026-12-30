# WP08 scored by three open models

*30 December 2026. Each model read the paper and scored it on its own six questions (0, 1 or 2 each; 12 is the most). Two runs each, on rick's PC, with no sight of each other's answers. The earlier review and its score were removed from what they read.*

**We caught ourselves coaching.** Every white paper told reviewers that scoring "low on criterion 3 and high on criterion 2 has read it correctly". So we ran a second round without that line, and removed it from all eleven papers.

| Model, run | 1 Original | 2 Falsifiable | 3 Evidence | 4 Labels | 5 Useful | 6 Credit | Total |
|---|---|---|---|---|---|---|---|
| **With the coaching line** | | | | | | | |
| phi4 14b, 1 | 1 | 2 | 0 | 1 | 1 | 2 | 7 |
| phi4 14b, 2 | 1 | 2 | 0 | 1 | 2 | 2 | 8 |
| gemma3 12b, 1 | 1 | 2 | 0 | 1 | 1 | 2 | 7 |
| gemma3 12b, 2 | 1 | 2 | 0 | 1 | 1 | 2 | 7 |
| qwen3 30b, 1 | 1 | 2 | 0 | 1 | 1 | 2 | 7 |
| qwen3 30b, 2 | 0 | 2 | 0 | 1 | 1 | 2 | 6 |
| **Without it** | | | | | | | |
| phi4 14b, 1 | 1 | 1 | 0 | 2 | 1 | 2 | 7 |
| phi4 14b, 2 | 1 | 1 | 0 | 2 | 1 | 2 | 7 |
| gemma3 12b, 1 | 1 | 1 | 0 | 1 | 1 | 2 | 6 |
| gemma3 12b, 2 (*) | 1 | 2 | 0 | 1 | 1 | 2 | 7 |
| qwen3 30b, 1 | 0 | 2 | 0 | 1 | 1 | 2 | 6 |
| qwen3 30b, 2 | 1 | 2 | 0 | 1 | 1 | 2 | 7 |

(*) This answer was badly formed; the scores were read from its text by hand.

ChatGPT scored an earlier version, R1, at 6 of 12 on 29 December.

## What we take from it

1. **Would you send this to a colleague? Eleven of twelve said no.** Mostly because it has no results.
2. **Originality was the most frequent complaint.** The models could not find one plain sentence saying what is new. That was fair. The paper now has one, at the start of section 6.
3. **The coaching line may have mattered.** Criterion 2 scored 2 in all six coached runs and in three of six uncoached ones. Six runs are too few to be sure.
4. **Agreement here is weak evidence.** Kim et al. (2025) found that models often make the same mistakes, even across different makers. These three may share a blind spot. No human expert has scored the paper.

Reviewers with no results in front of them are right to score criterion 3 at zero. Only running the trial changes that.

**Raw answers** are held on rick's PC. SHA-256: coached `49386f24cc6687ef7bee2e9e4473726489587def30dce31e053f6d97ba6c66c2`, uncoached `6418aec74009df2cf0bd6afeefffa1cc8daf6a800bc38313dac60119ee8d9345`.
