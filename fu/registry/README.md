# Which model for which job (registry, version 0)

*31 December 2026. Counted from FU's own ledger on one home PC, about 9,700 jobs since 30 December. No paid model answered any of them. Our tests, our PC, small numbers: a reason to choose, not a league table.*

| Job, with a known right answer | Qwen3 14B | Phi-4 14B | Gemma 3 12B |
|---|---|---|---|
| Catch a planted mistake | 96 of 104 | **101 of 104** | 54 of 56 |
| Let an honest claim pass | **32 of 35** | 27 of 35 | 6 of 35 |
| Find the *worst* of four passages (guessing gives 8) | **21 of 32** | 11 of 32 | not tested |
| Weigh a request against possible harm, with our page | **8 of 8** | 5 of 8 | 6 of 8 |
| Licence, as shown by the model file | Apache 2.0 | MIT | Gemma terms (has conditions of use) |

**How we use them**

- **Qwen3** reads first. It is the best all-rounder here.
- **Phi-4** is the second pair of eyes. It misses least.
- **Gemma 3** catches nearly everything, by suspecting nearly everybody. It called 29 of 35 honest claims doubtful. It is useful for asking awkward questions, and must never judge alone.

**What the table cannot tell you:** how they do on long jobs, on facts, in other languages, or on anything we did not test. The mistakes were planted by us, and planted mistakes are easier than real ones.

**Rule:** a model gets a job here only after passing that *kind* of job. When a new one arrives, it sits the same tests, and takes the place of an old one only if it does better. Numbers in [models.json](models.json). Rebuild from a ledger with `python build.py <ledger.jsonl>`.
