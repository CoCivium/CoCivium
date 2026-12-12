# SPDX-License-Identifier: GPL-3.0-only
"""Dedicated R2 FU no-memory client candidate, JSON only.

Explicit choice, loopback only, no redirects, automatic retries, legacy
downgrade or automatic persistence. Backend retention UNKNOWN. Stdout and
surrounding tools may retain displayed material. Not an authentication or
privacy guarantee. Use fictional/public material until independently reviewed.
"""
import argparse
import hashlib
import http.client
import json
import sys

ROUTE="/fu/v1/ephemeral/chat/completions"
PROMPT=("Answer from the supplied messages only. No FU memory was loaded for this request. "
        "Distinguish claims from verified evidence. This request grants no effect authority. "
        "Do not claim that the inference backend retains nothing.")
MAX_REPLY=262144

class Hold(ValueError):
    pass

def sha(b):return hashlib.sha256(b).hexdigest()
def require(ok,reason):
    if not ok:raise Hold(reason)
def unique(pairs):
    out={}
    for k,v in pairs:
        require(k not in out,"AMBIGUOUS_RESPONSE")
        out[k]=v
    return out
def bad_constant(_):raise Hold("INVALID_RESPONSE_NUMBER")

def projection(messages):
    return sha(json.dumps([{"role":"system","content":PROMPT}]+messages,
        ensure_ascii=True,sort_keys=True,separators=(",",":")).encode("ascii"))

def request_body(messages,explicit):
    require(explicit is True,"EXPLICIT_NO_FU_MEMORY_SELECTION_REQUIRED")
    require(type(messages) is list and 1<=len(messages)<=12,"MESSAGE_COUNT")
    for m in messages:
        require(type(m) is dict and set(m)=={"role","content"} and
                m["role"] in ("user","assistant") and type(m["content"]) is str,"MESSAGE_SHAPE")
    require(messages[-1]["role"]=="user" and bool(messages[-1]["content"].strip()),"LAST_USER_MESSAGE")
    try:total=sum(len(m["content"].encode("utf-8")) for m in messages)
    except UnicodeError:raise Hold("MESSAGE_ENCODING") from None
    require(total<=16000,"MESSAGE_LIMIT")
    body=json.dumps({"model":"fu-ephemeral","fu_retention":"NONE",
        "messages":messages,"stream":False},ensure_ascii=False,separators=(",",":")).encode("utf-8")
    require(len(body)<=131072,"BODY_LIMIT")
    return body

def verify(raw,messages):
    require(0<len(raw)<=MAX_REPLY,"RESPONSE_LIMIT")
    try:
        x=json.loads(raw.decode("utf-8"),object_pairs_hook=unique,parse_constant=bad_constant)
        require(type(x) is dict and x.get("object")=="chat.completion" and x.get("model")=="fu","RESPONSE_SHAPE")
        choices=x["choices"]
        require(type(choices) is list and len(choices)==1 and type(choices[0]) is dict and
            type(choices[0].get("index")) is int and choices[0]["index"]==0 and
            choices[0].get("finish_reason")=="stop","RESPONSE_CHOICES")
        msg=choices[0]["message"]
        require(type(msg) is dict and msg.get("role")=="assistant" and type(msg.get("content")) is str,"RESPONSE_MESSAGE")
        reply=msg["content"];w=x["fu_receipt"]
        expected={"schema":"CoCivium.FU.RequestObservation.R0",
            "requested_retention":"NONE","state":"RESPONSE_ONLY_NOT_PERSISTED_BY_THIS_ROUTE",
            "fu_memory":"NOT_READ_OR_WRITTEN_BY_THIS_ROUTE","backend_retention":"UNKNOWN",
            "authority":"NONE","receiver_ack":False,"prompt_projection_sha256":projection(messages),
            "response_sha256":sha(reply.encode("utf-8"))}
        require(type(w) is dict and set(w)==set(expected)|{"model"} and
                type(w.get("model")) is str and bool(w["model"].strip()),"WITNESS_SHAPE")
        require(all(type(w[k]) is type(v) and w[k]==v for k,v in expected.items()),"WITNESS_MISMATCH")
    except Hold:raise
    except (ValueError,TypeError,KeyError,IndexError,UnicodeError,RecursionError):
        raise Hold("INVALID_RESPONSE") from None
    return {"state":"RESPONSE_WITNESS_CONSISTENT","reply":reply,"fu_receipt":w,
            "backend_retention":"UNKNOWN","server_claim_independently_verified":False,
            "unique_attempt_identity_verified":False,"authority":"NONE","receiver_ack":False,
            "retry_authorized":False}

def submit(messages,*,explicit=False,port,timeout=30):
    body=request_body(messages,explicit)
    sent=json.loads(body)["messages"]
    require(type(port) is int and 1<=port<=65535,"LOOPBACK_PORT")
    require(type(timeout) in (int,float) and 0<timeout<=120,"TIMEOUT_RANGE")
    conn=http.client.HTTPConnection("127.0.0.1",port,timeout=timeout)
    try:
        conn.request("POST",ROUTE,body=body,headers={"Content-Type":"application/json","Accept":"application/json"})
        resp=conn.getresponse()
        require(resp.status==200,"DEDICATED_ROUTE_HELD_HTTP_"+str(resp.status))
        require(resp.getheader("Content-Type","").split(";",1)[0].strip().lower()=="application/json","RESPONSE_MEDIA_TYPE")
        return verify(resp.read(MAX_REPLY+1),sent)
    except (OSError,http.client.HTTPException):
        raise Hold("OUTCOME_UNKNOWN_NO_RETRY") from None
    finally:conn.close()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--no-fu-memory",action="store_true",help="Explicitly select the dedicated route; backend retention UNKNOWN")
    p.add_argument("--port",type=int,required=True,help="Explicit local candidate port")
    p.add_argument("--timeout",type=float,default=30)
    a=p.parse_args()
    if not a.no_fu_memory:
        print("HOLD: explicit --no-fu-memory is required; no request sent.",file=sys.stderr);return 2
    print("Dedicated FU route only; backend retention UNKNOWN. Stdout may be retained. No automatic retry.",file=sys.stderr)
    try:
        raw=sys.stdin.buffer.read(16001)
        require(len(raw)<=16000,"MESSAGE_LIMIT")
        print(json.dumps(submit([{"role":"user","content":raw.decode("utf-8")}],
            explicit=True,port=a.port,timeout=a.timeout),ensure_ascii=True,sort_keys=True))
        return 0
    except (Hold,UnicodeError) as e:
        print(json.dumps({"state":"HOLD","reason":str(e) if isinstance(e,Hold) else "MESSAGE_ENCODING",
            "retry_authorized":False,"authority":"NONE","receiver_ack":False,"backend_retention":"UNKNOWN"}))
        return 2
if __name__=="__main__":sys.exit(main())
