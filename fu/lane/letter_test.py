import json,re,sys,time,urllib.request
def ask(m,p,seed):
    b={"model":m,"stream":False,"messages":[{"role":"user","content":p}],"keep_alive":"2m","options":{"temperature":1.0,"seed":seed,"num_predict":400,"num_ctx":4096}}
    if m.startswith("qwen"): b["think"]=False
    r=urllib.request.Request("http://127.0.0.1:11434/api/chat",json.dumps(b).encode(),{"Content-Type":"application/json"});return json.loads(urllib.request.urlopen(r,timeout=300).read())
P={"stretched":"ittttsss tiiimmmmeee","plain":"its time","very stretched":"iiiiittttttsssss tttttiiiiiiimmmmmmmmeeeeeeeeeeee"}
for m in ("qwen3:4b","gemma3:12b","phi4:14b","qwen3:14b"):
    for k,p in P.items():
        L=[];toks=0
        for s in range(8):
            a=ask(m,p,s);c=a["message"]["content"];toks=a.get("prompt_eval_count");run=max((len(x.group()) for x in re.finditer(r"(.)\1*",c,re.S)),default=0);L.append((run,a.get("eval_count"),a.get("done_reason"),c))
        w=max(L);print(f"{m} | {k} | prompt tokens {toks} | longest run of one letter {[x[0] for x in L]} | hit the limit {sum(x[2]=='length' for x in L)}/8\n    e.g. {w[3][:130]!r}",flush=True)
print("DONE")
