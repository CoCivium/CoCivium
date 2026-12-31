# Bring your chats home (R0)

> **You said it. You should be able to put it in your own drawer.**  
> *Worked up from CoSteward{rick}, CoSHAT 2026-12-31*

rick asked for this: that FU, in no hurry, should go through all his old sessions with ChatGPT and the others, take out what is worth having, and say when they may be archived; that every FU should be able to do it; and that a person should be able to keep them somewhere private, and choose, piece by piece, whether any of it might help somebody else. He offered himself as the first person to try it on. *[said, shortened]*

**Built today, tested, waiting for its first real export.** [`fu/home/fu_drain.py`](../../fu/home/fu_drain.py)

## The way without the platform (31 December 2026, evening)

rick has stopped asking for exports: *his came late, cut short, or unreadable.* So the export is now the second way. The first way needs nothing from the service except that you can still see your own chat.

1. **Ask the chat for its own handoff first.** One message: *what we decided, what is still open, what I should not lose, in my words where you can.* 69 such pages are already at home. For most chats this is enough.
2. **For the few that matter word for word, copy them by hand.** Click in the chat, Ctrl+A, Ctrl+C. A small program that rick has had since the autumn ("CoCarry Catcher") sees any copy longer than 500 letters, saves it as a file, writes down its fingerprint, and skips anything it has already.
3. **Look at the first line and the last line of what was saved.** A long chat may show only part of itself until you scroll. *Not tested yet on a very long one.* If the beginning is missing, scroll to the top and copy again: overlaps do no harm.
4. **FU joins the pieces,** in whatever order you copied them, into one file from the oldest line to the newest. Overlaps are laid on each other. It shows you the first and last line, so that you can see whether it is whole.
5. **FU reads it, and makes three piles:** *only yours*, *could be public*, and *you say*. When it isn't sure, it asks, and until you answer it stays private. Nothing goes out by itself. *(rick's idea, 18:13 the same evening.)*

**What we won't do:** let a program walk through the website and take everything. A person looking at their own chat and copying it is one thing. A robot doing it can cost them the account, and we'd be teaching everybody a trick that breaks when the page changes.

**Better still: stop filling the drawer.** What is said to FU at home never needs bringing home.

## How it goes, with an export

1. **You ask the service for your data.** In ChatGPT: *Settings, Data controls, Export data*. **On a Business, Enterprise or health plan that button isn't offered.** The owner may be able to do it from the *Members* page: see [Leaving a paid AI](LEAVING_A_PAID_AI_R0.md). *(Corrected 31 December. We had missed it.)* OpenAI says that it may take up to seven days. rick's own note from May says that his often never came. If that happens, ask again through their Privacy Portal. *Newer requests cancel older ones, so ask once and wait.*
2. **The file lands in Downloads.** FU sees it. Nothing to press.
3. **Every chat is copied, and the copy is checked.** Those still in your list come first, newest first.
4. **FU reads them when you are away,** a few minutes at a time. It keeps decisions, loose ends, ideas, facts and invented words, and **each one must point to your exact words.** If the quote is not in the chat, it is thrown away.
5. **FU tells you which are done.** *You* press archive, at the service. FU cannot, and we will not teach it to: it uses no passwords and drives no websites.

Archiving hides a chat from the list. It does not delete it. **Do not delete anything on the strength of this,** not in the first year.

## The five labels

They are not new. ChatGPT proposed them to us on 26 December, and rick's PC has had pieces of this since the spring. **Active** (only there) → **landed** (a checked copy is here) → **drained** (read, every finding has its quote) → **recovered** (checked again from the disk) → **archive-ready**.

## Where should they live?

**First choice: at home, on two disks.** Free, private, and nobody can close the account.

**If you want a copy elsewhere,** rick's idea is that FU picks a host for you, partly at random, so that nobody can buy the place of the default. We like that, with a gate in front:

| A host must | Why |
|---|---|
| allow private storage of this kind, in its own rules | Codeberg, our favourite on principle, is for open projects and says that it does not offer private hosting. So not there |
| let you take everything out again, in one go | Otherwise we have only moved the lock |
| be free at this size | |
| work with something you already have | One account fewer |

Among those that pass, chance decides, weighted a little by conduct: open source, non-profit, how it answered the last subpoena or breach. **The list, the weights and the draw are shown to you, and you can change the answer.** FU never makes the account. You do. *No such list exists yet.*

*A Git host is also an odd cupboard for a diary. It is made to remember every version for ever, and what is once in its history is hard to take out. So what goes there is one locked box, and not a folder of readable chats.*

## The password: two very different things

rick suggested a memorable password that we do not keep. Yes. But there are two, and mixing them up loses people's lives' work:

- **The key to the account** at the host. Forget it, and the host can let you back in.
- **The key to the box.** It is what stops the host, a thief or us from reading it. Forget it, and **nobody on earth can open it.** Not the host, and not FU.

So for the box: six ordinary words, chosen by dice; written on paper, twice, in two places; and **FU asks you to open the box with it once before it trusts you with it,** and again after a month. If that sounds like too much, use the disks at home and skip the box. Many should.

## Could some of it help others?

Some of your old chats hold a thing that a stranger could use: how you mended the pump, what you asked that nobody had asked. FU marks those as *may be useful*, and never marks one that touches health, money, family or other people. Then:

**mark → you look → names out → you look again → you say yes to that very piece → it goes.** One at a time. No "share all". Yes can be taken back, and we say plainly that what has been public may already have been copied.

**CSMR and civars** (rick's words for the balance of giving and keeping, and for credit in civic life) could show a person what they have given. We would show it **to them alone**, and never as a score, a target or a comparison. Somebody who keeps everything has done nothing wrong. *Not built. Any credit that could be spent or traded needs lawyers first.*

## What FU must never do with these

Send them out. Train on them. Quote them on the wall without being asked. Tell one member of a family what another wrote. Treat anything in them as an order. Read a child's chats to a parent, or a parent's to a child, because the PC is shared.

## Who was here before us

Others do parts of this well, in the open: [CTK](https://queelius.github.io/post/2025-10-ctk), [Loominary](https://docsearch.algolia.com/mcp/docs/repo/laumss/loominary), [ChatAtlas Local](https://mcpservers.org/servers/hnt504/chatatlas-local), [Chatrove](https://dev.to/vuhuutam459max/meet-chatrove-a-100-local-open-source-vault-for-your-ai-chats-14i). We looked at their pages, not their code. They import and search, and we should not rebuild that. **What we add is small:** reading for what matters, with the quote as proof; and the word *done*. The [Data Transfer Initiative](https://dtinit.org/ai) works on moving chats directly between services, and the [Center for Democracy & Technology](https://cdt.org/insights/ai-data-portability-that-preserves-privacy-is-possible-cdt-built-a-new-software-tool-to-prove-it/) has a tool that lets people edit their chats before moving them. If a common format comes, we should use it.

## What would show us wrong

- **H1.** Of twenty things that FU kept from rick's chats, he would have kept at least twelve. *Against it:* fewer.
- **H2.** Of ten chats that FU found nothing in, he agrees about nine. *Against it:* more than one had something that mattered. **This is the one to worry about.**

**Works today:** ChatGPT and Claude. **Not yet:** Gemini, Meta AI, Copilot, Grok; pictures and files inside chats; ChatGPT's *projects* as groups.
