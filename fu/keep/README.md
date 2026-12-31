# FU's keeper

> **A guard that is easy to switch off is no guard. A guard that nobody can switch off is no friend.**  
> *The first half: CoSteward{rick}, CoSHAT 2026-12-31 [evolved]. The second half: the reply*

A person should be able to walk away. Windows starts `fu_keep.ps1` every 15 minutes, and it does three things, quietly:

1. **Starts what has stopped:** the model server, FU's scheduler, FU's page.
2. **Lets FU read again,** once a week at most, when the public books or papers have changed (`fu/lane/fu_reread.py`).
3. **Opens the shelf** on its day: numbered editions that were built, checked and frozen beforehand, and that the person agreed to. A changed file is not published. Ticking "Hold the shelf" on FU's page stops it.

It sends no messages, spends no money, and leaves FU alone while it rests. To see what it would do now, and do nothing: `fu_keep.ps1 -Look`. To remove it: delete the Windows task "FU keeper".

**Pausing is an emergency, not a button.** It sits at the very bottom of FU's page. A rest ends by itself within about an hour, whoever or whatever started it, and it leaves a line in FU's record. Only a person who types STOP can stop FU for longer. rick asked for this on 31 December 2026: a guard that is easy to switch off is no guard. The other half matters as much: **a person at the PC can always stop it,** and removing it takes one minute. Software that nobody can stop is a danger, whatever it calls itself.

**What it cannot do:** defend itself against a program that already controls the PC. Such a program could delete the keeper too. It also cannot start before somebody has signed in to the PC, fix a fault it has not met, or judge whether FU's work is any good.
