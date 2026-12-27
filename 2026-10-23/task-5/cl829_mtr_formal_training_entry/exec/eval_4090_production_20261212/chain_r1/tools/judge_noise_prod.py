"""Registered zero-amplitude gates over all windows of one seed (noise registration v1.0, addendum 01 item 1).  CPU, read-only, no labels.
usage: python -B judge_noise_prod.py V|R FORMAL_DIR ZERO_DIR EXPECTED_WINDOWS EXPECTED_ROWS OUT.json
V  zero N2: same windows, keys, input digests and batches as the formal ledger, all five outputs bit for bit.
R  zero N1 (N1b has the same zero inputs, batches and storage): every row against the formal S0 of its window: same input digest; returned six in the same order,
   largest |dx| or |dy| over 30 scored frames at most 1 mm; same Top-1.  Rows above 0.1 mm are listed: their cause has to be in the report before labels are read.
Exit 0 pass, 1 fail.  The rules are those of judge_noise.py (rehearsal), without its fixed names and counts."""
import json
import sys
from collections import Counter

import numpy as np

import compare_ledgers as C


def pairs(formal, zero):
    hf, rf = C.rows_of(formal)
    hz, rz = C.rows_of(zero)
    if hf['model'].get('checkpoint_sha256') != hz['model'].get('checkpoint_sha256') or hf['batch_size'] != hz['batch_size'] or hz['noise']['zero'] is not True:
        raise ValueError('checkpoint, batch or amplitude')
    f = {r['window_id']: r for r in rf}
    for r in rz:
        yield r['window_id'], C.shard(formal, f[r['window_id']]), C.shard(zero, r)


def v_gate(it):
    c, bad = Counter(), []
    for w, (a, sa), (b, sb) in it:
        same = len(a['top1']) == len(b['top1'])
        eq = C.rows_equal(a, b)[1] if same else np.zeros(len(a['top1']), dtype=bool)
        keys = same and all(np.array_equal(a[k], b[k]) for k in ('a_type', 'o_slot', 'i_index')) and sa['batches'] == sb['batches'] and sa['post_ids'] == sb['post_ids'] and sa['tensor_sha256'] == sb['tensor_sha256']
        c.update(windows=1, rows=len(eq), equal=int(eq.sum()), windows_same_inputs=int(keys))
        if not eq.all() or not keys:
            bad.append([w, int((~eq).sum())])
    return c, bad, c['rows'] == c['equal'] and c['windows'] == c['windows_same_inputs']


def r_gate(it):
    c, bad, six, sixtyfour = Counter(), [], 0.0, 0.0
    for w, (a, sa), (b, sb) in it:
        if (a['a_type'][0], a['o_slot'][0]) != (0, -1) and a['a_type'][0] != 0:
            raise ValueError('first action of the formal ledger is not S0')
        n = len(b['top1'])
        d64 = np.abs(b['traj'].astype(np.float64) - a['traj'][0]).reshape(n, -1).max(1) * 1e3
        order = (b['kept_ids'] == a['kept_ids'][0]).all(1)
        d6 = np.abs(b['kept_traj'][:, :, :30].astype(np.float64) - a['kept_traj'][0][:, :30]).reshape(n, -1).max(1) * 1e3
        top = b['top1'] != a['top1'][0]
        inp = np.array([x != sa['tensor_sha256'][0] for x in sb['tensor_sha256']])
        fail = ~order | (d6 > 1) | top | inp
        c.update(windows=1, rows=n, input_differs=int(inp.sum()), kept_order_changes=int((~order).sum()), top1_changes=int(top.sum()), six_above_1mm=int((d6 > 1).sum()),
                 six_above_01mm=int((d6 > .1).sum()), all64_above_1mm=int((d64 > 1).sum()), all64_above_01mm=int((d64 > .1).sum()), rows_failing=int(fail.sum()))
        six, sixtyfour = max(six, float(d6.max())), max(sixtyfour, float(d64.max()))
        if (d6 > .1).any() or fail.any():
            bad.append([w, int((d6 > .1).sum()), int(fail.sum()), float(d6.max())])
    c = dict(c, largest_six_mm=six, largest_64_mm=sixtyfour)
    return c, bad, c['rows_failing'] == 0


if __name__ == '__main__':
    what, formal, zero, windows, rows, out = sys.argv[1:]
    c, listed, ok = (v_gate if what == 'V' else r_gate)(pairs(formal, zero))
    ok = bool(ok and c['windows'] == int(windows) and c['rows'] == int(rows))
    res = {'gate': what, 'pass': ok, 'counts': dict(c), 'windows_listed': listed[:500], 'n_windows_listed': len(listed), 'cause_needed': what == 'R' and c['six_above_01mm'] > 0}
    with open(out, 'x', encoding='utf-8') as f:
        f.write(json.dumps(res, indent=1, sort_keys=True) + '\n')
    print('%s GATE %s %s' % ('PASS' if ok else 'FAIL', what, json.dumps(dict(c), sort_keys=True)), 'CAUSE_NEEDED' if res['cause_needed'] else '')
    sys.exit(0 if ok else 1)
