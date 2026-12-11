"""CL999D step 2 positive controls, on 241: compare the dev control cache and ledger with the formal dev ones.
Prints counts and verdicts only (no window names).

usage: python -I -B ctl_check.py cache CTL_CACHE FORMAL_CACHE N
       python -I -B ctl_check.py ledger CTL_LEDGER FORMAL_LEDGER WRONG_FORMAL_LEDGER

cache:  HEADER.json bytes equal; WINDOWS.jsonl equal to the first N lines of the formal index (byte for byte); every
        meta/npz file the control lists hashes to its row and equals the formal file of the same name.
        Self-test that must fail: the control rows against formal lines N+1..2N (expected 0 equal).
ledger: for every window of the control ledger, its LEDGER.jsonl line equals the formal line of the same window (byte
        for byte), its shard hashes to its row and equals the formal shard; HEADER.json equality is reported.
        Self-test that must fail: the same rows against another system's formal ledger (expected 0 equal).
"""
import hashlib
import json
import os
import sys


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def lines(p):
    with open(p, 'rb') as f:
        return [l for l in f.read().split(b'\n') if l]


def cache(ctl, formal, n):
    ok = True
    hdr = open(os.path.join(ctl, 'HEADER.json'), 'rb').read() == open(os.path.join(formal, 'HEADER.json'), 'rb').read()
    print('cache HEADER.json bytes equal to formal: %s (control %s)' % ('yes' if hdr else 'no', sha_file(os.path.join(ctl, 'HEADER.json'))))
    mine, theirs = lines(os.path.join(ctl, 'WINDOWS.jsonl')), lines(os.path.join(formal, 'WINDOWS.jsonl'))
    eq = sum(1 for a, b in zip(mine, theirs[:n]) if a == b)
    print('cache index rows %d (expected %d); equal to formal first %d lines: %d' % (len(mine), n, n, eq))
    files = same = hashed = 0
    for l in mine:
        r = json.loads(l)
        for k, s in (('meta_file', 'meta_sha256'), ('npz_file', 'npz_sha256')):
            if r.get(k):
                files += 1
                p, q = os.path.join(ctl, r[k]), os.path.join(formal, r[k])
                hashed += sha_file(p) == r[s]
                same += open(p, 'rb').read() == open(q, 'rb').read()
    print('cache files listed %d; hash to their row %d; bytes equal to the formal file %d' % (files, hashed, same))
    shifted = sum(1 for a, b in zip(mine, theirs[n:2 * n]) if a == b)
    print('self-test (must find 0): control rows equal to formal lines %d..%d: %d' % (n + 1, 2 * n, shifted))
    ok = hdr and len(mine) == n and eq == n and files == hashed == same and files > 0 and shifted == 0
    print('CACHE CONTROL VERDICT: %s' % ('PASS' if ok else 'FAIL'))
    return ok


def ledger(ctl, formal, wrong):
    hdr = open(os.path.join(ctl, 'HEADER.json'), 'rb').read() == open(os.path.join(formal, 'HEADER.json'), 'rb').read()
    print('ledger HEADER.json bytes equal to formal: %s (control %s)' % ('yes' if hdr else 'no', sha_file(os.path.join(ctl, 'HEADER.json'))))
    mine = lines(os.path.join(ctl, 'LEDGER.jsonl'))
    by_f = {json.loads(l)['window_id']: l for l in lines(os.path.join(formal, 'LEDGER.jsonl'))}
    by_w = {json.loads(l)['window_id']: l for l in lines(os.path.join(wrong, 'LEDGER.jsonl'))}
    eq = hashed = same = actions = wrong_eq = 0
    for l in mine:
        r = json.loads(l)
        eq += by_f.get(r['window_id']) == l
        wrong_eq += by_w.get(r['window_id']) == l
        p = os.path.join(ctl, r['file'])
        hashed += sha_file(p) == r['sha256']
        same += open(p, 'rb').read() == open(os.path.join(formal, r['file']), 'rb').read()
        actions += int(r['n_actions'])
    print('ledger rows %d; actions %d; rows equal to the formal row of the same window %d; shards hash to row %d; '
          'shard bytes equal to formal %d' % (len(mine), actions, eq, hashed, same))
    print('self-test (must find 0): rows equal to the other system formal row: %d' % wrong_eq)
    ok = len(mine) > 0 and eq == hashed == same == len(mine) and wrong_eq == 0
    print('LEDGER CONTROL VERDICT: %s (header equality reported, not required)' % ('PASS' if ok else 'FAIL'))
    return ok


if __name__ == '__main__':
    mode = sys.argv[1]
    r = cache(sys.argv[2], sys.argv[3], int(sys.argv[4])) if mode == 'cache' else ledger(sys.argv[2], sys.argv[3], sys.argv[4])
    sys.exit(0 if r else 1)
