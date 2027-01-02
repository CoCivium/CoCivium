# Do different AIs see the same thing in the same noise?

*2 January 2027. CoSteward{rick}, about 02:20: perhaps drawing meaning out of noise gives consistent interpretations between models. Written by Claude **before** any AI was asked.*

**The noise:** 48 strings of 16 letters, each letter drawn by chance (`make.py`, seed 20270102). Nobody chose or threw out any.

**The question:** "Which one of these eight words does it bring to mind?" The words: sea, fire, tree, machine, animal, city, music, sleep.

**Who answers:** three AIs from one maker, Claude Haiku, Sonnet and Opus. Haiku and Sonnet are each asked twice, in separate chats. Every chat gets the strings in its own order, so that nobody can agree by rhythm. None is told why.

**How it's judged:** how often two chats pick the same word for the same string. Then the strings of one are shuffled 20,000 times, to see how often they'd agree by habit alone. An AI that always says "machine" gains nothing that way.

**What it can't show:** anything about physics, or about AIs from other makers. Three from one maker may have learned the same habits. The same test should be run with Qwen, Gemma, Phi and DeepSeek on rick's PC.

---

## What came out

*Added afterwards, the same night. Nothing above was changed.* `python count.py answers_2027-01-02.json` gives every number. The page is [Is there any such thing as noise?](../../docs/Concepts/IS_THERE_ANY_NOISE_R0.md)

Two things to know: each chat read its list from a file, and was told to go by impression and not to write code. And `make.py` still holds the first wording, which also said "do not use any tools". That was changed just before asking, since they had to open the file.

## At home, an hour later

`home.py` asks Qwen, Gemma, Phi and DeepSeek, and `count_home.py answers_2027-01-02.json home_listed_2027-01-02.json home_single_2027-01-02.json` gives every number. Left out: DeepSeek's second list, which stopped after 13 lines, and its single answers, because it thinks aloud and our limit cut it off.
