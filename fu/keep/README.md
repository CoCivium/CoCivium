# FU's keeper

A person should be able to walk away. Windows starts `fu_keep.ps1` every 15 minutes, and it does three things, quietly:

1. **Starts what has stopped:** the model server, FU's scheduler, FU's page.
2. **Lets FU read again,** once a week at most, when the public books or papers have changed (`fu/lane/fu_reread.py`).
3. **Opens the shelf** on its day: numbered editions that were built, checked and frozen beforehand, and that the person agreed to. A changed file is not published. Ticking "Hold the shelf" on FU's page stops it.

It sends no messages, spends no money, and does nothing while FU is paused. To see what it would do now, and do nothing: `fu_keep.ps1 -Look`. To remove it: delete the Windows task "FU keeper".

**What it cannot do:** start before somebody has signed in to the PC, fix a fault it has not met, or judge whether FU's work is any good.
