"""CL429 synthetic pass (brief, constraint 7): four checks only, on small arrays with the fields, dtypes and shapes of
RECORDS.npz.  Never touches the sealed file.

  1. layer at a cut point: v0 equal to a cut goes to the upper layer (counts in META equal the 'count of cuts <= v0'
     rule and differ from the tie-down rule); the independent recomputation is bitwise equal;
  2. a layer with fewer than 5 records stops (E411) and writes no table;
  3. a non-finite value stops (E412) and writes no table for that seed;
  4. CorrectionTable loads the check-1 tables and passes its own check (cl429_ctcheck.py).

usage: python cl429_synth.py WORKDIR      (WORKDIR must not exist)
"""
import hashlib
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SEEDS = (20261006, 20261007, 20261008)
PY = sys.executable


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def tier3(v):
    return np.where(v < 0.5, 0, np.where(v < 5.0, 1, 2)).astype(np.int64)


def make(path, v0, rng, nan_seed=None):
    n = len(v0)
    a0 = rng.normal(0.0, 1.0, n)
    rec = {'root_index': np.sort(rng.integers(0, 3, n)).astype(np.int64),
           'group': np.array(['g%06d' % i for i in range(n)], dtype='<U18'),
           'v0': np.asarray(v0, dtype=np.float64), 'a0': a0,
           'a0_tier': np.where(a0 < -0.5, 0, np.where(a0 > 0.5, 2, 1)).astype(np.int64),
           'tier_p3': tier3(np.asarray(v0)), 'u': rng.normal(0, 1, (n, 30, 2))}
    for s in SEEDS:
        e = rng.normal(0.1 * (s % 7), 1.0, (n, 30, 2))
        if s == nan_seed:
            e[int(np.flatnonzero(np.asarray(v0) >= 0.5)[0]), 7, 1] = np.nan
        rec['e_%d' % s] = e
        rec['e_mix_%d' % s] = rng.normal(0, 1, (n, 30, 2))
        rec['ade_%d' % s] = np.abs(rng.normal(500, 100, n))
    np.savez(path, **rec)
    return sha(path)


def run(args):
    p = subprocess.run([PY, '-B'] + args, capture_output=True, text=True, cwd=HERE)
    lines = [json.loads(x) for x in p.stdout.splitlines() if x.strip()]
    return p.returncode, lines, p.stderr


def tables_written(d):
    return sorted(f for f in os.listdir(d) if f.startswith('C_TRAIN_')) if os.path.isdir(d) else []


def main():
    work = sys.argv[1]
    os.makedirs(work, mode=0o700)
    rng = np.random.default_rng(429)
    res = {}

    # ---- 1: ties at the cut points
    m = 1000
    v = 1.0 + np.arange(m) / 100.0
    tie_vals = []
    for k in range(1, 10):
        c = 99.9 * k                                   # numpy linear virtual index (n - 1) * k / 10
        j0, j1 = int(c) - 5, int(c) + 6
        v[j0:j1 + 1] = v[j0]
        tie_vals.append(float(v[j0]))
    slow = rng.uniform(0.0, 0.49, 200)
    v0 = np.concatenate([v, slow])[rng.permutation(m + 200)]
    p1 = os.path.join(work, 'synth1.npz'); h1 = make(p1, v0, rng)
    o1 = os.path.join(work, 'out1')
    rc, out, err = run(['cl429_tables.py', '--input', p1, '--input-sha256', h1, '--out', o1])
    ok1 = rc == 0
    detail = {}
    if ok1:
        fast = v0[v0 >= 0.5]
        for s in SEEDS:
            meta = json.load(open(os.path.join(o1, 'C_TRAIN_%d_META.json' % s)))
            cuts = [float(x) for x in meta['cuts_repr']]
            up = [int(sum(1 for x in fast if sum(c <= x for c in cuts) == k)) for k in range(10)]
            down = [int(sum(1 for x in fast if sum(c < x for c in cuts) == k)) for k in range(10)]
            on_cut = int(sum(1 for x in fast if x in cuts))
            detail[s] = {'cuts_equal_tie_values': cuts == tie_vals, 'counts_follow_upper_rule': meta['layer_counts'] == up,
                         'rules_differ': up != down, 'records_on_a_cut': on_cut}
            ok1 &= all(v_ for k_, v_ in detail[s].items() if k_ != 'records_on_a_cut') and on_cut > 0
        rc_r, out_r, _ = run(['cl429_recompute.py', '--input', p1, '--tables', o1])
        detail['independent_recompute_bitwise_equal'] = rc_r == 0 and out_r[-1].get('all_bitwise_equal') is True
        ok1 &= detail['independent_recompute_bitwise_equal']
    res['1_cut_point_upper_layer'] = {'pass': bool(ok1), 'rc': rc, 'detail': {str(k): v_ for k, v_ in detail.items()}}

    # ---- 2: a layer with fewer than 5 records
    v0 = np.concatenate([rng.uniform(0.5, 20.0, 40), rng.uniform(0.0, 0.49, 30)])
    p2 = os.path.join(work, 'synth2.npz'); h2 = make(p2, v0, rng)
    o2 = os.path.join(work, 'out2')
    rc, out, err = run(['cl429_tables.py', '--input', p2, '--input-sha256', h2, '--out', o2])
    stop = [x for x in out if x.get('ev') == 'stop']
    res['2_layer_below_5_stops'] = {'pass': rc == 3 and len(stop) == 1 and stop[0]['code'] == 'E411' and not tables_written(o2),
                                    'rc': rc, 'stop': stop, 'tables_written': tables_written(o2)}

    # ---- 3: a non-finite value in seed 20261006's e
    v0 = np.concatenate([rng.uniform(0.5, 20.0, 300), rng.uniform(0.0, 0.49, 50)])
    p3 = os.path.join(work, 'synth3.npz'); h3 = make(p3, v0, rng, nan_seed=20261006)
    o3 = os.path.join(work, 'out3')
    rc, out, err = run(['cl429_tables.py', '--input', p3, '--input-sha256', h3, '--out', o3])
    stop = [x for x in out if x.get('ev') == 'stop']
    res['3_non_finite_stops'] = {'pass': rc == 3 and len(stop) == 1 and stop[0]['code'] == 'E412' and not tables_written(o3),
                                 'rc': rc, 'stop': stop, 'tables_written': tables_written(o3)}

    # ---- 4: CorrectionTable on the check-1 tables
    rc, out, err = run(['cl429_ctcheck.py', '--input', p1, '--tables', o1])
    res['4_correction_table_loads'] = {'pass': rc == 0 and out[-1].get('all_ok') is True, 'rc': rc,
                                       'per_seed': [x for x in out if x.get('ev') == 'correction_table']}

    res['all_pass'] = all(v_['pass'] for v_ in res.values())
    with open(os.path.join(work, 'SYNTH_RESULT.json'), 'w') as f:
        json.dump(res, f, indent=1, sort_keys=True)
    print(json.dumps(res, sort_keys=True))
    return 0 if res['all_pass'] else 1


if __name__ == '__main__':
    sys.exit(main())
