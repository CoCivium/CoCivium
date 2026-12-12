# SPDX-License-Identifier: GPL-3.0-only
"""FU r2 source-first archive fallback candidate and comparison.
Not an installer, live migration, general memory service or authorization system.
Run: python -I -B source_first_reference.py /path/to/pinned/fu_kernel.py
Only reviewed functions from the exact parent blob are executed in temporary directories.
"""
import ast, hashlib, json, os, pathlib, re, sys, tempfile, threading, time, uuid

PARENT='02eb8f524092f737ad404a976e946dc2bd3a88ef'
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def require(x,msg):
    if not x:raise AssertionError(msg)

# Replacement functions for explicitly elected source-only mode.
# Uses incumbent MEM, json, os, re, time, uuid and archival_load.
# New rows retain the old fields; vec=None marks the absent derivative.
# Legacy semantic readers cannot consume these new rows: rollback needs a
# compatible reader or derived-cache reconstruction. Do not deploy automatically.
REPLACEMENT = r'''def archival_insert(text, source):
    if type(text) is not str or not text.strip() or type(source) is not str:
        raise ValueError("invalid archive source")
    rec = {"id": uuid.uuid4().hex[:12], "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
           "source": source, "text": text, "vec": None}
    with (MEM / "archival.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=True) + "\n")
        f.flush()
        os.fsync(f.fileno())
    return rec["id"]

def archival_search(query, k=4, min_score=0.35):
    # Explicit lexical baseline; scores are token coverage, not semantic confidence.
    tokens = lambda s: set(re.findall(r"\w+", s.casefold()))
    q = tokens(query)
    if not q or k <= 0:
        return []
    hits = []
    for row in archival_load():
        score = len(q & tokens(row["text"])) / len(q)
        if score >= min_score:
            hits.append((score, row["text"]))
    return sorted(hits, key=lambda hit: -hit[0])[:k]
'''

def candidate(parent):
    # Exact-parent source transformation, not an in-place patch.
    if blob(parent.encode('utf-8'))!=PARENT:raise ValueError('HOLD_PARENT_BLOB')
    a=parent.index('def archival_insert(')
    z=parent.index('def write_receipt(',a)
    # Mark lexical recall as leads; do not suggest semantic scores are confidence.
    out=parent[:a]+REPLACEMENT+'\n'+parent[z:]
    old='f"<recalled_memories>\\n{recall_txt}\\n</recalled_memories>\\n\\n"'
    new='f"<recalled_memories>\\n{recall_txt}\\n</recalled_memories>\\n\\n"'
    # The existing prompt interpolates recall; add an explicit scope statement.
    anchor='"Answer directly and concisely. Use the human block and recalled memories when they help; never invent "'
    if out.count(anchor)!=1:raise ValueError('HOLD_PROMPT_ANCHOR')
    return out.replace(anchor, '"Archived text matches are lexical leads, not verified current facts; conflicting or stale facts may remain. "\n            '+anchor,1)

NAMES={'_read','archival_load','archival_insert','archival_search','learn','system_prompt'}
CONSTS={'EXTRACT','DEFAULT_HUMAN','DEFAULT_PERSONA','CORE_LIMIT'}
def functions(source):
    nodes=[n for n in ast.parse(source).body if
           isinstance(n,ast.FunctionDef) and n.name in NAMES or
           isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in CONSTS for t in n.targets)]
    require(len(nodes)==10,'selected functions/constants')
    return compile(ast.Module(body=nodes,type_ignores=[]),'reviewed_fu_excerpt','exec')

class NP:
    @staticmethod
    def array(v,**kw):return list(v)
    float32=float
    @staticmethod
    def dot(a,b):
        if len(a)!=len(b):raise ValueError('vector dimension')
        return sum(x*y for x,y in zip(a,b))
A='Fictional original universe recovery 56/132'
B='Fictional retained corpus recall 56/58'
Q='original universe recovery'
def environment(compiled,root,available=False,rotate=False):
    counters={'embedding_calls':0,'commit_attempts':0}
    def embed(s):
        counters['embedding_calls']+=1
        if not available:raise RuntimeError('synthetic embedding unavailable')
        vectors={A:[1,0],B:[0,1],Q:[1,0],'universe yield':[1,0],'unrelated':[0,0]}
        v=vectors.get(s,[1,0])
        return list(reversed(v)) if rotate else v
    def commit(msg):counters['commit_attempts']+=1
    g=dict(MEM=root,json=json,os=os,re=re,uuid=uuid,time=time,threading=threading,LOCK=threading.Lock(),
           np=NP,embed=embed,FAST_MODEL='fictional',_git_commit=commit,
           ollama_chat=lambda *a,**kw:'{"facts":[]}')
    exec(compiled,g)
    return g,counters
def case(source):
    original=functions(source)
    proposed=functions(candidate(source))
    results={}
    def check(name,ok):
        require(ok,name);results[name]=True
    with tempfile.TemporaryDirectory(prefix='fu-source-first-') as td:
        root=pathlib.Path(td)
        base=root/'baseline';base.mkdir()
        g,c=environment(original,base)
        g['learn']('Remember: '+A,'fictional reply')
        check('baseline_embedding_failure_no_archive',g['archival_load']()==[])
        check('baseline_core_missing_request',A not in g['_read']('human.md',''))
        # The proposed archive function no longer depends on any embedding.
        new=root/'candidate';new.mkdir()
        p,pc=environment(proposed,new)
        p['learn']('Remember: '+A,'fictional reply')
        rows=p['archival_load']()
        check('candidate_source_exact',len(rows)==1 and rows[0]['text']==A and rows[0]['vec'] is None)
        check('candidate_core_retained',A in p['_read']('human.md',''))
        check('candidate_no_embedding_calls',pc['embedding_calls']==0)
        check('candidate_indexless_search',p['archival_search'](Q,k=1)==[(1.0,A)])
        check('candidate_prompt_labels_lexical_leads','lexical leads, not verified current facts' in p['system_prompt'](Q))
        before=(new/'archival.jsonl').read_bytes()
        fresh,fc=environment(proposed,new)
        check('cold_namespace_same_source_id',fresh['archival_load']()[0]['id']==rows[0]['id'])
        check('cold_read_without_embedding',fresh['archival_search'](Q,k=1)==[(1.0,A)] and fc['embedding_calls']==0)
        check('read_does_not_mutate_source',(new/'archival.jsonl').read_bytes()==before)
        # Old embedded rows survive unchanged and can be read by lexical mode.
        mixed=root/'mixed';mixed.mkdir()
        old,oc=environment(original,mixed,available=True)
        old['archival_insert'](A,'fixture-A');old['archival_insert'](B,'fixture-B')
        old_bytes=(mixed/'archival.jsonl').read_bytes()
        swapped,sc=environment(proposed,mixed,available=False)
        check('legacy_rows_readable',len(swapped['archival_load']())==2)
        check('legacy_query_independent_of_model',swapped['archival_search'](Q,k=1)==[(1.0,A)])
        check('legacy_bytes_untouched',(mixed/'archival.jsonl').read_bytes()==old_bytes)
        swapped['archival_insert']('Fictional new source','fixture-C')
        check('append_preserves_prior_bytes',(mixed/'archival.jsonl').read_bytes().startswith(old_bytes))
        check('mixed_archive_search',swapped['archival_search'](Q,k=1)==[(1.0,A)])
        check('mixed_zero_embedding',sc['embedding_calls']==0)
        try:old['archival_search'](Q,k=1)
        except (TypeError,ValueError):results['legacy_semantic_rollback_incompatible']=True
        else:raise AssertionError('expected legacy rollback failure')
        # Explicit negative comparison: keyword matching can miss paraphrases.
        sem=root/'semantic';sem.mkdir()
        h,hc=environment(original,sem,available=True)
        h['archival_insert'](A,'fixture-A');h['archival_insert'](B,'fixture-B')
        check('synthetic_semantic_paraphrase_hit',h['archival_search']('universe yield',k=1)==[(1.0,A)])
        l,lc=environment(proposed,sem)
        check('lexical_partial_match_not_semantic',l['archival_search']('universe yield',k=1)==[(0.5,A)])
        check('lexical_can_miss_paraphrase',l['archival_search']('universe yield',k=1,min_score=0.75)==[])
        # Do not equate absence of duplicate on normal repeat with durable replay.
        p['learn']('Remember: '+A,'fictional reply')
        check('ordinary_repeat_one_row',len(p['archival_load']())==1)
        p['learn']('Remember: '+B,'fictional reply')
        check('second_distinct_source_saved',len(p['archival_load']())==2)
        check('empty_query_no_results',p['archival_search']('')==[])
        check('unrelated_query_no_results',p['archival_search']('unrelated')==[])
    return {'state':'PASS_BOUNDED_SOURCE_ONLY_CANDIDATE','parent_blob':PARENT,
            'candidate_sha256':hashlib.sha256(candidate(source).encode()).hexdigest(),
            'checks':results,'matched':len(results),
            'nonclaims':'No model calls, live memory, actual Git commits, crash recovery, stable event-ID replay, revocation, currentness, real semantic ranking, retention change or independent adoption. Original learn still calls extractor, may truncate core or retain conflicts. Legacy vector readers cannot read new null vectors. This opt-in replacement must not be deployed until format/rollback and retention gates are reconciled.'}

if __name__=='__main__':
    source=pathlib.Path(sys.argv[1]).read_bytes().decode('utf-8')
    report=case(source)
    if '--emit-candidate' in sys.argv:
        # Explicit new file only, not live application source.
        i=sys.argv.index('--emit-candidate')
        with pathlib.Path(sys.argv[i+1]).open('xb') as f:f.write(candidate(source).encode())
    print(json.dumps(report,sort_keys=True,separators=(',',':')))
