#!/usr/bin/env python3
"""FU r1 receipt-journal boundary; test only, no live FU imports or effects.
Parent: fu/fu_kernel.py at 4f4f0e4877cdca9996021bc92cecffa1dde2e795.
This reproduces the connector-read write_receipt function and qualifies a
separate single-process compatibility candidate, not a production patch.
"""
import concurrent.futures as cf
import hashlib
import json
import os
from pathlib import Path
import tempfile
import threading
import time

SOURCE = '''def write_receipt(kind, **fields):
    """R01 receipts over assertions: every reply and beat leaves a checkable, hash-linked receipt."""
    import hashlib
    rp = MEM / "receipts.jsonl"
    prev = rp.read_text(encoding="utf-8").splitlines()[-1] if rp.exists() and rp.stat().st_size else ""
    rec = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "kind": kind, **fields,
           "prev": hashlib.sha256(prev.encode()).hexdigest()[:16]}
    with rp.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\\n")
    return rec
'''
PIN = '4124864d3023d21400d603ec40a399d8c5dbcce01ac8096835a8b835e3aad5c6'

def require(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def link(b):
    return sha(b)[:16]


def load_original(mem):
    require(sha(SOURCE.encode()) == PIN, 'source fragment mismatch')
    ns = dict(MEM=mem, time=time, json=json)
    exec(compile(SOURCE, 'pinned_write_receipt_excerpt.py', 'exec'), ns)
    return ns['write_receipt']


def unique(pairs):
    obj = {}
    for k, v in pairs:
        require(k not in obj, 'duplicate JSON key')
        obj[k] = v
    return obj


def invalid_constant(v):
    raise ValueError('invalid JSON constant')


def verified_rows(raw):
    """Narrow compatibility read: LF framing; normalize old CRLF line ends.
    This verifies ordered links, not trusted authorship or semantic truth.
    """
    if not raw:
        return [], b''
    require(raw.endswith(b'\n'), 'torn tail')
    prev = b''
    rows = []
    for line in raw[:-1].split(b'\n'):
        line = line.removesuffix(b'\r')
        rec = json.loads(line.decode('utf-8'), object_pairs_hook=unique,
                         parse_constant=invalid_constant)
        require(type(rec) is dict and isinstance(rec.get('kind'), str)
                and isinstance(rec.get('ts'), str), 'malformed row')
        require(rec.get('prev') == link(prev), 'predecessor mismatch')
        rows.append(rec)
        prev = line
    return rows, prev


def candidate(mem):
    """One shared lock per file in ONE process; use from both reply and beat.
    No claims of multi-process safety, authenticated history or crash atomicity.
    """
    receipt_lock = threading.Lock()
    rp = mem / 'receipts.jsonl'
    def write(kind, **fields):
        with receipt_lock:
            raw = rp.read_bytes() if rp.exists() else b''
            _, prev = verified_rows(raw)
            require(isinstance(kind, str) and bool(kind), 'invalid kind')
            require(not ({'ts', 'kind', 'prev'} & fields.keys()), 'reserved field')
            rec = dict(ts=time.strftime('%Y-%m-%dT%H:%M:%S'), kind=kind,
                       **fields, prev=link(prev))
            line = json.dumps(rec, ensure_ascii=False, allow_nan=False).encode('utf-8') + b'\n'
            with rp.open('ab') as f:
                require(f.write(line) == len(line), 'short write')
                f.flush()
                os.fsync(f.fileno())
            return rec
    return write


class SnapshotBarrierPath:
    """Test-only path proxy: force both original callers to read same tail."""
    def __init__(self, p, barrier):
        self.p, self.barrier = p, barrier
    def __getattr__(self, name):
        return getattr(self.p, name)
    def read_text(self, *args, **kwargs):
        raw = self.p.read_text(*args, **kwargs)
        self.barrier.wait(timeout=5)
        return raw


class FixtureMem:
    def __init__(self, root, barrier):
        self.root, self.barrier = root, barrier
    def __truediv__(self, name):
        return SnapshotBarrierPath(self.root / name, self.barrier)


def run():
    checks = {}
    details = {}
    def check(name, ok):
        require(ok, name)
        checks[name] = True
    with tempfile.TemporaryDirectory(prefix='fu_receipt_boundary_') as td:
        root = Path(td)
        def fresh(name):
            p = root / name
            p.mkdir()
            return p, p / 'receipts.jsonl'
        def held(raw):
            try:
                verified_rows(raw)
            except (ValueError, RuntimeError, UnicodeError):
                return True
            return False
        # Actual original function, two concurrent callers, real append file.
        m, p = fresh('race')
        load_original(m)('seed')
        seed = p.read_bytes()
        write = load_original(FixtureMem(m, threading.Barrier(2)))
        with cf.ThreadPoolExecutor(max_workers=2) as pool:
            futures = [pool.submit(write, kind, fixture=i) for i, kind in enumerate(('reply', 'beat'))]
            recs = [f.result(timeout=10) for f in futures]
        raw = p.read_bytes()
        rows = [json.loads(s) for s in raw.split(b'\n') if s]
        check('original_two_real_appends', len(rows) == 3 and raw.startswith(seed)
              and {r['kind'] for r in rows[1:]} == {'reply', 'beat'})
        check('original_shared_predecessor_reproduced', recs[0]['prev'] == recs[1]['prev'])
        check('original_invalid_linear_chain_reproduced', held(raw))
        details['original_race'] = {'rows': len(rows), 'shared_predecessor': True, 'ordered_chain': 'HOLD'}
        # A torn tail was deliberately staged; no process-crash claim.
        m, p = fresh('torn')
        write = load_original(m)
        write('seed')
        with p.open('ab') as f:
            f.write(b'{"kind":"torn"')
        old = p.read_bytes()
        write('reply')
        check('original_appends_after_torn_tail', p.read_bytes().startswith(old) and len(p.read_bytes()) > len(old))
        check('original_torn_chain_held_by_reader', held(p.read_bytes()))
        # Actual Python splitlines also separates Unicode record-internal text.
        m, p = fresh('unicode')
        write = load_original(m)
        write('seed', note='first\u2028second')
        check('original_unicode_seed_valid', len(verified_rows(p.read_bytes())[0]) == 1)
        write('beat')
        check('original_unicode_link_mismatch_reproduced', held(p.read_bytes()))
        # Candidate: single shared lock, prior exact bytes retained.
        m, p = fresh('serialized')
        load_original(m)('seed')
        prior = p.read_bytes()
        write = candidate(m)
        with cf.ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(lambda i: write('reply' if i % 2 else 'beat', fixture=i), range(32)))
        rows, _ = verified_rows(p.read_bytes())
        check('candidate_33_ordered_rows', len(rows) == 33)
        check('candidate_prior_prefix_exact', p.read_bytes().startswith(prior))
        check('candidate_all_unique_test_records', {r['fixture'] for r in rows[1:]} == set(range(32)))
        check('candidate_both_callers', {r['kind'] for r in rows[1:]} == {'reply', 'beat'})
        details['single_process_candidate'] = {'rows': len(rows), 'concurrent_workers': 8, 'ordered_chain': 'PASS'}
        # The heartbeat's existing outer lock is distinct, so no re-entry of it.
        heartbeat_lock = threading.Lock()
        with heartbeat_lock:
            write('beat')
        check('candidate_distinct_heartbeat_lock', len(verified_rows(p.read_bytes())[0]) == 34)
        # Unicode and preexisting Windows CRLF do not need a schema rewrite.
        m, p = fresh('compat')
        load_original(m)('seed', note='first\u2028second\u0085third')
        prior = p.read_bytes().replace(b'\n', b'\r\n')
        p.write_bytes(prior)
        write = candidate(m)
        write('beat', note='fourth\u2029fifth')
        rows, _ = verified_rows(p.read_bytes())
        check('candidate_unicode_and_crlf_chain', len(rows) == 2 and rows[0]['note'] == 'first\u2028second\u0085third')
        check('candidate_crlf_prefix_unchanged', p.read_bytes().startswith(prior))
        # No append to a bad ledger; no silent repair of historical evidence.
        for label, malformed in [('torn', b'{"kind":"torn"'), ('bad_link', b'{"kind":"beat","ts":"fixture","prev":"wrong"}\n')]:
            m, p = fresh('hold_' + label)
            load_original(m)('seed')
            with p.open('ab') as f:
                f.write(malformed)
            before = p.read_bytes()
            refused = False
            try:
                candidate(m)('reply')
            except (ValueError, RuntimeError, UnicodeError):
                refused = True
            check('candidate_holds_' + label, refused)
            check('candidate_preserves_' + label, p.read_bytes() == before)
    return dict(state='PASS_EXPECTED_OBSERVATIONS', checks=checks, passed=len(checks), total=len(checks),
                details=details, source_fragment_sha256=PIN,
                scope='Synthetic same-process concurrency and staged corruption; no model, server, or live data',
                production_modified=False, receiver_ack=False)


if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True, indent=2))
