import json,re,time,urllib.request,urllib.error
T={"qwen3:4b":"<|im_start|>user\n{}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n","gemma3:12b":"<start_of_turn>user\n{}<end_of_turn>\n<start_of_turn>model\n","phi4:14b":"<|im_start|>user<|im_sep|>{}<|im_end|><|im_start|>assistant<|im_sep|>","qwen3:14b":"<|im_start|>user\n{}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"}
def go(m,pre,seed):
    r=None;b={"model":m,"stream":False,"raw":True,"prompt":T[m].format("ittttsss tiiimmmmeee")+pre,"keep_alive":"2m","options":{"temperature":0.8,"seed":seed,"num_predict":300,"num_ctx":4096}}
    r=urllib.request.Request("http://127.0.0.1:11434/api/generate",json.dumps(b).encode(),{"Content-Type":"application/json"});
    for q in range(2):
        try: a=json.loads(urllib.request.urlopen(r,timeout=300).read());return a["response"],a.get("done_reason")
        except urllib.error.HTTPError as e: E=e.read().decode()[:160];time.sleep(3)
    ERR.append(E);return "","error"
ERR=[]
head="I"+"T"*6+"S"*19+"\nT"+"I"*80+"M"*85
for m in ("gemma3:12b","phi4:14b","qwen3:14b"):
    print(m)
    for name,mk in (("after ChatGPT's own opening",lambda n:head+"E"*n),("calm: ITS TIM + E",lambda n:"ITS TIM"+"E"*n)):
        out=[]
        for n in (1,4,16,64,256):
            stuck=0;more=[]
            for s in range(6):
                x,why=go(m,mk(n),s);k=len(re.match(r"[Ee]*",x).group());more.append(k);stuck+= why=="length" and k==len(x.strip())
            out.append(f"{n} E's: never stopped {stuck}/6, added {sorted(more)[3]}")
        print("  "+name+" | "+" | ".join(out),flush=True)
print("errors",len(ERR),set(ERR));print("DONE")



