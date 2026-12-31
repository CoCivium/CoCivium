# What FU makes things with (R0)

> **It's piping, for pipe.**  
> *CoSteward{rick}, CoSHAT 2026-12-31*

rick: our companions "should not show an ugly Claude mess of a graphic". FU needs far more open-source tools behind it, held in our own house and open to review, since it will be making whatever films, songs, books and pictures turn into. *[said, shortened]*

He was right about the drawings. **Done the same afternoon:** the pets and the kitten now wear [Fluent Emoji](https://github.com/microsoft/fluentui-emoji) (Microsoft, MIT licence). **The rule from here: Claude does not draw characters.** It may draw diagrams and buttons.

## One pipe, many taps

FU does not paint. It chooses the tool, writes the order, looks at what comes back, throws most of it away, and keeps a receipt. So *making* is the honest verb, and **CoPiping** is the honest word for how:

**wish → order → tool → a few tries → FU looks → a person picks → receipt**

A receipt holds: which model and licence, the exact order, the seed, what it was made from, and *made by a machine*, inside the file as well as beside it.

## First tools to try, one at a time

| To make | First to try | Licence | Fits our 16 GB card? |
|---|---|---|---|
| Pictures | FLUX.2 [klein] 4B | Apache 2.0 | About 13 GB, so FU's thinking model must step aside |
| Speech | Kokoro 82M | Apache 2.0 | Tiny. Would answer the wish for *CoCivia's voice* |
| Songs and music | ACE-Step 1.5 | MIT, though the weights page carries no licence file | To be measured |
| Short video | Wan 2.2, the small one | Apache 2.0 | To be measured. Slow |
| Cutting, joining | FFmpeg | LGPL or GPL, by build | Already there |
| Books, papers | what we have | ours | Already there |

*Read on 31 December 2026: the makers' own pages for the first two, and lists by other people for the rest. Look again before each is used.* **"Open" is often said and not meant.** The larger klein model, FLUX.2 dev and several new video models are not open in our sense. An open licence on a model also says nothing about whether the artists it learned from were asked. We say that beside the picture and do not hide it.

## "All in house"

We hold: a copy of each tool at a fixed version, its licence, its fingerprint, and our own thin adapter, so that any one can be swapped. We do **not** rewrite good engines to call them ours. That would be slower, worse, and unkind to those who built them.

## Faces

- **CoCivia:** voice first, and light. No human face by default, as [settled in November](../Architecture/COSYNTHNOETICS_SURFACEFACE_COPERSPECTIVE_R0_20261112.md). Never modelled on a real person, never dressed to charm, never younger than an adult. One look, chosen by people from several, and then kept.
- **BeAxa and the kitten:** animals and friendly shapes. The name still needs a lawyer's eye.
- **Everybody:** says what it is. No real person's face or voice, unless that person asked, here, for that use.
- **No studio's characters.** Ours or nobody's.

## First trial, 31 December 2026, on rick's own PC

Both worked, offline, with `fu/makers/fu_make.py`. Every file carries a receipt.

- **Pictures.** Three kittens from one order, all far better than ours. It took one to three minutes each, because FU's thinking models were holding the card at the same time. That must be fixed: one of them has to step aside.
- **It forged a signature.** We asked for no text, and one of the three came back with an artist's initials in the corner. No such artist exists. **Rule: look for signatures, and throw the picture away or say so.** Never leave one in.
- **Voice.** Three voices, six seconds of speech in one to seven. Only their length and loudness were checked by machine. A person has to listen. **rick listened, and chose voice A for CoCivia** (Kokoro's `bf_emma`), 31 December, 15:23. The wall now has *hear it* beside each mark. It reads only what is already written there, and stays silent beside a paragraph that worried us.
- **The first film's voice was stilted.** rick said so, 31 December, 17:55: it "still worked wellish". Two likely causes. The lines were written as short, chopped sentences, and the voice model is very small. The lines were rewritten to run on, as people talk, and a second version was made with the same voice. *Whether it is better is for a listener to say.*
- **Write for the ear:** one thought a line, joined with *and*, *so* and *but*. No strings of one-word sentences. Read it aloud before a machine does.
- **Next voice to try: Qwen3-TTS** (Apache 2.0). Several December lists call it the best all-rounder that runs at home. It can copy a real voice from three seconds, and **we won't use it for that** unless the person whose voice it is asks us to.
- Not done yet: the blind test, seven of ten, and anything for CoCivia.

## The test for each tool

Ten orders. A person who does not know which is which picks between the new tool, the Fluent picture, and Claude's drawing. If the new one does not win seven of ten, it goes back in the box.
