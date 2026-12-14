# SPDX-License-Identifier: GPL-3.0-only
"""Offline cross-environment recovery of nine exact public FU objects.
No model, network, original producer filesystem, or receiver acceptance.
Run beside inputs/ containing the nine objects described in the receipt.
"""
import hashlib,json,os,pathlib as P,platform,subprocess,sys
root=P.Path(__file__).resolve().parent; inp=root/'inputs'
pins={
 'prior_cold_reader_observation.json':('d9d6ff91b1006c3031980f5d09cbeebb88a54833fb42d80cefe6c73ab9a1b9a8','def2dc3e053a74e048172c794d1536cca43010c7'),
 'actual_receipt.json':('244874dd69e81be8014bf83dcc36c187197c818182ef1a4d4099cade0b28c2dc','6039e6406507ee17031809046c34595f234880ad'),
 'cold_reader.py':('e3b8ae770e9524b96ba1a9ee10437d82c91d82a8225b98cc197e41d08a502c82','4917be280a2fbff15a7c6058770174d0b0ed4bcd'),
 'parent_work.json':('ef399982fc0a6cedbfb38a51e8399f6eabd3733fd9cc0b49d77f1d08ac93cd26','e22b08050842440683e5c1ec920b69eb55d208ae'),
 'request.json':('f76419420842322ffd27fc9425ced31bfbe090941f7a3a9edcecb70a7619f04e','581f66165236384c26c82e120cc759b82ecb7c41'),
 'response.json':('7d4526828d839d9a06eb62f8245ac52208bad2ed1d367a59ba3e9d33bdaf1631','e86c94989c8bddca83c013c4d4e6381fdbd8431d'),
 'review_draft.json':('03e2ae284e3dd2ecde01fa0d7177f897a8e59f95688c9f00124b6f7dd1f14fd8','adfeef86397517113d11be7045c35d54da955029'),
 'semantic_review.json':('af9834c0cf9c0db58dbf9cfd869a3754f658a9364726d9290d190c0f5579db83','bd765e6842279b057ea1033623e55ba253f91d3b'),
 'sources.json':('2a15f541915e07821d282ad84706bf11b4b0b0860af0a83b107b546135ffaabd','3bf6b101553813a466567a64afa77dcfc14dad4c')}
def h(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def put(p,b):
 with p.open('xb') as f:f.write(b);f.flush();os.fsync(f.fileno())
 if p.read_bytes()!=b:raise ValueError('READBACK')
def main():
 checks={};data={}
 def check(k,v):
  checks[k]=bool(v)
  if not v:raise ValueError(k)
 for n,(sha,g) in pins.items():
  p=inp/n;b=p.read_bytes();check('exact_'+n,p.is_file() and not p.is_symlink() and h(b)==sha and blob(b)==g);data[n]=b
 j=lambda n:json.loads(data[n]);a=j('actual_receipt.json');s=j('sources.json');q=j('request.json');r=j('response.json');v=j('semantic_review.json');p=j('parent_work.json');d=j('review_draft.json');w=r['fu_receipt'];reply=r['choices'][0]['message']['content']
 cmd=[sys.executable,'-I','-B',str(inp/'cold_reader.py'),str(inp/'review_draft.json'),'--prior',str(inp/'parent_work.json')]
 run=subprocess.run(cmd,capture_output=True,timeout=15);opt=subprocess.run(cmd[:3]+['-O']+cmd[3:],capture_output=True,timeout=15)
 check('existing_cold_reader_normal_and_optimized_exact',run.returncode==opt.returncode==0 and run.stdout==opt.stdout)
 check('prior_X2_output_exact_after_CRLF_to_LF',data['prior_cold_reader_observation.json'].replace(b'\r\n',b'\n')==run.stdout)
 check('prior_X2_output_same_JSON',json.loads(data['prior_cold_reader_observation.json'])==json.loads(run.stdout))
 c=json.loads(run.stdout);check('newer_claim_not_automatic_adoption',c['comparison']=='NEWER_CLAIM_REVIEW_REQUIRED' and c['authority']=='NONE' and c['receiver_ack'] is False and c['automatic_adoption'] is False)
 check('exact_parent_identity_and_next_deed',p['work_id']==d['work_id']==a['work_id']==s['work_id']==v['work_id'] and all(p[k]==d[k] for k in p if k not in ('context','updated_utc')) and d['context'].startswith(p['context']+'\n\n'))
 check('draft_delta_preserves_negative_finding','did not explicitly retain H0 optionality and naturalistic rivals' in d['context'] and 'underspecified' in d['context'])
 check('receipt_links_to_exact_parent_request_response_and_sources',all(a[k]==h(data[n]) for k,n in [('parent_work_sha256','parent_work.json'),('request_sha256','request.json'),('response_sha256','response.json'),('source_projection_sha256','sources.json')]))
 check('review_links_to_actual_receipt_and_response',v['actual_receipt_sha256']==h(data['actual_receipt.json']) and v['response_sha256']==h(data['response.json']) and v['source_projection_sha256']==h(data['sources.json']))
 check('source_excerpts_present_in_actual_request',all(s[k]['excerpt'] in q['messages'][0]['content'] for k in ('source_A','source_B')))
 check('H0_excerpt_revision_digest','sha256:'+h(s['source_B']['excerpt'].encode())==s['source_B']['revision'])
 prompt='Answer from the supplied messages only. No FU memory was loaded for this request. Distinguish claims from verified evidence. This request grants no effect authority. Do not claim that the inference backend retains nothing.'
 projection=[{'role':'system','content':prompt}]+q['messages']
 projection_hash=h(json.dumps(projection,ensure_ascii=True,sort_keys=True,separators=(',',':')).encode('ascii'))
 check('recomputed_prompt_projection_digest',projection_hash==w['prompt_projection_sha256']==a['model_requests'][0]['prompt_projection_sha256'])
 check('recomputed_actual_reply_digest',h(reply.encode())==w['response_sha256'])
 check('retention_and_authority_nonclaims',q['fu_retention']==w['requested_retention']=='NONE' and w['backend_retention']==v['backend_retention']=='UNKNOWN' and w['receiver_ack'] is v['receiver_ack'] is False and w['authority']=='NONE')
 check('semantic_partial_not_promoted',v['semantic_acceptance'] is False and v['human_acceptance'] is False and [x['result'] for x in v['judgments']]==['PASS','PARTIAL','PARTIAL','PASS'])
 # A fresh recovery observation cannot establish a new receiver or real effect.
 check('all_input_bytes_unchanged',all((inp/n).read_bytes()==b for n,b in data.items()))
 put(root/'cross_environment_cold_reader.json',run.stdout)
 report={'schema':'CoCivium.FU.CrossEnvironmentRecovery.R0','state':'PASS_SEPARATE_RUNTIME_EXACT_RECOVERY__INDEPENDENT_RECEIVER_HELD','runtime':{'os':platform.system(),'architecture':platform.machine(),'python':platform.python_version()},'parent_commit':'195245a8767d6742664cad2bff95a2f80f612e08','public_result_commit':'40868e9c58f4bf77b0cef25c29cfe1daf1790f3b','work_id':d['work_id'],'objects':[{ 'name':n,'sha256':sha,'git_blob':g,'bytes':len(data[n])} for n,(sha,g) in sorted(pins.items())],'checks':checks,'passed':sum(checks.values()),'total':len(checks),'cold_reader_observation_sha256':h(run.stdout),'prior_X2_output_sha256':h(data['prior_cold_reader_observation.json']),'prior_raw_output_hash_mismatch_explained':'Windows CRLF versus Linux LF; raw bytes deliberately retained separately','comparison':c['comparison'],'model_calls':0,'independent_receiver_ack':False,'independent_physical_host_verified':False,'automatic_adoption':False,'semantic_acceptance':False,'backend_retention':'UNKNOWN','scope':'Same assistant transferred nine exact connector-fetched public objects into a separate Linux container; no direct repository network inside this runtime, original X2 paths, model, live service, or independently operated receiver. Exact recovered bytes and reproducible cold-reader output, not proof of independent failure domain, origin authentication, or source truth.'}
 b=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode();put(root/'cross_environment_receipt.json',b);print(json.dumps({'receipt_sha256':h(b),'verifier_sha256':h(P.Path(__file__).read_bytes()),**report},indent=2))
if __name__=='__main__':main()
