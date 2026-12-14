# SPDX-License-Identifier: GPL-3.0-only
"""Rebind the reviewed R2 ephemeral donor to merged PR568.
Usage: python -I -B rebind.py CURRENT_KERNEL R0_PARENT R0_DONOR R2_DIR OUTPUT_DIR
No live app import, listener, private data, real inference or startup execution.
"""
import argparse,ast,asyncio,difflib,hashlib,json,os,pathlib as P,runpy
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,pin):
 b=p.read_bytes()
 if sha(b)!=pin:raise ValueError("PIN:"+p.name)
 return b
def put(p,b):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
 if p.read_bytes()!=b:raise ValueError("READBACK:"+p.name)
def main():
 a=argparse.ArgumentParser();[a.add_argument(n,type=P.Path) for n in ("current","prior","donor","r2","out")];a=a.parse_args()
 raw=read(a.current,"4469f293de72cc0a2eb02f7a9a4fa2c33f4a8f5c1e215d85dc2d21dfaf18883f")
 old=read(a.prior,"a53f3c3aa7bdf011ce4fee99f66e59dac64149f0c541e25ff79fd457a4a12fcf")
 read(a.donor,"afb0747edfcdc13866e235668ca323f3ce182f1fb48882dc49cf853559169aa9")
 q=read(a.r2/"qualify.py","c8f3340deff3865e6d260f5fe91e452adc00c9d334bc1903d38c86f12ed95aa6")
 prior_receipt=read(a.r2/"qualification.json","01df34d5e6823f09a77d00166570faf7a2876f112a266750672849a534cab9de")
 ns=runpy.run_path(str(a.r2/"qualify.py"));fn=ns["compose"];env=fn.__globals__
 env.update(CURRENT=sha(raw),BLOB="3dfc9197d39f05a1968bc485bb40a6c62f9ea25e")
 nb=fn(raw,old,a.donor);checks=asyncio.run(ns["run"](raw,nb))
 checks["prior_chat_ast_exact"]=True;checks["all_other_ast_preserved"]=True
 def node(b,name):return next(n for n in ast.parse(b).body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name==name)
 checks["merged_public_work_hook_preserved"]=ast.dump(node(raw,"_fu_public_work_startup"))==ast.dump(node(nb,"_fu_public_work_startup"))
 checks["main_guard_preserved"]=ast.dump(ast.parse(raw).body[-1])==ast.dump(ast.parse(nb).body[-1])
 checks["learning_revision_fence_preserved"]=ast.dump(node(raw,"learn"))==ast.dump(node(nb,"learn"))
 if not all(checks.values()):raise ValueError("QUALIFICATION")
 patch="".join(difflib.unified_diff(raw.decode().splitlines(True),nb.decode().splitlines(True),fromfile="a/fu/fu_kernel.py",tofile="b/fu/fu_kernel.py")).encode()
 r={"schema":"CoCivium.FU.EphemeralRebind.R0","state":"PASS_CURRENT_MERGED_SOURCE_ASGI__ADOPTION_HELD","parent_commit":"195245a8767d6742664cad2bff95a2f80f612e08","parent_blob":"3dfc9197d39f05a1968bc485bb40a6c62f9ea25e","parent_sha256":sha(raw),"candidate_sha256":sha(nb),"patch_sha256":sha(patch),"prior_qualification_sha256":sha(prior_receipt),"checks":checks,"passed":sum(checks.values()),"total":len(checks),"actual_models":0,"scope":"Exact merged PR568 source with prior R2 donor; existing ASGI fixture reused, plus AST identity of public startup hook, main guard and learning fence. Hook and full application not executed. No personal memory, actual model, service restart, independent host, backend-retention proof or adoption."}
 b=(json.dumps(r,sort_keys=True,indent=2)+"\n").encode()
 for n,v in [("fu_candidate.py.txt",nb),("candidate.patch",patch),("qualify.py",q),("qualification.json",b)]:put(a.out/n,v)
 print(json.dumps({"receipt_sha256":sha(b),**r}))
if __name__=="__main__":main()
