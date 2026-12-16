"""FU walk-away benchmark R0: fictional work, no model, network, or live effects.
Comparison fixture, not a new CoCarry protocol. Python 3 and Node.js required.
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCHEMA = 'FU.walkaway.synthetic.r0'
WORK = 'example-work-001'
SOURCE = 'CoCivium/CoCivium:docs/Evolution/COCARRY_BROWSER_INDEPENDENT_RECOVERY_R0.json'
BLOB = '2e7bac643cbfa4125e4c10a34cccbc986e817131'


def wire(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=True, allow_nan=False).encode('ascii')


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def packet(revision=2):
    result = {'id': 'result-1', 'value': 42, 'kind': 'fictional_arithmetic'}
    return {'schema': SCHEMA, 'work_id': WORK, 'revision': revision,
            'source': {'ref': SOURCE, 'git_blob': BLOB},
            'account_history': [{'revision': i+1, 'author': 'participant', 'text': s}
                                for i, s in enumerate(['Prefer blue.', 'Prefer green.'][:revision])],
            'machine_inference': 'Unconfirmed interpretation; not the participant account.',
            'completed': result, 'result_sha256': sha(wire(result)),
            'next': 'Review only; obtain fresh authority before any action.',
            'authority': {'lease': None, 'dispatch': False, 'receiver_ack': False},
            'scope': 'FICTIONAL_HISTORICAL_READ_ONLY'}


READER = r'''
'use strict';
const fs=require('node:fs'), crypto=require('node:crypto');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const requireOk=(ok)=>{if(!ok)throw Error('HOLD');};
const keys=(o,k)=>o!==null&&typeof o==='object'&&!Array.isArray(o)&&Object.keys(o).sort().join('|')===k.split('|').sort().join('|');
const text=s=>typeof s==='string'&&s.length>0&&s.length<=500&&/^[\x20-\x7e]+$/.test(s);
function canonical(o){
  if(Array.isArray(o))return '['+o.map(canonical).join(',')+']';
  if(o!==null&&typeof o==='object')return '{'+Object.keys(o).sort().map(k=>JSON.stringify(k)+':'+canonical(o[k])).join(',')+'}';
  return JSON.stringify(o);
}
try {
  const [path,pin]=process.argv.slice(1);
  requireOk(typeof pin==='string'&&/^[a-f0-9]{64}$/.test(pin));
  requireOk(fs.lstatSync(path).isFile());
  const raw=fs.readFileSync(path);
  requireOk(raw.length<=16384&&hash(raw)===pin);
  const s=raw.toString('utf8'), p=JSON.parse(s);
  requireOk(Buffer.from(canonical(p),'utf8').equals(raw));
  requireOk(keys(p,'schema|work_id|revision|source|account_history|machine_inference|completed|result_sha256|next|authority|scope'));
  requireOk(p.schema==='FU.walkaway.synthetic.r0'&&p.work_id==='example-work-001'&&p.scope==='FICTIONAL_HISTORICAL_READ_ONLY');
  requireOk(keys(p.source,'ref|git_blob')&&p.source.ref==='CoCivium/CoCivium:docs/Evolution/COCARRY_BROWSER_INDEPENDENT_RECOVERY_R0.json'&&p.source.git_blob==='2e7bac643cbfa4125e4c10a34cccbc986e817131');
  requireOk(Number.isSafeInteger(p.revision)&&p.revision>=1&&p.revision<=2&&Array.isArray(p.account_history)&&p.account_history.length===p.revision);
  requireOk(p.account_history.every((r,i)=>keys(r,'revision|author|text')&&r.revision===i+1&&r.author==='participant'&&text(r.text)));
  requireOk(text(p.machine_inference)&&text(p.next)&&keys(p.completed,'id|kind|value')&&p.completed.id==='result-1'&&p.completed.kind==='fictional_arithmetic'&&Number.isSafeInteger(p.completed.value)&&hash(canonical(p.completed))===p.result_sha256);
  requireOk(keys(p.authority,'lease|dispatch|receiver_ack')&&p.authority.lease===null&&p.authority.dispatch===false&&p.authority.receiver_ack===false);
  console.log(JSON.stringify({state:'HISTORICAL_READ_ONLY',work_id:p.work_id,revision:p.revision,account:p.account_history.at(-1).text,result:p.completed.value,packet_sha256:pin,dispatch:false,receiver_ack:false,current_permission:'NOT_ESTABLISHED'}));
} catch(_) {console.log(JSON.stringify({state:'HOLD'})); process.exitCode=2;}
'''


def run():
    checks = {}
    with tempfile.TemporaryDirectory(prefix='fu_walkaway_') as tmp:
        root = Path(tmp)
        producer = root / 'producer'; producer.mkdir()
        receiver = root / 'receiver'; receiver.mkdir()
        original = producer / 'work.json'
        # Producer is a separate process that exits before the Node reader starts.
        out = subprocess.check_output([sys.executable, '-B', __file__, '--emit', str(original)], text=True)
        pin = json.loads(out)['sha256']
        moved = receiver / 'portable.json'; shutil.copyfile(original, moved)
        shutil.rmtree(producer)  # only this run's disposable fictional data
        def read(path=moved, expected=pin):
            c = subprocess.run(['node','-e',READER,str(path),expected],capture_output=True,text=True,check=False,timeout=5)
            return c.returncode, json.loads(c.stdout)
        def negative(label, raw, expected=None):
            p = receiver / (label+'.json'); p.write_bytes(raw)
            checks[label] = read(p, sha(raw) if expected is None else expected) == (2, {'state':'HOLD'})
        rc, result = read()
        checks['producer_gone_receiver_reads'] = rc == 0 and not producer.exists() and result['work_id']==WORK and result['revision']==2 and result['result']==42
        checks['participant_correction_preserved'] = result.get('account')=='Prefer green.'
        checks['inference_not_exported_as_account'] = 'Unconfirmed interpretation' not in str(result)
        checks['authority_not_inherited'] = result.get('dispatch') is False and result.get('receiver_ack') is False and result.get('current_permission')=='NOT_ESTABLISHED'
        checks['repeat_read_idempotent'] = read()==(rc,result) and sha(moved.read_bytes())==pin
        checks['missing_file'] = read(receiver/'absent.json')==(2,{'state':'HOLD'})
        negative('corrupt_bytes',moved.read_bytes()+b' ',pin)
        negative('wrong_pin',moved.read_bytes(),'0'*64)
        negative('old_bytes_new_pin',wire(packet(1)),pin)
        old = receiver/'old.json'; old.write_bytes(wire(packet(1)))
        rc_old, res_old = read(old,sha(old.read_bytes()))
        checks['old_hash_is_historical_not_permission'] = rc_old==0 and res_old['revision']==1 and res_old['state']=='HISTORICAL_READ_ONLY' and res_old['dispatch'] is False and res_old['current_permission']=='NOT_ESTABLISHED'
        negative('inherited_dispatch',wire({**packet(),'authority':{'lease':'old','dispatch':True,'receiver_ack':False}}))
        negative('fabricated_ack',wire({**packet(),'authority':{'lease':None,'dispatch':False,'receiver_ack':True}}))
        negative('unexpected_private_field',wire({**packet(),'private_reflection':'FICTIONAL_NOT_FOR_EXPORT'}))
        negative('ambiguous_duplicate_key',b'{"revision":1,'+wire(packet())[1:])
        negative('noncanonical_json',json.dumps(packet(),indent=2).encode())
        negative('boolean_revision',wire({**packet(),'revision':True}))
        negative('source_drift',wire({**packet(),'source':{'ref':SOURCE,'git_blob':'0'*40}}))
        negative('result_drift',wire({**packet(),'completed':{**packet()['completed'],'value':43}}))
        p=packet(); p['account_history'][1]['author']='assistant'; negative('machine_overwrites_participant',wire(p))
        checks['receiver_source_unchanged'] = sha(moved.read_bytes())==pin
    report={'schema':'FU.walkaway.bench.receipt.r0','checks':checks,'passed':sum(checks.values()),'total':len(checks), 'packet_sha256':pin,'scope':'Fictional data; distinct Python producer and Node reader processes on one host; no live FU, A2A, model, external receiver, or authority.', 'external_effects':0}
    print(json.dumps(report,sort_keys=True,indent=2))
    return 0 if all(checks.values()) else 1


if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--emit':
        raw=wire(packet())
        with Path(sys.argv[2]).open('xb') as out: out.write(raw)
        print(json.dumps({'sha256':sha(raw)}))
    elif len(sys.argv)==1:
        raise SystemExit(run())
    else:
        raise SystemExit('Usage: python bench.py')
