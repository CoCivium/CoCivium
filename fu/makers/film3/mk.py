import join3 as J, orb, sys
from multiprocessing import Process
print([round(x,1) for x in J.dur], [round(x,1) for x in J.T], round(sum(J.T),1), flush=True)
P=[Process(target=orb.run,args=(f"s{s}_",f"{J.A}v{s+1}.wav",J.LEAD[s],J.T[s]+.04,40+s*37)) for s in (0,2,4,5,6,8)]
[p.start() for p in P]; [p.join() for p in P]
