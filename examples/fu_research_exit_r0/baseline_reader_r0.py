"""Separate implementation of proposed AAIF #57 fixture mapping.
Reads OTLP JSON and basis only. No upstream reader, signature or live-effect claim.
"""
import json,sys
from pathlib import Path
def attrs(raw):
    out={}
    for a in raw:
        k=a['key']; v=a['value']
        if k in out:raise ValueError('duplicate attribute '+k)
        if len(v)!=1:raise ValueError('ambiguous value')
        out[k]=next(iter(v.values()))
    return out
def read(records,query):
    action=query['action'];service=query['service'];tenant=query['tenant']
    spans=[]
    for rs in records['resourceSpans']:
        resource=attrs(rs['resource'].get('attributes',[]))
        if resource.get('tenant.id')!=tenant:continue
        for scope in rs['scopeSpans']:
            for span in scope['spans']:
                spans.append((resource.get('service.name'),span,attrs(span.get('attributes',[]))))
    proposals=set(); executions=set(); receipts={}; conflicts=[]
    for source,span,a in spans:
        if source==service and span['name']=='ticket.create.receipt':
            if a.get('receipt.action_id')!=action or a.get('receipt.service')!=service:continue
            if not all(isinstance(a.get(k),str) and a[k] for k in ('receipt.id','receipt.ticket_id','receipt.created_at')):continue
            k=a['receipt.id']; v=(a['receipt.ticket_id'],a['receipt.created_at'])
            if k in receipts and receipts[k]!=v:conflicts.append(k)
            receipts[k]=v
        elif source!=service and a.get('action.id')==action:
            key=(source,span['traceId'],span['spanId'])
            if span['name']=='propose_action':proposals.add(key)
            if span['name']=='execute_tool create_ticket' and a.get('tool.name')=='create_ticket':executions.add(key)
    linked=bool(proposals and executions)
    state='CONFLICT' if conflicts else 'CORRELATED' if linked and receipts else 'UNCONFIRMED'
    return dict(action_id=action,proposed=bool(proposals),observed_execution_attempts=len(executions),approval='NOT_OBSERVED_IN_SELECTED_FIXTURES',effect_state=state,confirmed_ticket_count=len({v[0] for v in receipts.values()}) if state=='CORRELATED' else None,ticket_ids=sorted({v[0] for v in receipts.values()}) if state=='CORRELATED' else None,unique_receipts=len(receipts),conflicting_receipt_ids=sorted(set(conflicts)),signature_verdict='NOT_EVALUATED')
if __name__=='__main__':
    records,basis=map(lambda x:json.loads(Path(x).read_bytes()),sys.argv[1:3])
    assert basis['checks']==['effect_correlation'],'unsupported checks'
    print(json.dumps(read(records,basis['evaluation_context']),sort_keys=True))
