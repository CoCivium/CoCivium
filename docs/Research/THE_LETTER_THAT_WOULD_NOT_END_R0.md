# The letter that would not end (R0)

> **It copied his joke, and then could not find the end of it.**

*31 December 2026. NB (a pseudonym) typed* `ittttsss tiiimmmmeee` *into ChatGPT, filmed the answer for 43 seconds, and sent it in. His father asked whether it was a broken easter egg, something deep about how ChatGPT thinks, or nothing. We watched the film, counted, and tried it on four open models at home.*

## What happened

ChatGPT answered in capitals, stretching the words as he had:

| Letter | He typed | It wrote |
|---|---:|---:|
| I | 1 | 1 |
| T | 4 | 6 |
| S | 3 | 19 |
| T | 1 | 1 |
| I | 3 | about 80 |
| M | 4 | about 85 |
| E | 3 | **thousands**, still going when the film stops |

*Counted by eye from the first frame. He also reports a second try, with junk before the answer. It is not on the film, so we say nothing about it.*

## Not an easter egg

Getting stuck on one letter or phrase is an old and well-studied fault. A model writes one piece at a time, and each piece it writes becomes part of what it reads next. Repeating makes repeating more likely. Researchers find more than one cause, and are still arguing.

**The pretty part is the staircase.** Nearly every stretched letter runs longer than the one before. Our guess was: *each long run teaches it that runs here are long.* And the E is the last letter. After the I there was an M to escape to, and after the M an E. **After the E there was nowhere to go but stop.** [HYP]

## We tried to break our own guess

FU's models at home, given exactly what he typed, eight times each: **nobody got stuck.** Gemma shouted *LET'S GOOOOOOO!* Phi politely explained that he had stretched his words.

Then we gave them ChatGPT's own opening to carry on from, with 1 to 256 E's already written, six times each:

- **Gemma** usually stopped at once, however many E's it was given. So a long run does *not* trap every model.
- **Phi** went on for up to about 45 more E's after the staircase, and added **none** after a calm `ITS TIMEEE`. So the staircase does something. That half of the guess lives.
- But at 256 E's Phi stopped sooner, and not later. **"The longer it goes, the more it sticks" is not what we saw.** That half is in trouble.
- **The two Qwen models** gave errors, or no answer in time, on this second test. We do not know why, so they count for nothing here.

So: something about long runs *in that setting*, in ChatGPT, on that day. We cannot see inside it, and cannot tell a fault of the model from a fault in the brakes around it. **There should be a brake.** Anything that writes the same letter a thousand times should be stopped by something that isn't the writer.

## What it is good for

1. **A one-line test for any AI:** `ittttsss tiiimmmmeee`. Try it. It costs nothing.
2. **FU needs its own brake.** Its answers have a length limit, which would have saved it here. A limit is not the same as noticing.
3. **It is a kind picture of a hard idea.** A mind that only reads what it has just said will go on saying it. People do this too.

**Credit:** found and filmed by NB. *Sources, as abstracts:* [Mahaut and Franzon, 2025](https://arxiv.org/abs/2504.01100v2), who find different causes; [Yona and others, 2025](https://arxiv.org/abs/2503.08908v1), on repeated words. The tests are `fu/lane/letter_test.py` and `letter_test_carry_on.py`.
