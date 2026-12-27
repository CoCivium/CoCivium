# SPDX-License-Identifier: GPL-3.0-only
"""Synthetic FU exit boundary probe; no real effects or authentication."""
import hashlib, json, shutil, sqlite3, tempfile
from pathlib import Path
from contextlib import closing

PAYLOAD = b'fictional work'
PIN = hashlib.sha256(PAYLOAD).hexdigest()
PACKET = {'work': 'fictional-W1', 'op': 'fictional-E1', 'epoch': 1, 'digest': PIN}

def db(path):
    return sqlite3.connect(path.resolve().as_uri() + '?mode=rw', uri=True)

def seed(path):
    with closing(sqlite3.connect(path)) as c, c:
        c.executescript('CREATE TABLE authority(epoch INT, allowed INT, digest TEXT);'
                        'CREATE TABLE effects(op TEXT PRIMARY KEY);')
        c.execute('INSERT INTO authority VALUES(1,1,?)', (PIN,))

def effect(path, packet, content=PAYLOAD):
    try:
        with closing(db(path)) as c, c:
            c.execute('BEGIN IMMEDIATE')
            if packet != PACKET or hashlib.sha256(content).hexdigest() != packet['digest']:
                return 'HOLD_CONTENT_OR_SCOPE'
            if c.execute('SELECT * FROM authority').fetchone() != (packet['epoch'], 1, packet['digest']):
                return 'HOLD_CURRENT_AUTHORITY'
            if c.execute('SELECT 1 FROM effects WHERE op=?', (packet['op'],)).fetchone():
                return 'REPLAY_NO_EFFECT'
            c.execute('INSERT INTO effects VALUES(?)', (packet['op'],))
            return 'COMMITTED_SYNTHETIC'
    except sqlite3.Error:
        return 'HOLD_ORACLE'

def decline(path):
    with closing(db(path)) as c, c:
        c.execute('UPDATE authority SET epoch=2, allowed=0')

def count(path):
    with closing(db(path)) as c:
        return c.execute('SELECT count(*) FROM effects').fetchone()[0]

def run():
    checks = {}
    def check(name, condition):
        if not condition:
            raise RuntimeError(name)
        checks[name] = True
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        a, b, live, stale = [p / n for n in ('a','b','live','stale')]
        seed(a); shutil.copyfile(a,b)
        check('cloned_oracles_duplicate', effect(a,PACKET) == effect(b,PACKET) == 'COMMITTED_SYNTHETIC' and count(a)+count(b)==2)
        seed(live); shutil.copyfile(live,stale)
        check('live_first_effect',effect(live,PACKET)=='COMMITTED_SYNTHETIC')
        check('restored_oracle_loses_dedup',effect(stale,PACKET)=='COMMITTED_SYNTHETIC')
        restored = json.loads(json.dumps(PACKET))
        check('portable_client_shared_oracle_dedups',effect(live,restored)=='REPLAY_NO_EFFECT' and count(live)==1)
        decline(live)
        check('portable_client_cannot_revive_decline',effect(live,restored)=='HOLD_CURRENT_AUTHORITY')
        check('copied_authority_still_unsafe',effect(stale,restored)=='REPLAY_NO_EFFECT')
        c, old = p/'c', p/'old'; seed(c); shutil.copyfile(c,old); decline(c)
        check('stale_predecline_clone_commits',effect(c,PACKET)=='HOLD_CURRENT_AUTHORITY' and effect(old,PACKET)=='COMMITTED_SYNTHETIC')
        check('altered_content_holds',effect(live,restored,b'changed')=='HOLD_CONTENT_OR_SCOPE')
        missing=p/'missing'
        check('missing_oracle_no_fallback',effect(missing,restored)=='HOLD_ORACLE' and not missing.exists())
    return {'checks':checks,'passed':len(checks),'scope':'one host, fictional data, simulated ledger inserts only'}

if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True))
