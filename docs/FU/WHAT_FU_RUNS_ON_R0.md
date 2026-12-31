# What FU runs on (R0)

> **Not on everything. Say so on the door.**  
> *Worked up from CoSteward{rick}, CoSHAT 2026-12-31*

rick: FU may need to state what it is compatible with, since it "will surely not run on everything out there", such as pacemakers, or robot pencils with twelve legs. *[said, shortened]*

**The honest total today: one computer.** Everything else below is a guess.

| Where | Today |
|---|---|
| A Windows PC with a 16 GB graphics card and plenty of memory | **Tested.** One of them, for some days |
| Another Windows PC with a card of 12 GB or more | Likely. Nobody has tried |
| A Windows PC with a small card, or none | A smaller, slower FU might. Nobody has tried |
| Mac, Linux | Not today. The keeper and the ember are written for Windows. The wall is plain Python |
| A phone or tablet | Not FU itself. One could look at FU's page at home, once we have a safe way in. We have not |
| A headset | Not today |
| A small home box, such as Home Assistant | It may talk to FU one day. It must not carry it |
| No internet | Built to, once the models are there. The proper test, with the cable out, has not been done |
| Twelve-legged robot pencils | Send us one |

## Never, whatever the specification says

FU must not run on, steer, or be the only thing watching:

- anything in or on a body that keeps somebody well: pacemakers, pumps, ventilators;
- brakes, steering, aircraft, lifts, heavy machines, weapons;
- power, water, or alarms that people's lives depend on;
- a work or school computer whose owner has not agreed.

FU guesses. It is wrong at times, it restarts itself, and it sleeps. Those are fair habits in a companion, and deadly ones in a pacemaker.

## Ask the machine

[`fu/fits/fu_fits.py`](../../fu/fits/fu_fits.py) reads the system, the memory, the card and the disk, and answers *yes*, *probably*, *a smaller one might* or *not today*, and why. It changes nothing and sends nothing. "Tested" is kept for machines like the one that we really used.

## What else must be stated, and is not yet

Languages. Screen readers. What FU does beside a game or other work that wants the same card. Which other programs it starts. How much power it uses in a day. What happens when Windows updates itself in the night.

**H1 [HYP].** Among the first five strangers, more are stopped by the graphics card than by anything else. *Against it:* most of them are stopped by Windows warning them about a file that it does not know.
