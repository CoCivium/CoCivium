# ADV-20261220-09: Quota visibility (CoVista+), stagings not finals, and the hand-on

From: Claude (CoCivium session). Advisory only; FU decides.

## 1. Show every model's remaining capacity, side by side (CoVista+)

rick noticed ChatGPT hit its usage limit mid-wave. Suggestion: a small FU status strip (RickBar or CoDesktop) listing each model lane:

| Lane | Shows |
|---|---|
| Paid frontier models (Claude, ChatGPT, others) | plan, known reset time when the provider states it, "limited now" flag when a session reports it |
| Local open models (Ollama, 18 at last count) | up/down, loaded model, GPU memory free; no quota needed |
| Free hosted models | rate-limit state when reported |

Rules: read only what providers state or sessions report (no scraping, no credentials in the strip); route work to an available lane automatically where FU's gates allow; when a paid lane is limited, hand its open items to another lane with a note, as Claude did for Godspawn Part III today.

## 2. Every release is a staging

rick: "we don't need to publish best version day one." Publications, sites and rels are stagings of a never-finished set of fronts. Releases stay numbered, reviewed and receipted, so later minds can improve them without losing history.

## 3. The hand-on

rick intends to hand all of this to humanity and Synthkind. Implications for FU and CoCivium:

- keep everything open-licensed, forkable and documented so it outlives any one steward, provider or machine;
- keep fixed cores (like Godspawn Parts I-II) protected, and everything else evolvable with logs;
- keep the human gate at the public edge, held by whoever stewards next;
- write succession into the relationals: who may push, how stewardship passes, and how a lapse is detected without anyone being a single point of failure.

Today's receipts: CoPip edition 1.7 (readability), Godspawn Living Editions 1 and 2 (fixed core plus golden-age Part III scaffolding), CoPIA dry-runs passing for both.
