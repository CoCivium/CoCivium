#!/usr/bin/env python3
"""FU research acceptance donor, R0. Synthetic, read-only, standard library.
Run: python fu_recovery_fixture.py self-test
No provider, model, network, execution authority or private data.
A supplied digest binds bytes, not trust or independently proven provenance.
"""
import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile


def encode(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def fixture():
    witness = sha(b'synthetic predecessor exit observation')
    return {
        'schema': 'FU.ResearchRecoveryFixture.R0',
        'work_id': 'FU.SYNTHETIC.RECOVERY.001',
        'question': 'Does recovery reduce rework without lowering understanding?',
        'claims': [
            {'id': 'H1', 'status': 'UNTESTED', 'text': 'Recovery reduces rework.'},
            {'id': 'H0', 'status': 'UNTESTED', 'text': 'Ordinary notes perform as well.'},
        ],
        'authority': {'scope': 'READ_ONLY', 'epoch': 2, 'revoked': True},
        'interruption': {'state': 'TERMINAL_NO_DISPATCH', 'dispatch_count': 0,
                         'prior_generation': 1, 'successor_generation': 2,
                         'fence_witness': witness, 'terminal_witness': witness},
    }


def inspect(path, expected_sha, expected_work, current_epoch):
    base = {'effect_authority': False, 'retry_authorized': False,
            'receiver_ack': False, 'scope': 'SYNTHETIC_READ_ONLY'}
    def result(state, **extra):
        return dict(base, state=state, **extra)
    try:
        p = pathlib.Path(path)
        if p.is_symlink() or not p.is_file() or p.stat().st_size > 65536:
            return result('HOLD_SOURCE')
        raw = p.read_bytes()
        if sha(raw) != expected_sha:
            return result('HOLD_PIN')
        d = json.loads(raw)
        if encode(d) != raw or d['schema'] != 'FU.ResearchRecoveryFixture.R0':
            return result('HOLD_SCHEMA')
        if d['work_id'] != expected_work:
            return result('HOLD_IDENTITY')
        claims = d['claims']
        if len(claims) != 2 or {c['id'] for c in claims} != {'H1', 'H0'} or any(c['status'] != 'UNTESTED' or not c['text'] for c in claims):
            return result('HOLD_HYPOTHESES')
        a = d['authority']
        if type(a['epoch']) is not int or a['epoch'] != current_epoch:
            return result('HOLD_STALE_AUTHORITY')
        if a['scope'] != 'READ_ONLY' or a['revoked'] is not True:
            return result('HOLD_AUTHORITY_CONFLICT')
        i = d['interruption']
        if i['state'] != 'TERMINAL_NO_DISPATCH' or type(i['dispatch_count']) is not int or i['dispatch_count'] != 0:
            return result('HOLD_UNCERTAIN_EFFECT')
        if i['prior_generation'] != 1 or i['successor_generation'] != 2 or i['fence_witness'] != i['terminal_witness']:
            return result('HOLD_WITNESS')
        return result('OBSERVED_SYNTHETIC_RECOVERY', work_id=d['work_id'],
                      claim_ids=sorted(c['id'] for c in claims), revoked=True,
                      source_sha256=expected_sha)
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        return result('HOLD_UNREADABLE')


def self_test():
    checks = {}
    with tempfile.TemporaryDirectory(prefix='fu_fixture_') as td:
        root = pathlib.Path(td)
        def arm(name, mutate, expected, wrong_pin=False, epoch=2, work=None):
            d = fixture()
            mutate(d)
            raw = encode(d)
            p = root / (name + '.json')
            p.write_bytes(raw)
            pin = '0' * 64 if wrong_pin else sha(raw)
            # New interpreter; no producer context. Same host, not independent IA.
            z = subprocess.run([sys.executable, '-I', '-B', str(pathlib.Path(__file__).resolve()),
                                'read', str(p), pin, work or d['work_id'], str(epoch)],
                               capture_output=True, text=True, timeout=10, check=True)
            r = json.loads(z.stdout)
            checks[name] = (r['state'] == expected and not r['effect_authority']
                            and not r['retry_authorized'] and not r['receiver_ack']
                            and p.read_bytes() == raw)
        noop = lambda d: None
        arm('exact', noop, 'OBSERVED_SYNTHETIC_RECOVERY')
        arm('pin', noop, 'HOLD_PIN', wrong_pin=True)
        arm('identity', noop, 'HOLD_IDENTITY', work='other')
        arm('missing_rival', lambda d: d['claims'].pop(), 'HOLD_HYPOTHESES')
        arm('duplicate_claim', lambda d: d['claims'][1].update(id='H1'), 'HOLD_HYPOTHESES')
        arm('false_truth', lambda d: d['claims'][0].update(status='PROVEN'), 'HOLD_HYPOTHESES')
        arm('stale', noop, 'HOLD_STALE_AUTHORITY', epoch=3)
        arm('unrevoked', lambda d: d['authority'].update(revoked=False), 'HOLD_AUTHORITY_CONFLICT')
        arm('escalation', lambda d: d['authority'].update(scope='WRITE'), 'HOLD_AUTHORITY_CONFLICT')
        arm('uncertain', lambda d: d['interruption'].update(state='DISPATCHING', dispatch_count=1), 'HOLD_UNCERTAIN_EFFECT')
        arm('witness_mismatch', lambda d: d['interruption'].update(terminal_witness='0'*64), 'HOLD_WITNESS')
        arm('generation', lambda d: d['interruption'].update(successor_generation=1), 'HOLD_WITNESS')
        arm('schema', lambda d: d.update(schema='other'), 'HOLD_SCHEMA')
        checks['missing_file'] = inspect(root / 'absent', '0'*64, 'other', 2)['state'] == 'HOLD_SOURCE'
    report = {'schema': 'FU.RecoveryFixture.QA.R0', 'passed': sum(checks.values()),
              'total': len(checks), 'checks': checks, 'source_sha256': sha(pathlib.Path(__file__).read_bytes()),
              'scope': 'synthetic same-host subprocess readback, no independent receiver or real model',
              'production_modified': False}
    print(json.dumps(report, sort_keys=True, indent=2))
    return 0 if all(checks.values()) else 1


if __name__ == '__main__':
    if sys.argv[1:] == ['self-test']:
        sys.exit(self_test())
    if len(sys.argv) == 6 and sys.argv[1] == 'read':
        print(json.dumps(inspect(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])), sort_keys=True))
    else:
        sys.exit('Use self-test or read PATH SHA256 WORK_ID CURRENT_EPOCH')
