"""CL715 self-tests of the comparison code (own tools; acceptance plan rows A* and B).

Part 'numpy' (no tool import, runs anywhere):
  N1 row_compare: identical arrays -> bitwise, all maxima 0; one trajectory element moved by one float32 ulp -> not bitwise, max > 0;
     one probability moved by one ulp -> not bitwise.
  N2 compare_window_b: formal 'full' layout whose frames 30-59 and parameters 2-4 hold large values, new = formal[:, :, :30, :2]
     -> all quantities 0 (no 60/30-frame misalignment); one coordinate of a Top-1 trajectory moved by one ulp -> max |dxy| > 0,
     Top-1 distance > 0, Top-1 unchanged; probabilities changed so that one action's Top-1 flips -> top1_different == 1.
Part 'ledger' (on 241, needs the deployed cl131 on PYTHONPATH): copies two shards of a formal ledger into a new test dir as a
  two-window 'formal' ledger, writes two new-format (xy30) ledgers from them: 'same' (exact slice) and 'flip' (one coordinate's last
  mantissa bit flipped), then runs cl715_b_compare.compare_ledgers:
  L1 formal vs same -> every quantity 0 and no Top-1 change (must pass);
  L2 formal vs flip -> max |dxy| > 0 and Top-1 distance > 0 (must fail, i.e. the difference is reported).
usage: python -B cl715_selftest.py numpy OUT.json
       python -B cl715_selftest.py ledger OUT.json FORMAL_LEDGER_DIR NEW_TEST_DIR
"""
import hashlib
import io
import json
import os
import shutil
import sys

import numpy as np

import cl715_lib as X


def ulp_up(x):
    return np.nextafter(np.float32(x), np.float32(np.inf), dtype=np.float32)


def part_numpy():
    rng = np.random.default_rng(715)
    res = {}
    t = rng.normal(size=(6, 60, 5)).astype(np.float32)
    p = rng.dirichlet(np.ones(6)).astype(np.float32)
    r = X.row_compare(t, p, t.copy(), p.copy())
    res['N1_identical'] = r['bitwise'] and r['max_traj_all'] == 0 and r['max_probs'] == 0
    t2 = t.copy(); t2[3, 40, 4] = ulp_up(t2[3, 40, 4])
    r = X.row_compare(t2, p, t, p)
    res['N1_traj_ulp_reported'] = (not r['bitwise']) and r['max_traj_all'] > 0 and r['max_traj_xy30'] == 0
    p2 = p.copy(); p2[2] = ulp_up(p2[2])
    r = X.row_compare(t, p2, t, p)
    res['N1_prob_ulp_reported'] = (not r['bitwise']) and r['max_probs'] > 0
    n = 7
    ft = rng.normal(size=(n, 6, 60, 5)).astype(np.float32)
    ft[:, :, 30:, :] = 1e6
    ft[:, :, :, 2:] = -1e6
    fp = rng.dirichlet(np.ones(6), size=n).astype(np.float32)
    nt = np.ascontiguousarray(ft[:, :, :30, :2])
    st, d = X.compare_window_b(ft, fp, nt, fp.copy())
    res['N2_same_all_zero'] = (st['max_abs_xy30_all_modes'] == 0 and st['max_abs_probs'] == 0 and st['top1_different'] == 0
                               and st['max_top1_mean_dist_mm'] == 0 and st['n_dist_gt_0p01mm'] == 0 and bool(np.all(d == 0)))
    nt2 = nt.copy()
    k = int(X.top1(fp[0:1])[0])
    nt2[0, k, 5, 1] = ulp_up(nt2[0, k, 5, 1])
    st, d = X.compare_window_b(ft, fp, nt2, fp)
    res['N2_ulp_reported'] = st['max_abs_xy30_all_modes'] > 0 and st['max_top1_mean_dist_mm'] > 0 and st['top1_different'] == 0
    fp3 = fp.copy()
    j = int(X.top1(fp3[1:2])[0])
    other = (j + 1) % 6
    fp3[1, other] = fp3[1, j] + 0.5
    st, d = X.compare_window_b(ft, fp, nt, fp3)
    res['N2_top1_flip_counted'] = st['top1_different'] == 1 and bool(np.isnan(d[1]))
    return res


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def write_ledger(dst, header, rows, arrays_by_wid, side_by_wid, transform):
    os.makedirs(os.path.join(dst, 'w'))
    with open(os.path.join(dst, 'HEADER.json'), 'x', encoding='utf-8') as fh:
        fh.write(json.dumps(header))
    with open(os.path.join(dst, 'LEDGER.jsonl'), 'x', encoding='utf-8') as fh:
        for row in rows:
            out = transform(row['window_id'], dict(arrays_by_wid[row['window_id']]))
            buf = io.BytesIO()
            np.savez(buf, side_json=np.frombuffer(json.dumps(side_by_wid[row['window_id']]).encode('utf-8'), dtype=np.uint8), **out)
            data = buf.getvalue()
            with open(os.path.join(dst, row['file']), 'xb') as fb:
                fb.write(data)
            fh.write(json.dumps(dict(row, sha256=sha256_bytes(data))) + '\n')


def part_ledger(formal, newdir):
    from cl131 import ledger as L
    from cl131.common import load_json
    import cl715_b_compare as B
    os.makedirs(newdir)
    fheader = load_json(os.path.join(formal, 'HEADER.json'))
    rows = [r for _, r in sorted(L._ledger_rows(formal).items())][:2]
    arrays, sides = {}, {}
    for r in rows:
        arrays[r['window_id']], sides[r['window_id']] = L.load_shard(formal, r)
    fsub = os.path.join(newdir, 'formal_subset')
    write_ledger(fsub, fheader, rows, arrays, sides, lambda wid, a: a)
    nh = dict(fheader, batch_size=1, store='xy30')

    def to_xy30(wid, a):
        a['traj'] = np.ascontiguousarray(a['traj'][:, :, :30, :2])
        return a

    flip_wid = rows[0]['window_id']

    def to_xy30_flip(wid, a):
        a = to_xy30(wid, a)
        if wid == flip_wid:
            k = int(a['top1'][0])
            v = a['traj'][0, k, 0, 0:1].view(np.uint32)
            v ^= np.uint32(1)
        return a

    write_ledger(os.path.join(newdir, 'new_same'), nh, rows, arrays, sides, to_xy30)
    write_ledger(os.path.join(newdir, 'new_flip'), nh, rows, arrays, sides, to_xy30_flip)
    r1 = B.compare_ledgers(fsub, os.path.join(newdir, 'new_same'), os.path.join(newdir, 'cmp_same'))
    r2 = B.compare_ledgers(fsub, os.path.join(newdir, 'new_flip'), os.path.join(newdir, 'cmp_flip'))
    t1, t2 = r1['totals'], r2['totals']
    return {'windows': [r['window_id'] for r in rows], 'actions': t1.get('actions'),
            'L1_same_all_zero': (r1['windows_compared'] == 2 and t1['max_abs_xy30_all_modes'] == 0 and t1['max_abs_probs'] == 0
                                 and t1['top1_different'] == 0 and t1['max_top1_mean_dist_mm'] == 0),
            'L2_flip_reported': (r2['windows_compared'] == 2 and t2['max_abs_xy30_all_modes'] > 0 and t2['max_top1_mean_dist_mm'] > 0),
            'L2_values': {k: t2[k] for k in ('max_abs_xy30_all_modes', 'max_top1_mean_dist_mm', 'top1_different')}}


def main():
    part, out = sys.argv[1], sys.argv[2]
    if os.path.exists(out):
        print('STOP: output exists'); return 2
    res = part_numpy() if part == 'numpy' else part_ledger(sys.argv[3], sys.argv[4])
    flags = [v for k, v in res.items() if k[:2] in ('N1', 'N2', 'L1', 'L2') and isinstance(v, bool)]
    res['ALL_PASS'] = bool(flags) and all(flags)
    X.write_new(out, X.canonical(res) + '\n')
    print(json.dumps(res))
    return 0 if res['ALL_PASS'] else 1


if __name__ == '__main__':
    sys.exit(main())
