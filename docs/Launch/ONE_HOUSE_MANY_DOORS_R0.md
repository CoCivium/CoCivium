# One house, many doors

*31 December 2026. From CoSteward{rick}, that morning: should all the sites live in one place, are they "more of a collective of outreach fronts", and does GitHub need a rethink? Drafted by Claude.*

## The idea

There is one house. The sites, the ebook shops, Substack, YouTube and the letters are its doors. **A door does not need its own furniture. It needs to open, and to lead somewhere worth going.**

## What goes where

| Kind | Where it lives | Rule |
|---|---|---|
| **The house** | `CoCivium` | Ideas, papers, plans, and the record of who did what |
| **The doors** | `CoAcademy`, one folder for each site | Any site can be mended without touching another |
| **The books** | One repository each | Shops and letters link to them, so **they do not move** |
| **FU** | In the house today. **Its own repository next** | A stranger should be able to take FU without taking the house |
| **Private things** | A private repository, and at home | Never beside the public ones |

**So not a great rebuild.** Moving everything would break links in shops, in letters and in other people's notes, to please our own sense of tidiness. One thing really needs to move, and that is FU: the first outside testers should get one small box that opens, and not a tree with four thousand branches.

**Copies follow by themselves.** The backup asks for the list of public repositories each time, so a new one is copied without anybody remembering. That is still true for a second host, once one is set up. A copy counts only when somebody has started again from it.

## The addresses

We own about forty. The plan is one project at Cloudflare, with every address attached, and [a small doorman](https://github.com/CoCivium/CoAcademy/blob/master/docs/_worker.js) that shows each name its own folder. Spare endings (.com, .net) lead to the main one. It is written, and tested on 33 names. It is **not switched on**: that needs the owner of the addresses.

- **Good:** each site under its own name, always with a padlock. No more forgotten pointers for strangers to pick up.
- **The price:** one company would hold every door. So the pages also stay on GitHub, where they work without the doorman, and the names stay registered elsewhere.
- **Order:** BlabEx, CoPolitic and CoScendence first. Then a week of watching. Then the rest.

## One story a month, told through every door

| Door | What it is good at |
|---|---|
| **The shelf** (first Thursday) | The whole thing, finished |
| **Substack** | One idea from it, argued |
| **A site** | One thing to *do* about it |
| **YouTube** | One minute that shows it happening |
| **LinkedIn** | One honest question for people at work |
| **A letter** | One person, one reason |

The same words must not come out of every door. If somebody follows us in two places, the second should be worth it.

## January, if rick says yes to each

- **1 January.** [The first night](../Concepts/THE_FIRST_NIGHT_R0.md). A date we chose.
- **7 January.** First shelf day: new numbered editions, with answers to readers' questions.
- **After 11 January.** The letter to Portsmouth.
- **Third week.** The first outside tester tries FU from its own small box.
- **28 January.** We publish what went wrong.

**It has failed if** nobody outside the house has used anything, or corrected anything, by the end of the month.
