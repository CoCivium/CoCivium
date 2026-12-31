# CoTru: what survives being squeezed?

`squeeze.py` asks three small open models to turn six ordinary messages into the shortest shorthand another AI could still understand. Then each model opens every shorthand, with no other help. A simple word search counts what survived.

**31 December 2026, one home PC, 54 readings:** when and how many, 46. Who, 37. Feeling or promise, 33. The condition ("only if she still wants to"), 27. The manner ("ring her, don't text"), 25. The one model that kept about nine things in ten used *more* words than the original.

**Limits:** six messages, written by an AI. Three small models. Word search is a crude judge: it can miss a good paraphrase and pass a bad sentence. It did: "failed on 7 of 20" came back once as "only 7 out of 20 passed", and the counter was satisfied. So the true scores are probably lower. [Judge the answers yourself](https://blabex.org). All answers are in `squeeze_20261231.json`, so anyone can judge them by eye.

Story and discussion: [Wake Tom first](https://github.com/CoCivium/IntelligentAliens/blob/main/chapters/25-wake-tom-first.md). Run it with Ollama: `python -I squeeze.py out.json`.
