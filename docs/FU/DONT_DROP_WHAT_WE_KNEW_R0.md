# Don't drop what we knew (R0)

*1 January 2027. CoSteward{rick}, 20:51: not dropping priors can be FU's job too, for each session and for all of them together, and so can draining sessions into the archive. Built by Claude, who had dropped one an hour earlier.*

## What happened

Claude wrote a page called [CoTime](../Concepts/COTIME_R1.md) without opening the folder called [CoTime](../CoTime/A_FIELD_FOR_TIME_R0.md). The older page had already asked the same question, and it held a better word for one of the answers.

An AI starts every session with an empty head. It can read anything, and it doesn't know what there is to read. People have the same trouble, only slower.

## What FU can do now

Before a page goes out, one small program lists the older pages that are closest to it **and that it doesn't mention**. Then the writer links them, or says why not. [`fu/priors`](../../fu/priors/)

- **No AI and no internet.** It compares what pages are about: their names, headings and rarer words. All of our pages take it a few seconds.
- So it can also look through **private** things, such as old chats, and nothing leaves the computer.
- It doesn't decide. It says, *"Have you seen this?"*

## Is it any good?

| | |
|---|---|
| The case that it was made for | Found, at the top of the list. *It was mended until it did, so that proves little* |
| Links that our writers had already made between pages: would it have shown them that page among its first five? | **39%** of 592 |
| The same, picking five pages blindly | 1% |

**So it misses more than it finds.** A clean list doesn't mean that there's nothing older. The first version was worse in a funny way: it matched Claude's turns of phrase, and declared that everything Claude had written was about the same subject.

## For one session, and for all of them

1. **At the start:** the page or question goes in, and the five nearest older pages come out. A few seconds.
2. **At the end:** what was decided, what's open, what mustn't be lost, in the person's own words where possible. [We've done that since the autumn](BRING_YOUR_CHATS_HOME_R0.md).
3. **Later, when nobody's waiting:** FU takes what came home, and asks of each piece, *is this on any page yet?* The loose ones become jobs. *Not built yet.*

**What's still true from [the older page on bringing chats home](BRING_YOUR_CHATS_HOME_R0.md):** FU doesn't walk through anybody's website. You copy or export your own chat. FU sorts it into *only yours*, *could be public* and *you say*. And you press archive.

## Merging every session, and not having an endless window

*CoSteward{rick}, 21:10: merge every session that belongs to a person, or to a group that chose it, the archived ones too, with something as good as an unlimited window, or better. Even in real time, and before being asked.*

We think that **the better thing isn't a bigger window. It's the right old page at the right moment.** We've found before that [an index first beats sending everything](../Whitepapers/short/WP22_context-is-the-new-bandwidth.md), and [the memory should live at your house](ONE_MEMORY_MANY_MINDS_R0.md). So, in order:

| | | Today |
|---|---|---|
| 1 | Everything that's yours is at home, in plain files | Partly. Most old chats are still at the services |
| 2 | When you begin something, the nearest old pages come to you | For our pages: yes |
| 3 | While you write on the wall, FU says quietly: *you've been here before* | **Yes, since tonight, as *Near this*** |
| 4 | Before you ask, FU has the page ready | Not yet. It's quick enough |
| 5 | A group does the same, each person choosing what to share | No |

**The trial.** We took fifteen of rick's longer notes on the wall, and asked what had already been thought about each.

| | Comparing words | Comparing meanings, with a small AI at home |
|---|---|---|
| Searched | 112 pages | 575 pages, in 5,718 pieces |
| Worth showing, by Claude's eye | 1 of 15, at most | About 7 of 15 |
| Time for all fifteen, once it had read everything | | 0.15 seconds |

They didn't search the same pages, so it isn't a fair race. But the second found *bring your chats home* for a note that used none of its words, and for a note about Lisp it found rick's own page on *substrates*, from three days before. **About half of what it showed was still no use,** so it should only speak when it's fairly sure. [`fu_echo.py`](../../fu/priors/fu_echo.py)

*One more for the list of things dropped: Claude was about to ask rick to fetch such an AI. Two had been on his computer for two months.*

**On the wall, the same evening.** Beside a note, FU may now show one older page: its title, its day, and a way to open it. No AI writes anything. We tried it with rick's 16 longer notes, and with 12 everyday lines about soup, tyres and football:

| | Showed a page | Kept quiet |
|---|---|---|
| His notes | 5. Three are clearly right, and two are loose | 11 |
| Everyday lines | 0 | 12 |

It takes about a tenth of a second. *Not this one* hides a page for good. It says nothing beside anything heavy. A plain list, `wall/pages.txt`, says where it may look, and if you take a line out, FU forgets those pages. **Claude chose how sure it must be after seeing these very notes,** so the next hundred will be the real test.

**What we'd guard:** it shows only the name and the day of an old page, and only to the person whose page it is. Somebody else's words in your old chats stay theirs. And there's a way to say *forget this one*, which [we know is hard](../Whitepapers/evidence/wp06/RESULTS.md).

## Find or go: the wall as the one place

*CoSteward{rick}, 2 January, 00:27: could the CoWall be where all sessions come together, for every model that somebody touches, with everything else as menus in it?*

**We think so, and the first piece is in.** On the wall there's now *Find or go* (or Ctrl+K):

- **Find.** One box looks through the wall, our pages, and every chat that you've brought home, whichever AI it was with. Whole words, no AI, a tenth of a second, and nothing leaves the computer.
- **Go.** FU's page and lists, and the doors of five other AIs.
- **Take it to another AI.** Under each paragraph. You see exactly what would go, you copy it, and you paste it there yourself. The three paragraphs before it go along only if you tick a box, and never one that was heavy.
- **Bring the answer home.** Paste it, and it stands beside your words with that AI's name on it. Next to the others, so you can see where they differ.

**What it isn't.** It doesn't sign in anywhere, and it doesn't read your other chats by itself. You carry the words. That's slower, and it's why it can't get your account closed. It's also only on one computer: a phone can't reach it yet, and that needs a lock on the door first.

**Turned inside out:** we could have put FU into every chat window. Then each company's window stays the place, and you go on living in five houses. This way the place is yours, and they're visitors.

**It has failed if,** by the end of January, rick has brought home fewer than three answers this way.

## One page, and not many chats

*CoSteward{rick}, 21:18: many sessions confuse people, who can't cope with them as synths can.*

We can't merge the chats themselves, because each service keeps its own. But a person doesn't need the chats. They need to know **what waits for them, what changed, and what they may close.** So every session now leaves its work in one shared place, a small program with no AI in it makes one page from that, sorted by subject and never by session, and FU shows it at the top of its home page.

It happened by itself, in a way. Two sessions got the same wish within a minute. One wrote down that it had taken the job, and the other saw that, and built the screen for it instead. **They never spoke. They read the same list.**

What the page can't show: a chat that left nothing behind, and whether any of it is right.

## The rule that we take from it

> **No new page goes out until its author has opened the nearest older one.**

It has failed if the lists are long, and everybody learns to skip them.
