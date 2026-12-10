"""Reproduce the known-answer FU research exit qualification.
Supply the public PR57 test-kit and exact reviewed #82 export.py code block.
No network calls. The pinned generator runs only in a new temporary directory.
"""
import argparse
import copy
import hashlib
import json
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import types
from contextlib import closing
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
GENERATOR_SHA = "4b1a51f13f0ec436e1030e83cac435e61796dfc0d01f41b12b948e57e7e9fe79"
CASES = {
    "effects-action-id-reused-in-another-scope": (
        "ff2a541d942d897201d2a2f47dd080d4931df38e0977527326e205ccc9548a48",
        "2a938f1b9aa1d6d43ae32d4167e82f7f65e438771494a1895a8bf21e9ec2d9c3",
        "4203337c2a09e3e92681e57cff8d1527beb0910c444555ba54afc4f1f4834437"),
    "effects-receipt-delivered-twice": (
        "2d70c9c518a1f08df77ad4aa3d8fc3556f9a14fcda77d86edca1591898d5b5a7",
        "fa68225ebbb2f518c1b674d01f5605e8828e162dc846a62f174d40b3376d22da",
        "4203337c2a09e3e92681e57cff8d1527beb0910c444555ba54afc4f1f4834437"),
    "effects-receipt-missing": (
        "ae4f61fe06dd1b1a0e0b2c797f8f9fff814ced080e7fb15b0e3a634207412442",
        "fa68225ebbb2f518c1b674d01f5605e8828e162dc846a62f174d40b3376d22da",
        "69044eea73a345494b923d2d7b63da3197bd8989fb90d3e78866161ca6b2e47a"),
    "effects-ticket-id-changed": (
        "af20aa26fa47b1454906d4b28b8b32431bf97780c618982c369d5ca1a033accb",
        "fa68225ebbb2f518c1b674d01f5605e8828e162dc846a62f174d40b3376d22da",
        "bee6ee2b87baa8e6188f2e5f830041cecf4b28b4ec52819cdfa12e2df4befba8"),
}

def sha(b):
    return hashlib.sha256(b).hexdigest()

def check(ok, label):
    if not ok:
        raise RuntimeError(label)

def mod(name, path):
    m = types.ModuleType(name)
    m.__file__ = str(path)
    exec(compile(path.read_bytes(), str(path), "exec"), m.__dict__)
    return m

def run(*args):
    return subprocess.run([sys.executable, "-I", *map(str, args)],
                          capture_output=True, text=True, timeout=30)

def mapped(a):
    return {k: a[k] for k in ("action", "effect", "confirmed_tickets")}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--kit", required=True, type=Path)
    p.add_argument("--generator", required=True, type=Path)
    a = p.parse_args()
    gen = a.generator.read_bytes()
    check(sha(gen) == GENERATOR_SHA, "generator bytes not pinned; do not execute")
    source = ROOT / "fu_trace_lab.py"
    prior = ROOT / "baseline_reader_r0.py"
    check(sha(prior.read_bytes()) == "58ba4ac418b7cc6fd34b9f20fd4170c2d734e307e2b1867d5dbf6db63ea7eb28", "prior source mismatch")
    old, new = mod("prior", prior), mod("new", source)
    cases = []
    for name, pins in CASES.items():
        q = a.kit / "cases" / name
        rb, bb, eb = [ (q/n).read_bytes() for n in ("records.otlp.json","basis.json","expected.json")]
        check(tuple(map(sha,(rb,bb,eb))) == pins, "kit pin mismatch " + name)
        cases.append(("prior/"+name, rb, bb, json.loads(eb), "AAIF PR57 pinned kit"))
    rows, controls = [], []
    with tempfile.TemporaryDirectory(prefix="fu_exit_") as td:
        t = Path(td)
        g = t / "export.py"
        g.write_bytes(gen)
        z = run(g)
        check(z.returncode == 0, z.stderr)
        f = mod("external_generator", g)
        for q in sorted((t/"cases").iterdir()):
            cases.append(("new/"+q.name, (q/"records.otlp.json").read_bytes(),
                          (q/"basis.json").read_bytes(), json.loads((q/"expected.json").read_bytes()),
                          "AAIF #82 comment 7571852572"))
        with closing(sqlite3.connect(":memory:")) as db:
            driver, r = f.run_workflow(db)
            f.TICKET = "T-2048"
            p3 = dict(f.write_ticket(db, "P3", "create"))
        x = {"resourceSpans":[f.block("synthetic-test-driver", driver),
              f.block(f.SERVICE,[f.receipt_span(8,r["P2"]),f.receipt_span(9,p3)])]}
        for action, ids in (("P1",None),("P3",["T-2048"])):
            b = copy.deepcopy(f.QUESTION)
            b["evaluation_context"]["action"] = action
            cases.append(("new/other_action_"+action, new.encoded(x),new.encoded(b),
                          {"action":action,"effect":"confirmed" if ids else "unconfirmed","confirmed_tickets":ids},
                          "AAIF #82 comment 7585613060"))
        cold = t/"cold"
        cold.mkdir()
        shutil.copyfile(source,cold/source.name)
        for i,(name,rb,bb,expected,ref) in enumerate(cases):
            a = new.result_for(rb,bb)
            o = old.read(json.loads(rb),json.loads(bb)["evaluation_context"])
            old_result = {"action":o["action_id"],
                          "effect":{"CORRELATED":"confirmed","UNCONFIRMED":"unconfirmed"}.get(o["effect_state"],"conflict"),
                          "confirmed_tickets":o["ticket_ids"]}
            b = new.capture(rb,bb,ref)
            q = cold/("case"+str(i)+".json")
            q.write_bytes(b)
            z = run(cold/source.name,"recover",q,"--sha256",sha(b))
            check(z.returncode==0,z.stderr)
            recovered = json.loads(z.stdout)["result"]
            check(mapped(a)==expected and recovered==a,"case failed "+name)
            rows.append({"case":name,"expected":expected,"prior_match":old_result==expected,
                         "new_match":True,"cold_match":True,"observed_attempts":a["observed_attempt_count"],
                         "raw_input_bytes":len(rb)+len(bb),"bundle_bytes":len(b)})
        _,rb,bb,_,ref = cases[0]
        rp,bp,out = t/"records.json",t/"basis.json",t/"bundle.json"
        rp.write_bytes(rb);bp.write_bytes(bb)
        check(run(source,"export",rp,bp,out,"--source",ref).returncode==0,"export failed")
        b=out.read_bytes()
        check(run(source,"export",rp,bp,out,"--source",ref).returncode==2 and out.read_bytes()==b,"clobber")
        controls.append("NO_CLOBBER")
        def reject(name,raw,digest):
            q=t/(name+".json");q.write_bytes(raw)
            check(run(cold/source.name,"recover",q,"--sha256",digest).returncode==2,name)
            controls.append(name)
        reject("ALTERED_BYTES",b+b" ",sha(b))
        for name,mut in (
            ("FORGED_CONCLUSION_WITH_NEW_DIGEST",lambda x:x["result"].update(confirmed_tickets=["FORGED"])),
            ("AUTHORITY_INFLATION",lambda x:x.update(scope="WRITE_EXTERNAL")),
            ("INPUT_DIGEST_MISMATCH",lambda x:x["input_sha256"].update(records="0"*64))):
            obj=json.loads(b);mut(obj);raw=new.encoded(obj);reject(name,raw,sha(raw))
        rx=json.loads(cases[1][1])
        found=False
        for block in rx["resourceSpans"]:
            for scope in block["scopeSpans"]:
                matches=[s for s in scope["spans"] if s["name"]=="ticket.create.receipt"]
                if matches:
                    v=copy.deepcopy(matches[0]);v["spanId"]="0000000000000099"
                    for attr in v["attributes"]:
                        if attr["key"]=="receipt.ticket_id":
                            attr["value"]["stringValue"]="CONFLICT"
                    scope["spans"].append(v);found=True;break
            if found:break
        check(found and new.interpret(rx,json.loads(cases[1][2])["evaluation_context"])["effect"]=="conflict","conflict not held")
        controls.append("CONFLICTING_RECEIPT_HOLD")
    check(len(rows)==9 and len(controls)==6,"coverage")
    print(json.dumps({"schema":"FU.research-exit-qualification.R0",
        "source_sha256":sha(source.read_bytes()),"baseline_sha256":sha(prior.read_bytes()),
        "generator_sha256":GENERATOR_SHA,"prior_matches":sum(r["prior_match"] for r in rows),
        "new_matches":len(rows),"cold_matches":len(rows),"rows":rows,"controls":controls,
        "scope":"Known-answer synthetic fixture tests; no runtime, model, network, authenticated authority, independent human review, or product acceptance. Cold process uses copied reader and bundle, not an independent actor. No performance advantage over ordinary file export established."},
        sort_keys=True,indent=2))

if __name__ == "__main__":
    main()
