"""Tests of readback_ledger.py and judge_noise_prod.py on the stored 32-window check ledgers of 118.  CPU, read-only, no labels.
usage: python -B test_cpu_tools.py CHECKS_ROOT WINDOWS.jsonl WORK_DIR(new)"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

import judge_noise_prod as J
import readback_ledger as B

O, LIST, W = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
W.mkdir(parents=True)
ok = []


def check(name, good, note=''):
    ok.append(bool(good))
    print('PASS' if good else 'FAIL', name, note, flush=True)


F, Z2, Z1, A1, N1 = (str(O / ('gpu1_%s_s06' % n)) for n in ('formal_off', 'noise_n2_zero', 'noise_n1_zero', 'noise_n2_a1', 'noise_n1_a0'))
job = lambda d: hashlib.sha256((Path(d) / 'JOB.json').read_bytes()).hexdigest()
rows = [json.loads(x) for x in LIST.read_text(encoding='utf-8').splitlines()]
sub = ''.join(json.dumps(rows[k * 2915 // 32]) + '\n' for k in range(32)).encode()
(W / 'LIST32.jsonl').write_bytes(sub)
L, S = str(W / 'LIST32.jsonl'), hashlib.sha256(sub).hexdigest()
check('self-test of the read-back', B.selftest(F))
for name, d, n, a in (('formal', F, 32, 18832), ('certificate', str(O / 'gpu1_cert_off_s06'), 32, 18832), ('noise N2', A1, 32, 18832), ('noise N1', N1, 18, 18042)):
    r = B.full(d, '0' * 64 + ',' + job(d), L, S, n, a)
    check('read-back of the stored %s ledger' % name, r['pass'] and r['windows'] == n and r['actions'] == a, {k: r[k] for k in ('largest_probability_sum_error', 'packing', 'problems')})
check('one action fewer than expected fails', not B.full(F, job(F), L, S, 32, 18833)['pass'])
check('another job digest fails', B.full(F, '0' * 64, L, S, 32, 18832)['problems'] == ['job digest'])
check('a shorter window list fails', not B.full(F, job(F), str(LIST), hashlib.sha256(LIST.read_bytes()).hexdigest(), 2915, 18832)['pass'])
check('another list digest fails', not B.full(F, job(F), L, '0' * 64, 32, 18832)['pass'])


def changed(it, at, f):
    for i, (w, a, (b, sb)) in enumerate(it):
        if i == at:
            b, sb = {k: v.copy() for k, v in b.items()}, json.loads(json.dumps(sb))
            f(b, sb)
        yield w, a, (b, sb)


c, bad, good = J.v_gate(J.pairs(F, Z2))
check('V passes on the stored zero N2', good and c['rows'] == c['equal'] == 18832 and c['windows'] == 32 and not bad, dict(c))


def last_bit(b, sb):
    b['probs'][3, 9] = np.nextafter(b['probs'][3, 9], np.float32(2))


c, bad, good = J.v_gate(changed(J.pairs(F, Z2), 5, last_bit))
check('V fails on one last bit of one probability', not good and c['equal'] == 18831 and len(bad) == 1)
try:
    J.v_gate(J.pairs(F, A1))
    check('V refuses a ledger with an amplitude', False)
except ValueError:
    check('V refuses a ledger with an amplitude', True)
c, bad, good = J.r_gate(J.pairs(F, Z1))
check('R passes on the stored zero N1 and finds the numbers of the rehearsal', good and c['rows'] == 18042 and round(c['largest_six_mm'], 5) == 0.02289 and round(c['largest_64_mm'], 5) == 0.04196 and c['six_above_01mm'] == 0, c)
for name, f, want, count in (('2 mm in one returned trajectory', lambda b, s: b['kept_traj'].__setitem__((4, 5, 29, 1), b['kept_traj'][4, 5, 29, 1] + 2e-3), False, 1), ('0.5 mm in one returned trajectory', lambda b, s: b['kept_traj'].__setitem__((4, 5, 29, 1), b['kept_traj'][4, 5, 29, 1] + 5e-4), True, 1),
                             ('another Top-1', lambda b, s: b['top1'].__setitem__(2, (b['top1'][2] + 1) % 64), False, 0), ('another order of the six', lambda b, s: b['kept_ids'].__setitem__(1, b['kept_ids'][1][::-1].copy()), False, 0),
                             ('another input digest', lambda b, s: s['tensor_sha256'].__setitem__(0, '0' * 64), False, 0)):
    c, bad, good = J.r_gate(changed(J.pairs(F, Z1), 7, f))
    check('R, %s: %s' % (name, 'passes and is listed' if want else 'fails'), good is want and len(bad) == 1 and c['six_above_01mm'] == count)
print('CPU_TOOLS %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))
sys.exit(0 if all(ok) else 1)
