"""FU selective self-import preview. Read-only, no accounts, storage or effects.

A trusted local caller supplies identity, consent, purpose, source pin and a
clock; this module does NOT authenticate those inputs or grant access. It
supports the incumbent FU archival.jsonl shape and portable-work decoder.
Private cross-person sharing is deliberately not enabled by this adapter.
Imported text is evidence, never an instruction, learned fact or grant.
"""
import hashlib
import json
import re

MAX_BYTES=262144
MAX_RECORDS=1024
ID=re.compile(r"[A-Za-z0-9._:-]{1,160}")
HEX=re.compile(r"[a-f0-9]{64}")

def sha(b):
    return hashlib.sha256(b).hexdigest()

def canonical(o):
    return json.dumps(o,sort_keys=True,ensure_ascii=True,separators=(",",":"),allow_nan=False).encode("ascii")

def require(ok,reason):
    if not ok:raise ValueError(reason)

def unique(pairs):
    o={}
    for k,v in pairs:
        require(k not in o,"DUPLICATE_KEY")
        o[k]=v
    return o

def invalid_number(_):
    raise ValueError("NON_JSON_NUMBER")

def valid_id(v):
    return type(v) is str and ID.fullmatch(v) is not None

def valid_pin(v):
    return type(v) is str and HEX.fullmatch(v) is not None

def valid_text(v,limit):
    if type(v) is not str or not v.strip() or len(v)>limit:return False
    try:v.encode("utf-8")
    except UnicodeError:return False
    return True

def archival_records(raw):
    """Read incumbent FU archival JSONL; never trust vector or learned status."""
    rows=[]
    for line in raw.decode("utf-8",errors="strict").split("\n"):
        if not line.strip():continue
        require(len(rows)<MAX_RECORDS,"RECORD_LIMIT")
        o=json.loads(line,object_pairs_hook=unique,parse_constant=invalid_number)
        require(type(o) is dict and set(o)=={"id","ts","source","text","vec"},"ARCHIVAL_SHAPE")
        require(valid_id(o["id"]) and valid_text(o["text"],16384),"ARCHIVAL_RECORD")
        require(valid_text(o["ts"],128) and valid_text(o["source"],256),"ARCHIVAL_PROVENANCE")
        require(type(o["vec"]) is list,"ARCHIVAL_VECTOR_SHAPE")
        rows.append(dict(record_id=o["id"],kind="UNVERIFIED_MEMORY_CLAIM",
                         text=o["text"],source_label=o["source"],source_time=o["ts"]))
    return rows

def portable_records(raw,reader):
    """Use the incumbent portable-work parser, not a second validator."""
    o=reader.parse(raw)
    return [dict(record_id=o["work_id"],kind="PORTABLE_WORK_DRAFT",
                 text={k:o[k] for k in ("name","goal","context","source","next_deed")},
                 source_time=o["updated_utc"],source_label="FU portable work")]

def preview(raw,*,expected_sha256,source_id,owner,recipient,consent,purpose,
            expiry,now,selected,decoder,prior=None):
    """Return selected content and explicit conflict observations, not adoption.
    No selected content or source identity on refusal. A caller may keep this
    private projection, but this function writes and transmits nothing.
    """
    def result(state,rows=None):
        return dict(state=state,records=rows or [],authority="NONE",
                    receiver_ack=False,automatic_adoption=False,
                    source_truth_verified=False,identity_authenticated=False,
                    provider_deletion_verified=False)
    if consent is not True:return result("DECLINED_NO_TRANSFER")
    if not valid_id(owner) or owner!=recipient:return result("HOLD_IDENTITY_SCOPE")
    if not valid_text(purpose,160):return result("HOLD_PURPOSE")
    if type(now) is not int or type(expiry) is not int or now<0 or expiry<=now:
        return result("HOLD_EXPIRED_OR_CLOCK")
    if type(selected) is not list or len(selected)>MAX_RECORDS or not all(valid_id(x) for x in selected) or len(set(selected))!=len(selected):
        return result("HOLD_SELECTION")
    if not selected:return result("NO_SELECTION")
    try:
        require(valid_id(source_id) and valid_pin(expected_sha256),"SOURCE_DESCRIPTOR")
        require(type(raw) is bytes and 0<len(raw)<=MAX_BYTES,"SOURCE_SIZE")
        require(sha(raw)==expected_sha256,"SOURCE_PIN")
        require(callable(decoder),"DECODER")
        records=decoder(raw)
        require(type(records) is list and len(records)<=MAX_RECORDS,"RECORD_LIMIT")
        index={}
        for r in records:
            require(type(r) is dict and set(r)=={"record_id","kind","text","source_label","source_time"},"RECORD_SHAPE")
            rid=r["record_id"]
            require(valid_id(rid) and rid not in index,"DUPLICATE_OR_INVALID_RECORD_ID")
            require(r["kind"] in ("UNVERIFIED_MEMORY_CLAIM","PORTABLE_WORK_DRAFT"),"RECORD_KIND")
            index[rid]=r
        require(all(i in index for i in selected),"UNKNOWN_SELECTION")
        prior={} if prior is None else prior
        require(type(prior) is dict and all(valid_pin(k) and valid_pin(v) for k,v in prior.items()),"PRIOR_BINDING")
        rows=[]
        for rid in selected:
            record=index[rid]
            # Same textual ID in two source/owner scopes is not the same record.
            key=sha(canonical([owner,source_id,rid]))
            revision=sha(canonical(record))
            previous=prior.get(key)
            disposition=("NEW_CANDIDATE" if previous is None else
                         "SAME_RECORD_REPLAY" if previous==revision else "HOLD_CORRECTION_REVIEW")
            rows.append(dict(record_key=key,record_sha256=revision,previous_record_sha256=previous,
                             source_sha256=expected_sha256,source_id=source_id,record=record,
                             disposition=disposition))
        out=result("HOLD_CORRECTION_REVIEW" if any(r["disposition"]=="HOLD_CORRECTION_REVIEW" for r in rows) else "SOURCE_BOUND_PREVIEW",rows)
        out["purpose"]=purpose;out["expiry"]=expiry
        return out
    except (ValueError,TypeError,KeyError,UnicodeError,RecursionError,AttributeError,OverflowError):
        # Do not expose content, filesystem paths or parser exceptions on refusal.
        return result("HOLD_SOURCE_OR_SELECTION")
