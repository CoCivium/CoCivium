#!/usr/bin/env python3
"""Fetch ONLY the pinned public DTI JSON Schema, on explicit --online.
No real participant data, credentials, arbitrary URL input or executable effects.
"""
from pathlib import Path
import argparse,hashlib,json,sys,urllib.request
from fu_dti_quarantine_r0 import DTI_GIT_BLOB,DTI_GIT_COMMIT,gitblob,Hold

URL="https://raw.githubusercontent.com/dtinit/schema-refs/"+DTI_GIT_COMMIT+"/dti/ai-conversation.json"
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--online",action="store_true",required=True)
 p.add_argument("--out",type=Path,required=True)
 args=p.parse_args()
 if not args.online:raise Hold("EXPLICIT_PUBLIC_NETWORK_FLAG_REQUIRED")
 if args.out.exists():raise Hold("DEST_ALREADY_EXISTS_NO_CLOBBER")
 request=urllib.request.Request(URL,headers={"User-Agent":"CoCivium-Synthetic-DTI-PinnedSource-R0"})
 with urllib.request.urlopen(request,timeout=15) as response:
  source=response.read(8193)
 if len(source)>8192:raise Hold("PINNED_SOURCE_TOO_LARGE")
 if gitblob(source)!=DTI_GIT_BLOB:raise Hold("PUBLIC_SOURCE_GIT_BLOB_MISMATCH")
 args.out.parent.mkdir(parents=True,exist_ok=True)
 with args.out.open("xb") as file:file.write(source)
 if args.out.read_bytes()!=source:raise Hold("SOURCE_FILE_READBACK_MISMATCH")
 print(json.dumps({"state":"PASS_PINNED_PUBLIC_SCHEMA_FETCH",
  "source_url":URL,"blob_sha1":DTI_GIT_BLOB,"sha256":hashlib.sha256(source).hexdigest(),
  "bytes":len(source),"network":"EXPLICIT_PUBLIC_GITHUB_ONLY",
  "no_user_data":True,"not_schema_implementation":True},sort_keys=True))
if __name__=="__main__":
 try:sys.exit(main())
 except (Hold,OSError,ValueError) as e:
  print("HOLD:"+str(e),file=sys.stderr);sys.exit(2)
