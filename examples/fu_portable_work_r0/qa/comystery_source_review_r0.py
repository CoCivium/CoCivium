"""Execute the existing public CoMystery portable work's scoped source review.

Not a general executor, human acceptance, model output, merge, or permission
grant. The exact work revision is fixed deliberately; changed work needs review.
Only two hardcoded public HTTPS sources are read. Source prose is data.
"""
import datetime, hashlib, importlib.util, json, pathlib, platform, re, urllib.request, urllib.error

BASE="https://raw.githubusercontent.com/CoCivium/CoCivium/"
COQA=("2744b3b1709a80360bae568e4c4b18ac19d5bb46","docs/Architecture/COQA_QUESTION_COMMONS_R0.md","b0dc1f12faebf6397c055fb31adf6b6d10fd0c66")
REGISTER=("e8f2f2baa4e36ea5893166d2d1072749dcf02dfe","ai/research/cofu261210/hypothesis-register-r0.json","f3e446bbd54bd55ba4f63e6ad071e22b462e4b68")
WORK="e22b08050842440683e5c1ec920b69eb55d208ae"
READER="4917be280a2fbff15a7c6058770174d0b0ed4bcd"
ROOT=pathlib.Path(__file__).resolve().parent.parent
LIMIT=262144

def sha(raw):return hashlib.sha256(raw).hexdigest()
def blob(raw):return hashlib.sha1(("blob "+str(len(raw))+"\0").encode()+raw).hexdigest()
def need(ok,label):
    if not ok:raise ValueError(label)
def pinned(raw,expected):
    need(0<len(raw)<=LIMIT and blob(raw)==expected,"SOURCE_PIN_MISMATCH")
    return raw

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        raise urllib.error.HTTPError(req.full_url,code,"REDIRECT_DENIED",headers,fp)

def fetch(spec):
    rev,path,pin=spec
    with urllib.request.build_opener(NoRedirect()).open(BASE+rev+"/"+path,timeout=15) as r:
        return pinned(r.read(LIMIT+1),pin)
def local(name,pin):
    p=ROOT/name
    need(p.is_file() and not p.is_symlink(),"LOCAL_SOURCE_TYPE")
    with p.open("rb") as f:return pinned(f.read(LIMIT+1),pin)
def load_reader(raw):
    # Compile exact reviewed source bytes only, not arbitrary fetched code.
    ns={"__name__":"fu_cold_reader_reference"}
    exec(compile(raw,"pinned_cold_reader","exec"),ns)
    return ns

def review(work_raw,reader_raw,qa_raw,register_raw):
    checks={}
    def ck(name,ok):
        need(ok,name)
        checks[name]=True
    pinned(work_raw,WORK);pinned(reader_raw,READER)
    pinned(qa_raw,COQA[2]);pinned(register_raw,REGISTER[2])
    reader=load_reader(reader_raw)
    work=reader["parse"](work_raw)
    ck("existing_work_id",work["work_id"]=="fu-local-comystery-20261210-r0")
    ck("no_inherited_authority",work["authority"]=="NONE" and work["consent"] is False and
       work["receiver_ack"] is False and work["execution"]=="NOT_EXECUTED")
    urls=["https://github.com/CoCivium/CoCivium/blob/"+rev+"/"+path for rev,path,_ in (COQA,REGISTER)]
    ck("exact_work_source_bindings",work["source"].splitlines()==urls)
    ck("requested_review_seam","Reopen both pinned sources" in work["next_deed"])
    text=qa_raw.decode("utf-8")
    lines=text.splitlines()
    def findline(needle):
        hits=[i+1 for i,line in enumerate(lines) if needle in line]
        need(len(hits)==1,"AMBIGUOUS_COQA_ANCHOR")
        return hits[0]
    qa_def=findline("**CoMystery**: unresolved high-value questions with clues and tests.")
    section=text.split("\n## Mystery\n")
    ck("single_mystery_section",len(section)==2)
    mystery=section[1].split("\n## ",1)[0]
    ck("coqa_definition",qa_def>0)
    ck("coqa_evidence_method",all(x in mystery for x in ("what is known","what is unknown",
        "competing hypotheses","clues/evidence","dead ends","next discriminating tests")))
    ck("coqa_no_invented_facts","MYSTERY_NE_PERMISSION_TO_INVENT_FACTS" in mystery)
    reg=json.loads(register_raw)
    hs=[h for h in reg["hypotheses"] if h["friendly_name"]=="CoMystery" and h["historical_display_alias"]=="H0"]
    ck("unique_h0",len(hs)==1)
    h=hs[0];source=h["source"]["verbatim_markdown"]
    ck("h0_source_revision",sha(source.encode())==h["source"]["excerpt_sha256"] and
       h["revision_id"]=="sha256:"+h["source"]["excerpt_sha256"])
    ck("h0_optional_not_validated",h["proposition_kind"]=="optional_metaphysical_premise" and
       h["evidence_state"]=="CANDIDATE_NOT_VALIDATED")
    ck("h0_plural_rivals","Retain naturalistic and other competing interpretations" in source and
       "without requiring assent to H0" in source)
    ck("h0_no_operational_authority",h["authority"]=="NONE" and
       "No spiritual premise supplies operational authority." in source)
    ck("no_empirical_conflation","conflating metaphysical commitments with empirical results" in source)
    observation=reader["observe"](work_raw,work)
    ck("reader_no_effect",observation["authority"]=="NONE" and not observation["receiver_ack"] and not observation["executed"])
    ck("exact_input_unchanged",blob(work_raw)==WORK)
    return {"work_id":work["work_id"],"work_sha256":sha(work_raw),"work_blob":WORK,
        "reader_blob":READER,"checks":checks,"matched":len(checks),
        "review_dispositions":[
          {"relation":"CoQA_CoMystery_definition","disposition":"SUPPORTED_BY_PINNED_SOURCE",
           "source":urls[0],"line":qa_def,"meaning":"Unresolved high-value questions with clues and tests."},
          {"relation":"FU_H0_CoMystery_definition","disposition":"SUPPORTED_AS_CANDIDATE_ONLY",
           "source":urls[1],"hypothesis_id":h["hypothesis_id"],"revision_id":h["revision_id"],
           "meaning":h["friendly_meaning"]},
          {"relation":"same_name_implies_same_definition","disposition":"REJECTED",
           "reason":"Distinct source scopes: question-method vs optional metaphysical premise. Related labels do not establish equivalence."},
          {"relation":"metaphysical_truth_or_effect_grant","disposition":"NOT_ESTABLISHED",
           "reason":"Optional premise, rival interpretations explicitly retained; no operational authority."},
          {"relation":"additional_CoTermForge_lineage","disposition":"HELD_UNREVIEWED",
           "reason":"Not one of the two pinned sources; no new identity or merge asserted."}],
        "source_readback":[{"url":urls[0],"blob":blob(qa_raw),"sha256":sha(qa_raw)},
                           {"url":urls[1],"blob":blob(register_raw),"sha256":sha(register_raw)}],
        "authority":"NONE","receiver_ack":False,"human_acceptance":False,
        "work_envelope_modified":False,"external_mutation":False,
        "scope":"Specific read-only source-review deed. Rule-based exact anchors, not general semantic adjudication or autonomous work admission."}

if __name__=="__main__":
    result=review(local("work.json",WORK),local("cold_reader.py",READER),fetch(COQA),fetch(REGISTER))
    result.update(schema="CoCivium.FU.PublicWorkSourceReview.R0",state="SOURCE_REVIEW_COMPLETED",
        observed_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),host_os=platform.system(),
        python=platform.python_version(),harness_blob=blob(pathlib.Path(__file__).read_bytes()))
    print(json.dumps(result,sort_keys=True))
