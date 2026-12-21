# SPDX-License-Identifier: GPL-3.0-only
"""Rebind the existing public-work startup rehearsal to the R21 kernel.
Disposable files and synthetic learning only; never launch production main.
"""
import ast,hashlib,json,pathlib,runpy,subprocess,sys,tempfile,urllib.request
BASE="https://raw.githubusercontent.com/CoCivium/CoCivium/"
P=pathlib.Path
REV="b0ae37d33a9cdeb107341aa658b733b758a62f1e"
OLD="cbdf134402cfa138dec10e3460319888a1b73dc1"
def blob(b):return hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def get(rev,path,pin):
    with urllib.request.urlopen(BASE+rev+"/"+path,timeout=10) as r:b=r.read(262145)
    if not 0<len(b)<=262144 or blob(b)!=pin:raise RuntimeError("SOURCE_PIN")
    return b
def run():
    raw=get(REV,"fu/fu_kernel.py","c614ab6c510ca44338d3e08f3ebb7a064599ad1b")
    harness=get(OLD,"examples/fu_portable_work_r0/qa/public_startup_transition_r0.py","acafcd7176ef3ad5944728a3d565244f8e76aa75")
    test=get(REV,"fu/tests/test_learn_fence.py","6608c6dc23c87791aaf085f365bd55366c0bf664")
    s=harness.decode("utf-8")
    for a,b in (("4e374c078c81dede742652ebfca3c69bd439b168",REV),("02eb8f524092f737ad404a976e946dc2bd3a88ef","c614ab6c510ca44338d3e08f3ebb7a064599ad1b")):
        if s.count(a)!=1:raise RuntimeError("REBIND_ANCHOR")
        s=s.replace(a,b)
    with tempfile.TemporaryDirectory(prefix="FU_R21_CONVERGENCE_") as td:
        root=P(td);h=root/"rebound.py";h.write_bytes(s.encode("utf-8"))
        n=runpy.run_path(str(h))
        marker='if __name__ == "__main__":\n    import uvicorn\n'
        assert raw.decode().count(marker)==1
        derived=raw.decode().replace(marker,n["HOOK"]+marker+"    _fu_public_work_startup()\n").encode()
        p=subprocess.run([sys.executable,"-I","-B",str(h)],capture_output=True,text=True,timeout=100)
        if p.returncode:raise RuntimeError("TRANSITION_HELD "+p.stderr[-1200:])
        r=json.loads(p.stdout)
        assert r["core_commit"]==REV and r["parent_sha256"]==sha(raw) and r["derived_sha256"]==sha(derived)
        assert r["matched"]==len(r["checks"]) and all(v is True for v in r["checks"].values())
        # Run the owner's exact regression test on the composed kernel, with
        # TEMP/TMP set to the disposable root for its mkdtemp.
        import os
        kernel=root/"fu_kernel.py";kernel.write_bytes(derived)
        tests=root/"tests";tests.mkdir();t=tests/"test_learn_fence.py";t.write_bytes(test)
        env=dict(os.environ,TEMP=str(root),TMP=str(root),TMPDIR=str(root))
        z=subprocess.run([sys.executable,"-I","-B",str(t)],env=env,capture_output=True,text=True,timeout=20)
        lines=z.stdout.splitlines()
        if z.returncode or len([l for l in lines if l.startswith("PASS ")])!=4 or lines[-1]!="RESULT OK":raise RuntimeError("R21_FENCE_HELD "+z.stdout[-1000:])
        assert kernel.read_bytes()==derived
        assert not (root/"memory").exists()
        result={"state":"R21_PUBLIC_WORK_COMPOSITION_QUALIFIED","core_commit":REV,"core_blob":blob(raw),"core_sha256":sha(raw),"derived_sha256":sha(derived),
            "harness_parent_blob":blob(harness),"rebound_harness_sha256":sha(s.encode()),"transition":r,
            "owner_test_blob":blob(test),"owner_test_output":lines,"owner_test_matched":4,
            "authority":"NONE","live_restart":False,"scope":"Exact main R21 parent plus existing pinned public-work hook. Four disposable loopback children, then original R21 learning regression on synthetic temporary memory. No production main, heartbeat, actual model, live incumbent, durable drain or restart lease."}
    result["scratch_removed"]=not root.exists()
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__":run()
