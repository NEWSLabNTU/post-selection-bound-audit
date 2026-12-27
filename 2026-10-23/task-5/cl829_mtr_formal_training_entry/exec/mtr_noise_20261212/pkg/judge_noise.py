"""Registered zero-amplitude gates on the rehearsal ledgers, plus negative control and timing.  CPU, read-only, no labels.
usage: python -B judge_noise.py CHECKS_ROOT TOOLS_DIR
V  zero N2 equals the formal ledger bit for bit (predictions, action keys, input digests, batches); 0.1 m N2 must differ (negative control)
R  every zero N1 row against the formal S0 of its window: returned six, 30 scored frames, largest |dx| or |dy| <= 1 mm and the same Top-1; above 0.1 mm a cause is needed.
   The same over all 64 queries is reported, not judged."""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, sys.argv[2])
import compare_ledgers as C

O = Path(sys.argv[1])
F, Z2, Z1 = (O / ('gpu1_%s_s06' % n) for n in ('formal_off', 'noise_n2_zero', 'noise_n1_zero'))


def load(d):
    _, rows = C.rows_of(str(d))
    return {r['window_id']: r for r in rows}


def v_gate(other):
    f, z, c = load(F), load(other), Counter()
    for w in f:
        a, sa = C.shard(str(F), f[w])
        b, sb = C.shard(str(other), z[w])
        eq = C.rows_equal(a, b)[1] if len(a['top1']) == len(b['top1']) else np.zeros(len(a['top1']), dtype=bool)
        c['rows'] += len(eq)
        c['equal'] += int(eq.sum())
        c['same_keys_and_batches'] += sa['batches'] == sb['batches'] and sa['post_ids'] == sb['post_ids'] and all((a[k] == b[k]).all() for k in ('a_type', 'o_slot', 'i_index'))
        c['same_inputs'] += sa['tensor_sha256'] == sb['tensor_sha256']
        c['windows'] += 1
    return c


ok = []
v = v_gate(Z2)
ok.append(v['rows'] == v['equal'] == 18832 and v['windows'] == v['same_keys_and_batches'] == v['same_inputs'] == 32)
print('PASS' if ok[-1] else 'FAIL', 'V zero N2 equals the formal ledger', json.dumps(v, sort_keys=True))
n = v_gate(O / 'gpu1_noise_n2_a1_s06')
ok.append(n['equal'] < n['rows'] and n['same_inputs'] == 0)
print('PASS' if ok[-1] else 'FAIL', 'negative control: 0.1 m N2 differs', json.dumps(n, sort_keys=True))
f, z = load(F), load(Z1)
r, worst = Counter(), []
for w in z:
    a, sa = C.shard(str(F), f[w])
    b, sb = C.shard(str(Z1), z[w])
    s0 = {k: a[k][0] for k in C.KEYS}
    r['rows'] += len(b['top1'])
    r['input_differs'] += sum(x != sa['tensor_sha256'][0] for x in sb['tensor_sha256'])
    d64 = np.abs(b['traj'].astype(np.float64) - s0['traj']).reshape(len(b['traj']), -1).max(axis=1) * 1000
    same_ids = (b['kept_ids'] == s0['kept_ids']).all(axis=1)
    d6 = np.where(same_ids, np.abs(b['kept_traj'].astype(np.float64) - s0['kept_traj']).reshape(len(b['traj']), -1).max(axis=1) * 1000, np.inf)
    full = np.concatenate([np.full(s, s) for s in sb['batches']]) == sa['batches'][0]
    eq = (b['traj'] == s0['traj']).reshape(len(full), -1).all(axis=1)
    r['same_batch_size_rows'] += int(full.sum())
    r['same_batch_size_bitwise'] += int((eq & full).sum())
    r['top1_changes'] += int((b['top1'] != s0['top1']).sum())
    r['kept_order_changes'] += int((~same_ids).sum())
    r['six_above_0.1mm'] += int((d6 > .1).sum())
    r['six_above_1mm'] += int((d6 > 1).sum())
    r['64_above_0.1mm'] += int((d64 > .1).sum())
    r['64_above_1mm'] += int((d64 > 1).sum())
    worst.append((float(d6.max()), float(d64.max()), w[:10]))
ok.append(r['six_above_1mm'] == r['top1_changes'] == r['input_differs'] == 0)
print('PASS' if ok[-1] else 'FAIL', 'R zero N1 against the formal S0', json.dumps(r, sort_keys=True), 'max six mm %.4g, max 64 mm %.4g' % (max(x[0] for x in worst), max(x[1] for x in worst)))
print('R_NEEDS_CAUSE', r['six_above_0.1mm'] > 0)
for p in sorted(O.glob('gpu1_noise_*_s06/RESULT.json')):
    x = json.loads(p.read_text())
    print('JOB', x['job'], 'windows', x['windows'], 'rows', x['actions'], 'rows/s %.1f' % (x['actions'] / x['since_go_s']), 'MB', round(x['bytes'] / 1e6))
print('NOISE_GATES', 'PASS' if all(ok) else 'FAIL')
