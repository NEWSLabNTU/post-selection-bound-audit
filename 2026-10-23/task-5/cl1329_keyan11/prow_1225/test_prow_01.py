"""PC tests of prow_unpack_01.py and prow_compare_01.py on a synthetic record (research 11, 2026-12-25).
No real value: a made-up record with the layout accept30 checks.  Cases: T1 good path (unpack, compare 0 diffs,
compare --inject exactly 1 diff); T2 one byte of the fetched record changed -> X1 refuses; T3 one row cell holding a
3247-value list -> A3 refuses; T4 one W4 point moved by 1e-6 -> X2 (accept30) refuses; T5 remote RESULT not PASS ->
refused; T6 one value in the delivered table changed -> compare reports 1 diff and exits 1.
usage: python -I -B test_prow_01.py <accept30.py> <accept30 sha256> <scratch dir>"""
import base64
import contextlib
import hashlib
import io
import json
import math
import os
import random
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prow_compare_01 as C
import prow_unpack_01 as U

A30, A30SHA, SCR = sys.argv[1:4]
SEEDS = [20261006, 20261007, 20261008]
LABEL = '3 of three registered seeds pass'


def record(att, mutate=None):
    rnd = random.Random(7)
    rows, per = [], {}
    for s in SEEDS:
        b, n6, sv = rnd.uniform(5, 6), rnd.uniform(5, 6), rnd.uniform(4, 5)
        per[s] = dict(B=b, N6_S0=n6, S_S0=sv, W4=n6 - b, W2=sv - n6, W1=sv - b)
    for g in SEEDS + ['joint']:
        members = [g] if g != 'joint' else SEEDS
        vals = per[g] if g != 'joint' else {k: math.fsum(per[s][k] for s in SEEDS) / 3 for k in per[SEEDS[0]]}
        for k in U.MAIN:
            delta = None if g != 'joint' else 0.0512
            grp = 'seed' if g != 'joint' else 'joint'
            if k in ('W3', 'B_minus_W3'):
                rows.append(['NDPNet', LABEL, 'F0-29', 'mm', grp, members, delta, k, None, None, None, None,
                             'training unavailable'])
                continue
            v = vals[k]
            state = 'B' if (g == 'joint' and k in ('W1', 'W2', 'W4')) else None
            rows.append(['NDPNet', LABEL, 'F0-29', 'mm', grp, members, delta, k, v, [v - 0.1, v + 0.1], 0, state,
                         'available'])
    rec = dict(attempt=att + '-rejoin', session='ab' * 32, previous='cd' * 32, stage='primary',
               body=dict(pin='ef' * 32, passing=SEEDS, rows=rows))
    if mutate:
        mutate(rec)
    return json.dumps(rec).encode('utf-8')


def fetch_text(raws, results=('RESULT PASS', 'RESULT PASS'), flip=False):
    out = ['STEP host x']
    for (att, raw), res in zip(raws, results):
        b = bytearray(raw)
        h = hashlib.sha256(raw).hexdigest()
        if flip:
            b[40] ^= 1
        out += ['== ROOT /home/thsxw/cl1330_ndp_t1_%s_rejoin_r01' % att, 'PRIMARY_BYTES %d %s' % (len(raw), h),
                'PRIMARY_B64 ' + base64.b64encode(bytes(b)).decode('ascii'), res]
    return '\n'.join(out) + '\n'


def run_unpack(text, raws, name):
    d = os.path.join(SCR, name)
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(d)
    src = os.path.join(d, 'fetch.txt')
    open(src, 'w', encoding='utf-8').write(text)
    U.PIN = {att: hashlib.sha256(raw).hexdigest() for att, raw in raws}
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        try:
            rc = U.main([src, d, A30, '501', A30SHA])
        except U.Refused as e:
            print('REFUSED', e.args[0])
            rc = 2
    return rc, buf.getvalue(), d


def run_compare(args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = C.main(args)
    return rc, buf.getvalue().strip()


results = []


def case(name, ok, detail):
    results.append(ok)
    print('%s %s %s' % (name, 'PASS' if ok else 'FAIL', detail.strip().replace('\n', ' / ')[:300]))


R, F = 'NDPNet-T1-REHEARSAL-r08', 'NDPNet-CL1330-T1-a01'
good = [(R, record(R)), (F, record(F))]
rc, out, d = run_unpack(fetch_text(good), good, 't1')
case('T1a unpack', rc == 0 and 'RENDERED rows 32 claims C501-C532' in out, out)
rec_path = os.path.join(d, 'journal_primary_formal_a01.json')
md = os.path.join(d, 'TABLE_PRIMARY_NDP_T1_a01.md')
pin = hashlib.sha256(good[1][1]).hexdigest()
rc, out = run_compare([rec_path, pin, md])
case('T1b compare', rc == 0 and out.endswith('cells 288 diffs 0'), out)
rc, out = run_compare([rec_path, pin, md, '--inject'])
case('T1c compare --inject', rc == 0 and 'diffs 1 (injected)' in out, out)
claims = open(os.path.join(d, 'CLAIMS_TABLE_PRIMARY_NDP_T1_a01.txt'), encoding='utf-8').read().splitlines()
raw_text = good[1][1].decode('utf-8')
ok = len(claims) == 32 and all(c.split(' | ')[4][len('contains "'):-1] in raw_text for c in claims)
case('T1d claims', ok, '%d claim lines' % len(claims))

rc, out, _ = run_unpack(fetch_text(good, flip=True), good, 't2')
case('T2 X1 flipped byte', rc == 2 and 'REFUSED digest' in out, out)


def long_cell(rec):
    rec['body']['rows'][3][9] = [0.0] * 3247


bad3 = [(R, record(R)), (F, record(F, long_cell))]
rc, out, _ = run_unpack(fetch_text(bad3), bad3, 't3')
case('T3 A3 long list', rc == 2 and 'REFUSED row cell kind' in out, out)


def move_w4(rec):
    rec['body']['rows'][2][8] += 1e-6


bad4 = [(R, record(R)), (F, record(F, move_w4))]
rc, out, _ = run_unpack(fetch_text(bad4), bad4, 't4')
case('T4 X2 accept30', rc == 2 and 'REFUSED accept30' in out, out)

rc, out, _ = run_unpack(fetch_text(good, results=('RESULT PASS', 'RESULT HOLD views joint')), good, 't5')
case('T5 remote hold', rc == 2 and 'REFUSED remote result' in out, out)

md6 = os.path.join(d, 'TABLE_changed.md')
t = open(md, encoding='utf-8').read().splitlines(True)
row = t[5].split(' | ')
row[5] = '7'
t[5] = ' | '.join(row)
open(md6, 'w', encoding='utf-8', newline='\n').write(''.join(t))
rc, out = run_compare([rec_path, pin, md6])
case('T6 compare changed table', rc == 1 and out.endswith('diffs 1'), out)

print('TESTS %d/%d PASS' % (sum(results), len(results)))
sys.exit(0 if all(results) else 1)
