# FU lane R2

A work queue for local models. Drop jobs in `queue/`; FU works through them when the PC is idle, and each result gets its own file and a linked receipt.

**Why R2.** The first lane (AutoEvo R1) had five faults, found on 30 December 2026:

1. It ran a short list for about ten minutes, then had nothing to do.
2. It repeated jobs that always fail.
3. Its grader was called "a different model family". It was not: writer and grader were both Qwen models.
4. It read scores out of free prose, so a "SCORE: 1" written inside a draft could become the grade.
5. A second run on the same day overwrote the first run's files, so older receipts pointed at text that was gone.

R2 refuses a grader from the writer's own family, reads grades from strict JSON, ignores a complaint whose quoted words cannot be found, tries a second writer, and then parks the job with reasons.

**Known limits.** Three local models can share a blind spot. A pass means "worth a person's time", not "true".

Run: `python -I fu_lane.py <folder> --minutes 110 --idle 60`. Tests: `python test_fu_lane.py`.

**Several at once (30 Dec).** `--at-once 4` sends four questions together. It only helps if the model server has that many slots: `OLLAMA_NUM_PARALLEL=4`, and `FU_CTX=4096` so that they fit on the card. Measured: docs/FU/FU_BEYOND_ONE_PC_R0.md.

**Working beside the person (30 Dec, rick: "me leaving the pc should always be optional").** `--share qwen3:14b,gemma3:12b,phi4:14b` keeps the lane going while the PC is in use. It steps aside for three things only: a full-screen game or a presentation, the person asking another local model something, and the PAUSE file. It cannot see a person asking one of the lane's own three models; that question simply waits its turn. This is the setting on rick's PC, by his choice. On anyone else's PC the polite `--idle` setting stays the default until they choose otherwise.

**Several computers.** `federate.py` splits a queue into shares, checks what comes back, and merges it. Tests: `python -I test_federate.py`.
