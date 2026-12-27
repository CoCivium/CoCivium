#!/usr/bin/env python3
"""Read-only paired-artifact cold recovery for synthetic FU/DTI R0.

No deletion, overwrite, trust promotion, or repair is performed. Two-file
writes are NOT atomic; a packet with no receipt is an orphan (HOLD).
The receipt and packet are self-authored; hash consistency is not an
independent signature, receiver ACK, or third-party certification.
"""
from __future__ import annotations
import argparse,json,sys
from pathlib import Path
import fu_dti_quarantine_r0 as q

PAIRED="PASS_PAIRED_BYTES_VERIFIED_LOCAL_NO_AUTHORITY"
UNPAIRED="HOLD_UNPAIRED_OR_INCOMPLETE_TRANSACTION"
MISMATCH="HOLD_RECEIPT_OR_OBJECT_MISMATCH"
ERROR="HOLD_INVALID_OR_UNREADABLE_OBJECT"
SCHEMA="CoCivium.FU.DTI.SyntheticProbeReceipt.R0"
QUARANTINE_KEYS={"schema","mode","state","source_sha256","packet_sha256",
 "message_count","identity_count","source_git_blob_sha1","execution",
 "authority","consent","network","nonclaims"}
RESTORE_KEYS=QUARANTINE_KEYS|{"restored_sha256"}
EXPECTED={
 "schema":SCHEMA,"execution":"NOT_EXECUTED","authority":"NONE",
 "consent":False,"network":"NOT_USED","source_git_blob_sha1":q.DTI_GIT_BLOB,
 "nonclaims":q.NONCLAIMS
}
def check_pair(source:Path,packet_file:Path,receipt_file:Path,mode:str,restored:Path|None):
    paths={"packet":packet_file,"receipt":receipt_file}
    if mode=="restore":
        if restored is None:raise q.Hold("RESTORED_PATH_REQUIRED")
        paths["restored"]=restored
    for k,p in paths.items():
        if not p.is_file():
            return {"state":UNPAIRED,"missing":k,"mode":mode,"no_effect":True}
        if p.is_symlink():return {"state":ERROR,"reason":"SYMLINK_HELD","mode":mode,"no_effect":True}
    try:
        source_meta=q.validate_source(source)
        packet_bytes=packet_file.read_bytes()
        if len(packet_bytes)>q.MAX_SOURCE_BYTES*2:raise q.Hold("PACKET_TOO_BIG")
        packet=q.parse_json(packet_bytes)
        raw=q.reexport(packet,source_meta)
        receipt_bytes=receipt_file.read_bytes()
        if len(receipt_bytes)>q.MAX_SOURCE_BYTES:raise q.Hold("RECEIPT_TOO_BIG")
        rec=q.parse_json(receipt_bytes)
        required=QUARANTINE_KEYS if mode=="quarantine" else RESTORE_KEYS
        if type(rec) is not dict or set(rec)!=required:
            raise q.Hold("RECEIPT_KEYS_CHANGED")
        for k,want in EXPECTED.items():
            if rec.get(k)!=want or type(rec.get(k)) is not type(want):
                raise q.Hold("RECEIPT_AUTHORITY_OR_SCHEMA_DRIFT:"+k)
        if rec["mode"]!=mode.upper() or rec["state"]!=(
             "PASS_SYNTHETIC_QUARANTINE" if mode=="quarantine"
             else "PASS_SYNTHETIC_BYTE_EXACT_RESTORE"):
            raise q.Hold("RECEIPT_MODE_OR_STATUS_DRIFT")
        if rec["packet_sha256"]!=q.sha(packet_bytes):
            raise q.Hold("PACKET_RECEIPT_HASH_MISMATCH")
        if rec["source_sha256"]!=q.sha(raw):
            raise q.Hold("ORIGINAL_BYTES_HASH_MISMATCH")
        if type(rec["message_count"]) is not int or type(rec["identity_count"]) is not int or (
             rec["message_count"]!=packet["message_count"] or
             rec["identity_count"]!=packet["identity_count"]):
            raise q.Hold("RECEIPT_COUNT_MISMATCH")
        if mode=="restore":
            back=restored.read_bytes()
            if back!=raw or rec["restored_sha256"]!=q.sha(back):
                raise q.Hold("RESTORE_BYTES_HASH_MISMATCH")
        return {"state":PAIRED,"mode":mode,"no_effect":True,
          "source_sha256":q.sha(raw),"packet_sha256":q.sha(packet_bytes),
          "receipt_sha256":q.sha(receipt_bytes),"message_count":packet["message_count"],
          "authority":"NONE","consent":False,"receiver_ack":False,
          "external_receiver":"UNPROVEN","execution":"NOT_EXECUTED",
          "limitations":"LOCAL_SELF_AUTHORED_BYTES_NOT_INDEPENDENT_SIGNATURE"}
    except (q.Hold,ValueError,UnicodeError,OSError,KeyError,TypeError) as e:
        return {"state":MISMATCH,"mode":mode,"reason":str(e)[:180],"no_effect":True}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema",required=True,type=Path)
    parser.add_argument("--packet",required=True,type=Path)
    parser.add_argument("--receipt",required=True,type=Path)
    parser.add_argument("--mode",required=True,choices=["quarantine","restore"])
    parser.add_argument("--restored",type=Path)
    args=parser.parse_args()
    r=check_pair(args.schema,args.packet,args.receipt,args.mode,args.restored)
    print(json.dumps(r,sort_keys=True))
    return 0 if r["state"]==PAIRED else 2
if __name__=="__main__":
    try:sys.exit(main())
    except Exception as e:
        print(json.dumps({"state":ERROR,"reason":str(e)[:180],"no_effect":True}))
        sys.exit(2)
