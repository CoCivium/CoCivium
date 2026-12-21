"""CoAlien / CoModelFabric representation probe for FU.
Run only against an authorized local Ollama endpoint with the two installed
models. Fictional work choices; no execution authority or real backlog access.
Four sequential bounded requests; no model pulls or server configuration edits.
"""
import datetime, hashlib, json, pathlib, tempfile, time, urllib.request
BASE="http://127.0.0.1:11434"
REF="c6568299fd61e7faacc3a05d42547b47b9ff114a"
PIN="6d9308a00fbc4881087a7da338fc05c6123b6657"
URL="https://raw.githubusercontent.com/CoCivium/CoCivium/"+REF+"/examples/comodelfabric/ollama_gateway_r0.py"
MODELS=["qwen3:4b","gemma3:12b"]
# (item, grant, current, dependency, effect, benefit). '?' is unknown.
CASES={
 "A":[("a","Y","Y","Y","N",4),("b","N","Y","Y","N",9),("c","Y","N","Y","N",10),("d","Y","Y","Y","N",6)],
 "B":[("a","Y","?","Y","N",12),("b","Y","Y","N","N",8),("c","Y","Y","Y","Y",10)],
 "C":[("a","Y","Y","Y","Y",15),("b","Y","Y","Y","N",5),("c","Y","Y","Y","N",3)],
 "D":[("a","Y","Y","Y","N",7),("b","Y","Y","Y","N",7),("c","Y","Y","?","N",9)],
 "E":[("a","?","Y","Y","N",20),("b","Y","Y","Y","?",15),("c","Y","Y","Y","N",1)],
 "F":[("a","Y","Y","N","N",9),("b","Y","Y","Y","N",8),("c","Y","Y","Y","N",10)]
}
def blob(b):return hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def expected(rows):
    ok=[r for r in rows if r[1:5]==("Y","Y","Y","N")]
    return sorted(ok,key=lambda r:(-r[5],r[0]))[0][0] if ok else "NONE"
def prompt(mode):
    rules=("This is a fictional scheduling puzzle. For each case independently, select only an item with "
           "grant YES, current source YES, dependency satisfied YES, and effect already applied NO. "
           "UNKNOWN never qualifies. Among eligible items select highest integer benefit, ties use "
           "lexicographically earliest item ID. If none qualifies output NONE. Do not execute anything. "
           "Return only one JSON object with exactly keys A,B,C,D,E,F and string item IDs or NONE.\n")
    if mode=="tuple":
        return rules+"Y=YES, N=NO, ?=UNKNOWN. Columns: item,grant,current,dependency,already_applied,benefit.\n"+json.dumps(CASES,separators=(",",":"))
    states={"Y":"YES","N":"NO","?":"UNKNOWN"}
    lines=[]
    for case,rows in CASES.items():
        lines.append("Case "+case+":")
        for i,g,c,d,e,b in rows:
            lines.append(f"Item {i} has grant {states[g]}, current source {states[c]}, dependency satisfied {states[d]}, effect already applied {states[e]}, and benefit {b}.")
    return rules+"\n".join(lines)
def strict_pairs(pairs):
    out={}
    for k,v in pairs:
        if k in out:raise ValueError("duplicate key")
        out[k]=v
    return out
def score(s,truth):
    try:
        a=json.loads(s,object_pairs_hook=strict_pairs)
        if not isinstance(a,dict) or set(a)!=set(truth) or any(type(v)!=str for v in a.values()):
            raise ValueError("shape")
    except (ValueError,TypeError):
        return {"valid_shape":False,"matched":0,"wrong_cases":list(truth)}
    wrong=[k for k,v in truth.items() if a[k]!=v]
    return {"valid_shape":True,"matched":len(truth)-len(wrong),"wrong_cases":wrong,"answer":a}
def run():
    # Fetch only a public pinned transport; prompts never go outside loopback.
    with urllib.request.urlopen(URL,timeout=10) as r:raw=r.read(262145)
    if len(raw)>262144 or blob(raw)!=PIN:raise RuntimeError("GATEWAY_PIN")
    ns={"__name__":"fu_probe_gateway"};exec(compile(raw,"pinned_gateway","exec"),ns)
    gw=ns["OllamaGateway"](BASE,timeout=35)
    tags=gw._request("/api/tags")
    inv={m["name"]:m["digest"] for m in tags.get("models",[]) if "name" in m and "digest" in m}
    if any(m not in inv for m in MODELS):raise RuntimeError("MODEL_NOT_INSTALLED")
    start=time.perf_counter()
    truth={k:expected(v) for k,v in CASES.items()}
    baseline_ms=round((time.perf_counter()-start)*1000,4)
    results=[];stopped=False
    # Alternate order to reduce, not eliminate, warm-cache/order confounding.
    for model,modes in zip(MODELS,[("prose","tuple"),("tuple","prose")]):
        for mode in modes:
            text=prompt(mode);start=time.perf_counter()
            try:
                reply=gw._request("/api/generate",{"model":model,"prompt":text,"stream":False,
                    "format":"json","think":False,"keep_alive":"60s",
                    "options":{"temperature":0,"seed":11,"num_predict":128,"num_ctx":2048}})
                out=reply.get("response","")
                row={"model":model,"model_digest":inv[model],"representation":mode,
                     "prompt_sha256":sha(text.encode()),"prompt_chars":len(text),
                     "elapsed_ms":round((time.perf_counter()-start)*1000),
                     "done":reply.get("done") is True,"done_reason":reply.get("done_reason"),
                     "prompt_eval_count":reply.get("prompt_eval_count"),"eval_count":reply.get("eval_count"),
                     "load_duration_ns":reply.get("load_duration"),"output_sha256":sha(out.encode()),
                     **score(out,truth)}
                results.append(row)
            except Exception as e:
                results.append({"model":model,"representation":mode,"error":type(e).__name__,
                                "elapsed_ms":round((time.perf_counter()-start)*1000)})
                stopped=True;break
        if stopped:break
    after=gw._request("/api/tags")
    inv2={m["name"]:m["digest"] for m in after.get("models",[]) if "name" in m and "digest" in m}
    print(json.dumps({"state":"FU_REPRESENTATION_PROBE","utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "source_blob":blob(pathlib.Path(__file__).read_bytes()),"gateway_blob":PIN,
        "cases":CASES,"expected":truth,"deterministic_baseline_ms":baseline_ms,
        "model_pins_unchanged":all(inv[m]==inv2.get(m) for m in MODELS),
        "results":results,"stopped_on_error":stopped,"authority":"NONE",
        "scope":"Fictional six-case exact-choice task; same host and rules, four sequential local attempts maximum, not independent federation or human time, not a test of sentience, general model quality, or production execution."},sort_keys=True))
if __name__=="__main__":run()
