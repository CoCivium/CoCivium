# Open-model jobs (R0): how FU and local open models can carry CoCivium work

> **Small minds, small jobs, all night long.**  
> *A CoCivium line, CoSHAT 2026-12-31*

*Why this exists: on 21 December 2026 Claude hit its weekly plan limit mid-work, and ChatGPT has usage caps too. Depending on paid services for core work is an existential risk for CoCivium. This note shows how local, open models (run through FU or Ollama on rick's own machines) can take on the jobs in docs/Books/HANDOFF_20261221.md, and where they need help.*

## Honest capability check

- Small local models (about 7 to 14 billion parameters, such as the qwen 9B now in CoChat) are good at **bounded, checkable tasks**: one chapter at a time, lists, consistency checks against a provided rule list, first-draft verses, translation drafts of short passages.
- They are weak at **whole-book judgement**: holding a novel's canon in mind, subtle continuity, pacing. They also over-claim ("VERIFIED", "PRESERVED") without evidence; every output must carry a checkable artefact.
- Larger open models (about 30 to 70 billion parameters, for example Qwen, Llama, Mistral or DeepSeek families, quantised) close much of the gap if the X2's memory allows. Benchmark on a real job before trusting them (FU root assumption A7).

## How to split a job so small models can do it

1. **Rules file first.** Give the model a short, explicit rules file (for Godspawn: the world rules and character list) instead of the whole book.
2. **One chunk per call.** One chapter, one hypothesis, one source. Never "the whole book".
3. **Narrow questions.** "List every place this chapter breaks a rule in RULES.md, quoting the line" beats "review this chapter".
4. **Structured output.** Ask for a table or JSON with a quote and location for every finding, so findings can be checked mechanically.
5. **Two different models.** Run the same chunk through two different open models; keep findings both raise, and mark one-model findings HELD (Somerville's Law: agreement between *independent* models is a signal; one model agreeing with itself is an echo).
6. **Receipts.** Save every input, prompt, model name and version, and output to git. No claim without the file.
7. **Human or frontier check at the edge.** Anything that goes to readers or stores still needs the independent check in CoQualityGates.

## The handoff jobs, sized for open models

| Job | Open-model share | Needs a stronger check for |
|---|---|---|
| Godspawn independent review | Build RULES.md from Parts I–II (one chapter per call, extract facts); then check each Part III–IV chapter against it | Ranking problems and the corrected plot outline |
| Kids' verses | Draft 3 to 5 candidate quatrains per hypothesis; count syllables and check rhymes mechanically | Choosing the best, and the six-reader safety check |
| Aliens Awake sources | Fetch each source and compare quoted wording line by line | Judging fairness of contested views |
| Translations | Draft per chapter; back-translate to English to catch meaning drift | Native-speaker feel; verses rewritten natively |
| CoLaws research | Collect candidate historical figures and sources per law | Choosing names and wording |

## Where to put results

Each job writes to its own folder under docs/Books/ with RECEIPT.json (model, version, prompt, input hashes, output hash, date). Claude, ChatGPT or a human picks up from the receipts.
