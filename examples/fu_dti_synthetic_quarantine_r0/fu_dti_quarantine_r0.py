#!/usr/bin/env python3
"""DTI AI Conversation synthetic quarantine R0. Standard library, zero network.
NOT an importer for real conversations, FU work, authority or credentials.

The DTI JSON Schema is validated only as a PINNED SOURCE IDENTITY; the
conservative synthetic profile below is a deliberately stricter subset,
NOT a general-purpose JSON Schema 2020-12 implementation.
"""
from __future__ import annotations
import argparse,base64,hashlib,json,re,sys
from datetime import datetime,timezone
from pathlib import Path

DTI_GIT_COMMIT="73b687c8e9707fe50aff49c278b9f0ccdbc0300b"
DTI_GIT_BLOB="02bcf48ecc4d412fa27bbaab4af45f886db791be"
DTI_SOURCE="https://github.com/dtinit/schema-refs/blob/"+DTI_GIT_COMMIT+"/dti/ai-conversation.json"
SOURCE_CREATED_BY="CoCivium Synthetic DTI Probe"
PROFILE="CoCivium.FU.DTI.SyntheticQuarantineProfile.R0"
PACKET_SCHEMA="CoCivium.FU.DTI.QuarantinedBytes.R0"
MAX_SOURCE_BYTES=65536
TIMESTAMP=re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?(?:Z|[+-]\d{2}:\d{2})$")
IDENTIFIER=re.compile(r"^synthetic-[a-z0-9-]{1,30}@example\.invalid$")
KEYS={"details","identifiers","messages"}
DETAIL_KEYS={"createdBy","createdAt","startTime","endTime","modality"}  # pagination is HELD
PERSON_KEYS={"name","type","identifier"}
MESSAGE_KEYS={"text","sentAt","sender","channel"}
NONCLAIMS=[
 "NOT_A_DTI_COMPLIANCE_CERTIFICATION",
 "NO_REAL_PARTICIPANT_DATA",
 "NO_NETWORK_OR_PAGINATION_FETCH",
 "NO_CONVERSATION_TO_FU_WORK_MAPPING",
 "NO_INSTRUCTIONS_EXECUTED",
 "NO_AUTHORITY_CONSENT_OR_RECEIVER_ACK",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_PRODUCT_RELEASE",
]
class Hold(ValueError):pass

def sha(b:bytes)->str:return hashlib.sha256(b).hexdigest()
def gitblob(b:bytes)->str:return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def unique_keys(pairs):
    d={}
    for k,v in pairs:
        if k in d:raise Hold("DUPLICATE_JSON_KEY")
        d[k]=v
    return d
def parse_json(data:bytes):
    if len(data)>MAX_SOURCE_BYTES*2:raise Hold("OVERSIZE_JSON")
    try:return json.loads(data.decode("utf8"),object_pairs_hook=unique_keys,
        parse_constant=lambda _: (_ for _ in ()).throw(Hold("NON_JSON_CONSTANT")))
    except (UnicodeError,json.JSONDecodeError) as e:raise Hold("NOT_VALID_UTF8_JSON") from e
def exact_keys(obj, required, allowed, label):
    if not isinstance(obj,dict):raise Hold("NOT_OBJECT:"+label)
    if not required.issubset(obj):raise Hold("MISSING_REQUIRED:"+label)
    if set(obj)-allowed:raise Hold("UNKNOWN_FIELD:"+label)
def timepoint(value):
    if not isinstance(value,str) or not TIMESTAMP.fullmatch(value):
        raise Hold("DATE_NOT_RFC3339_OFFSET")
    try:
        v=datetime.fromisoformat(value.replace("Z","+00:00"))
    except ValueError as e:raise Hold("DATE_INVALID") from e
    if v.tzinfo is None or v.utcoffset() is None:raise Hold("DATE_NO_OFFSET")
    return v.astimezone(timezone.utc)
def validate_source(schema_file:Path):
    b=schema_file.read_bytes()
    if gitblob(b)!=DTI_GIT_BLOB:raise Hold("DTI_SOURCE_BLOB_PIN_DRIFT")
    s=parse_json(b)
    if s.get("$id")!="https://id.schemas.pub/o/DTI/ai-personal-history":
        raise Hold("DTI_SOURCE_SCHEMA_ID_DRIFT")
    if s.get("$schema")!="https://json-schema.org/draft/2020-12/schema":
        raise Hold("DTI_SOURCE_DIALECT_DRIFT")
    if s.get("required")!=["details","identifiers"]:
        raise Hold("DTI_SOURCE_TOP_LEVEL_DRIFT")
    p=s.get("properties",{})
    if p.get("messages",{}).get("minItems")!=1 or p.get("details",{}).get("properties",{}).get("nextPage",{}).get("pattern")!="^http":
        raise Hold("DTI_SOURCE_EXPECTED_SHAPE_DRIFT")
    return {"git_blob_sha1":DTI_GIT_BLOB,"source_sha256":sha(b),"pinned_commit":DTI_GIT_COMMIT}

def validate_synthetic_profile(raw:bytes):
    if len(raw)>MAX_SOURCE_BYTES:raise Hold("SOURCE_TOO_LARGE")
    obj=parse_json(raw)
    exact_keys(obj,KEYS,KEYS,"conversation")
    d=obj["details"]
    exact_keys(d,{"createdBy","createdAt","startTime","endTime"},DETAIL_KEYS,"details")
    if d["createdBy"]!=SOURCE_CREATED_BY:raise Hold("REAL_OR_UNKNOWN_CREATED_BY")
    if d.get("modality","text")!="text":raise Hold("NON_TEXT_MODALITY")
    start=timepoint(d["startTime"]);end=timepoint(d["endTime"])
    timepoint(d["createdAt"])
    if start>end:raise Hold("START_AFTER_END")
    identities=obj["identifiers"]
    if not isinstance(identities,list) or not (1<=len(identities)<=8):
        raise Hold("IDENTIFIERS_REQUIRED_1_TO_8")
    known=set()
    for i,x in enumerate(identities):
        exact_keys(x,{"name","identifier","type"},PERSON_KEYS,f"identifier_{i}")
        if x["type"]!="email" or not isinstance(x["name"],str) or not x["name"].startswith("Synthetic "):
            raise Hold("IDENTITY_NOT_SYNTHETIC")
        email=x["identifier"]
        if not isinstance(email,str) or not IDENTIFIER.fullmatch(email):
            raise Hold("REAL_OR_UNKNOWN_EMAIL")
        if email in known:raise Hold("DUPLICATE_IDENTITY")
        known.add(email)
    messages=obj["messages"]
    if not isinstance(messages,list) or not (1<=len(messages)<=50):
        raise Hold("MESSAGES_REQUIRED_1_TO_50")
    prev=None
    for i,m in enumerate(messages):
        exact_keys(m,{"text","sentAt","sender"},MESSAGE_KEYS,f"message_{i}")
        if not isinstance(m["text"],str) or len(m["text"])>4096:
            raise Hold("MESSAGE_TEXT_UNSUPPORTED")
        if not isinstance(m["sender"],str) or m["sender"] not in (known|{"AI"}):
            raise Hold("SENDER_NOT_DECLARED")
        if m.get("channel","Web")!="Web":raise Hold("UNKNOWN_CHANNEL")
        t=timepoint(m["sentAt"])
        if t<start or t>end:raise Hold("MESSAGE_OUTSIDE_DECLARED_WINDOW")
        if prev is not None and t<prev:raise Hold("OUT_OF_ORDER_MESSAGE")
        prev=t
    return {"messages":len(messages),"identifiers":len(identities),
        "span_start":d["startTime"],"span_end":d["endTime"]}

def assert_no_authority(packet):
    if packet.get("schema")!=PACKET_SCHEMA:raise Hold("PACKET_SCHEMA_UNEXPECTED")
    fixed={"source_kind":"SYNTHETIC_DTI_CONVERSATION",
     "state":"QUARANTINED_NOT_IMPORTED","consent":False,"authority":"NONE",
     "receiver_ack":False,"execution":"NOT_EXECUTED","fu_work_mapping":"NONE",
     "network":"NOT_USED","pagination_followed":False,"synthetic_only":True}
    expected_fields={
        "schema","profile","source_kind","source_schema","source_schema_sha256",
        "source_schema_git_blob_sha1","source_schema_commit","source_json_sha256",
        "raw_bytes_base64","message_count","identity_count","state","consent",
        "authority","receiver_ack","execution","fu_work_mapping","network",
        "pagination_followed","synthetic_only","nonclaims"}
    if set(packet)!=expected_fields:raise Hold("PACKET_EXTRA_OR_MISSING_FIELDS")
    for k,want in fixed.items():
        actual=packet.get(k)
        if actual!=want or type(actual) is not type(want):
            raise Hold("AUTHORITY_OR_EFFECT_METADATA_DRIFT:"+k)

def build_packet(raw,src_info):
    profile=validate_synthetic_profile(raw)
    packet={
        "schema":PACKET_SCHEMA,
        "profile":PROFILE,
        "source_kind":"SYNTHETIC_DTI_CONVERSATION",
        "source_schema":DTI_SOURCE,
        "source_schema_sha256":src_info["source_sha256"],
        "source_schema_git_blob_sha1":DTI_GIT_BLOB,
        "source_schema_commit":DTI_GIT_COMMIT,
        "source_json_sha256":sha(raw),
        "raw_bytes_base64":base64.b64encode(raw).decode("ascii"),
        "message_count":profile["messages"],"identity_count":profile["identifiers"],
        "state":"QUARANTINED_NOT_IMPORTED","consent":False,"authority":"NONE",
        "receiver_ack":False,"execution":"NOT_EXECUTED","fu_work_mapping":"NONE",
        "network":"NOT_USED","pagination_followed":False,"synthetic_only":True,
        "nonclaims":NONCLAIMS
    }
    assert_no_authority(packet)
    return packet

def reexport(packet,src_info):
    assert_no_authority(packet)
    if packet.get("source_schema_sha256")!=src_info["source_sha256"] or packet.get("source_schema_commit")!=DTI_GIT_COMMIT or packet.get("source_schema_git_blob_sha1")!=DTI_GIT_BLOB:
        raise Hold("SOURCE_SCHEMA_PIN_MISMATCH")
    if packet.get("profile")!=PROFILE or packet.get("source_schema")!=DTI_SOURCE:
        raise Hold("PROFILE_OR_SCHEMA_LINK_DRIFT")
    encoded=packet.get("raw_bytes_base64")
    if not isinstance(encoded,str) or len(encoded)>MAX_SOURCE_BYTES*2:
        raise Hold("BASE64_SOURCE_MISSING_OR_LARGE")
    try:raw=base64.b64decode(encoded,validate=True)
    except (ValueError,base64.binascii.Error) as e:raise Hold("BASE64_INVALID") from e
    if sha(raw)!=packet.get("source_json_sha256"):raise Hold("SOURCE_BYTES_HASH_MISMATCH")
    meta=validate_synthetic_profile(raw)
    if type(packet.get("message_count")) is not int or type(packet.get("identity_count")) is not int or packet["message_count"]!=meta["messages"] or packet["identity_count"]!=meta["identifiers"]:
        raise Hold("METADATA_COUNT_MISMATCH")
    if packet.get("nonclaims")!=NONCLAIMS:raise Hold("NONCLAIM_REMOVED")
    return raw

def json_bytes(obj):return (json.dumps(obj,sort_keys=True,ensure_ascii=True,indent=2)+"\n").encode("utf8")
def exclusive(path:Path,data:bytes):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("xb") as f:f.write(data)
    if path.read_bytes()!=data:raise Hold("EXCLUSIVE_WRITE_READBACK_FAILED")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema",type=Path,required=True,help="local exact pinned source JSON, never fetched automatically")
    parser.add_argument("--synthetic-only",action="store_true",required=True)
    sub=parser.add_subparsers(dest="mode",required=True)
    inspect=sub.add_parser("quarantine")
    inspect.add_argument("--input",type=Path,required=True)
    inspect.add_argument("--packet",type=Path,required=True)
    inspect.add_argument("--receipt",type=Path,required=True)
    restore=sub.add_parser("restore")
    restore.add_argument("--packet",type=Path,required=True)
    restore.add_argument("--output",type=Path,required=True)
    restore.add_argument("--receipt",type=Path,required=True)
    args=parser.parse_args()
    if not args.synthetic_only:raise Hold("SYNTHETIC_EXPLICIT_FLAG_REQUIRED")
    if args.mode=="quarantine" and (args.packet.exists() or args.receipt.exists()):
        raise Hold("OUTPUT_ALREADY_EXISTS_NO_CLOBBER")
    if args.mode=="restore" and (args.output.exists() or args.receipt.exists()):
        raise Hold("OUTPUT_ALREADY_EXISTS_NO_CLOBBER")
    src=validate_source(args.schema)
    if args.mode=="quarantine":
        raw=args.input.read_bytes()
        packet=build_packet(raw,src)
        out=json_bytes(packet)
        exclusive(args.packet,out)
        receipt={"schema":"CoCivium.FU.DTI.SyntheticProbeReceipt.R0",
         "mode":"QUARANTINE","state":"PASS_SYNTHETIC_QUARANTINE",
         "source_sha256":sha(raw),"packet_sha256":sha(out),
         "message_count":packet["message_count"],"identity_count":packet["identity_count"],
         "source_git_blob_sha1":DTI_GIT_BLOB,"execution":"NOT_EXECUTED",
         "authority":"NONE","consent":False,"network":"NOT_USED",
         "nonclaims":NONCLAIMS}
    else:
        raw_packet=args.packet.read_bytes()
        packet=parse_json(raw_packet)
        raw=reexport(packet,src)
        exclusive(args.output,raw)
        receipt={"schema":"CoCivium.FU.DTI.SyntheticProbeReceipt.R0",
         "mode":"RESTORE","state":"PASS_SYNTHETIC_BYTE_EXACT_RESTORE",
         "source_sha256":sha(raw),"packet_sha256":sha(raw_packet),
         "restored_sha256":sha(args.output.read_bytes()),
         "message_count":packet["message_count"],"identity_count":packet["identity_count"],
         "source_git_blob_sha1":DTI_GIT_BLOB,
         "execution":"NOT_EXECUTED","authority":"NONE","consent":False,
         "network":"NOT_USED","nonclaims":NONCLAIMS}
    receipt_bytes=json_bytes(receipt)
    exclusive(args.receipt,receipt_bytes)
    print(json.dumps({"state":receipt["state"],"mode":args.mode,
         "sha256":receipt["source_sha256"],"receipt_sha256":sha(receipt_bytes),
         "messages":receipt["message_count"],"network":receipt["network"],
         "authority":receipt["authority"]},sort_keys=True))
    return 0
if __name__=="__main__":
    try:sys.exit(main())
    except (Hold,FileNotFoundError,ValueError) as e:
        print("HOLD:"+str(e),file=sys.stderr)
        sys.exit(2)
