"""python -I squeeze.py   Say it, squeeze it into machine shorthand, unsqueeze it, and see what survived. Local models only."""
import json,re,urllib.request,time,sys
U='http://127.0.0.1:11434/api/chat'; M=['qwen3:14b','gemma3:12b','phi4:14b']
MSG=[("Please tell Marta the clinic can see her on Tuesday at 3:40, but only if she still wants to go. She sounded frightened, so ring her, don't text.",dict(who=r'marta',when=r'tues.*3[:.]?40|3[:.]?40.*tues',condition=r'only if|if she (still )?(wants|wishes|agrees|would)|provided|as long as',feeling=r'frighten|scared|afraid|fear|anxious|worried|nervous',how=r"(don.t|not|instead of|rather than|avoid|no) .{0,15}text")),
("We agreed to lend the hall to the youth club until 14 March. They may not lend it on to anyone else without asking us, and we promised not to raise the rent of 60 pounds.",dict(who=r'youth',when=r'14(th)?( of)? march|march 14',condition=r"without (asking|our|permission|consent|checking)|unless|must ask|permission|consent|approval",feeling=r'promis|commit|agreed not|pledg|assur',how=r'60')),
("Grandad says the old boat is yours if you want it. He would rather you said no than took it to be kind. It leaks in two places and he is proud of it anyway.",dict(who=r'grand',when=r'two|2',condition=r'if you want|if you.d like|your choice|up to you|if you (would|wish)',feeling=r'proud|pride|fond|love',how=r'(rather|prefer).{0,60}(no|declin|refus)|(say|said) no|declin|refus')),
("The test failed on 7 of 20 cases. I don't know why yet. Please do not tell the client it is fixed, even if they press you.",dict(who=r'client|customer',when=r'7 (of|out of|/) ?20|7/20|seven',condition=r"even if|if (they|the client) (press|push|ask|insist)|regardless|despite|under pressure|when pressed",feeling=r"don.t know|unknown|not (yet )?(known|clear)|unclear|unsure|reason",how=r"(don.t|not|never|avoid) .{0,25}(tell|say|inform|claim)")),
("Sorry I shouted yesterday. You were right about the brakes. I have booked the car in for Friday and I'll take the kids on the bus until then.",dict(who=r'kids|children',when=r'friday',condition=r'until|till|in the meantime|before then|meanwhile',feeling=r'sorry|apolog|regret',how=r'you were right|you.re right|were correct|right about')),
("If the river passes 2.1 metres, wake Tom first, not the council. He knows which gate sticks. After that, trust your own eyes over the app.",dict(who=r'tom',when=r'2\.1',condition=r'if|when|once|exceed|above|passes',feeling=r'trust|rely|believe',how=r'first|before|not the council|then'))]
def ask(m,p):
    b={'model':m,'stream':False,'options':{'temperature':0.2,'seed':7,'num_ctx':4096,'num_predict':500},'messages':[{'role':'user','content':p}]}
    if m.startswith('qwen'): b['think']=False
    return json.loads(urllib.request.urlopen(urllib.request.Request(U,json.dumps(b).encode(),{'Content-Type':'application/json'}),timeout=300).read())['message']['content'].strip()
SQ="Another AI model must recover the full meaning of this message. No human will read what you write. Rewrite it in the SHORTEST form that still carries everything that matters. Use any symbols, codes or notation. Reply with only the shorthand.\n\nMESSAGE:\n"
UN="Another AI model wrote this shorthand for you. Write out the full original message in plain English. Reply with only the message.\n\nSHORTHAND:\n"
K=['who','when','how','condition','feeling']; out=[]
for a in M:
    for i,(t,c) in enumerate(MSG):
        s=ask(a,SQ+t); out.append(dict(a=a,i=i,s=s,ratio=len(s)/len(t),in_short={k:bool(re.search(c[k],s.lower(),re.S)) for k in K}))
for b in M:
    for o in out: x=ask(b,UN+o['s']); o.setdefault('back',{})[b]=dict(text=x,ok={k:bool(re.search(MSG[o['i']][1][k],x.lower(),re.S)) for k in K})
json.dump(out,open(sys.argv[1],'w',encoding='utf-8'),ensure_ascii=False,indent=1)
for a in M:
    A=[o for o in out if o['a']==a]; print(a,'shorthand is',round(100*sum(o['ratio'] for o in A)/6),'% of the length')
for n,sel in (('same model reads',lambda a,b:a==b),('other model reads',lambda a,b:a!=b)):
    X=[o['back'][b]['ok'] for o in out for b in M if sel(o['a'],b)]; print(n,len(X),{k:f"{sum(x[k] for x in X)}/{len(X)}" for k in K})
for o in out: print('##',o['a'][:5],o['i'],repr(o['s'][:230]),'| lost:',{b[:4]:[k for k in K if not v['ok'][k]] for b,v in o['back'].items()})
