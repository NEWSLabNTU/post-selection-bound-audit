"""CL715 plan addendum 01, row K0: reading rule CL716 (a0d1b29a) section 3 item 1 for one seed, label-free, CPU only.

The registered two-level line reads the maximum coordinate difference over the six modes and the first 30 frames ("> 1 mm, or any
Top-1 index different: not read, find the cause first; > 0.1 mm: find out and write it in the report"). The B comparison gave only
the overall maximum. This script locates where the per-action maxima above 0.1 mm sit. It reads only the two ledgers' shards through
the deployed ledger.load_shard (SHA verified against each LEDGER.jsonl). It calls no scoring function and opens no truth or label file.

Per action a, with modes paired by index (mode j of the formal ledger against mode j of the batch-1 ledger, as in the B comparison):
  m(a)     = max over the 6 modes, the first 30 frames and x/y of |formal - batch-1| (mm);
  m_t1(a)  = the same maximum restricted to the formal Top-1 mode;
  where m(a) sits: mode probability rank in the formal ledger (0 = Top-1; stable descending order, lowest index first on ties,
           the model_adapter.top1 convention), frame index 0..29, coordinate (0 = x, 1 = y).
Reported: quantiles of m and m_t1; for m > 0.1 mm the counts by mode rank, by frame, by coordinate, by batch group (full batch,
last row of a full batch, partial last batch) and by action type; the 10 largest m with window id, action index, type, rank, frame,
coordinate, m, m_t1 and e (Top-1 30-frame mean distance, mm). Differences, counts and ranks only: no trajectory values, no probabilities.
usage: python -B cl715_b_locate.py --formal DIR --new DIR --out NEW.json
       python -B cl715_b_locate.py --selftest NEW.json
"""
import argparse
import json
import os
import sys
import time

import numpy as np

import cl715_cert as C
import cl715_lib as X

TYPE_NAMES = {0: 'S0', 1: 'D', 2: 'R'}
TOP_N = 10


def mode_ranks(probs):
    """rank[i, j] = probability rank of mode j for action i (0 = Top-1), stable descending."""
    p = np.asarray(probs, dtype=np.float64)
    order = np.argsort(-p, axis=1, kind='stable')
    rank = np.empty_like(order)
    rows = np.arange(p.shape[0])[:, None]
    rank[rows, order] = np.arange(p.shape[1])[None, :]
    return rank


def locate_window(f_traj, f_probs, n_traj, n_probs):
    """Per action: m, m_t1, rank at max, frame at max, coord at max, e. Shapes as in cl715_lib.compare_window_b."""
    fx = np.asarray(f_traj)[:, :, 0:30, 0:2].astype(np.float64)
    nx = np.asarray(n_traj)[:, :, 0:30, 0:2].astype(np.float64)
    if fx.shape != nx.shape:
        raise ValueError('trajectory shapes differ after slicing: %s vs %s' % (fx.shape, nx.shape))
    n, modes = fx.shape[0], fx.shape[1]
    ad = np.abs(fx - nx) * 1000.0                                   # (n, modes, 30, 2) mm
    flat = ad.reshape(n, -1)
    arg = np.argmax(flat, axis=1)
    m = flat[np.arange(n), arg]
    mode_at, frame_at, coord_at = np.unravel_index(arg, (modes, 30, 2))
    t1f, t1n = X.top1(f_probs), X.top1(n_probs)
    m_t1 = ad[np.arange(n), t1f.astype(np.int64)].reshape(n, -1).max(axis=1)
    rank = mode_ranks(f_probs)
    rank_at = rank[np.arange(n), mode_at]
    e = np.full(n, np.nan)
    same = t1f == t1n
    if same.any():
        e[same] = C.e_per_action(fx[same], t1f[same], nx[same], t1n[same])
    return {'m': m, 'm_t1': m_t1, 'rank_at': rank_at, 'frame_at': frame_at, 'coord_at': coord_at, 'e': e,
            'top1_different': int((~same).sum())}


class Accumulator:
    def __init__(self):
        self.m, self.m_t1 = [], []
        self.n_gt = 0
        self.rank = np.zeros(6, dtype=np.int64)
        self.frame = np.zeros(30, dtype=np.int64)
        self.coord = np.zeros(2, dtype=np.int64)
        self.groups = {'full_batch': 0, 'last_row_of_full_batch': 0, 'partial_last_batch': 0}
        self.types = {'S0': 0, 'D': 0, 'R': 0}
        self.top = []                                               # (m, record)
        self.top1_different = 0
        self.windows = 0

    def add(self, wid, a_type, loc):
        self.windows += 1
        self.top1_different += loc['top1_different']
        m = loc['m']
        self.m.append(m)
        self.m_t1.append(loc['m_t1'])
        full, last_row = C.batch_groups(len(m))
        sel = np.nonzero(m > 0.1)[0]
        self.n_gt += len(sel)
        for j in sel:
            self.rank[int(loc['rank_at'][j])] += 1
            self.frame[int(loc['frame_at'][j])] += 1
            self.coord[int(loc['coord_at'][j])] += 1
            if not full[j]:
                self.groups['partial_last_batch'] += 1
            elif last_row[j]:
                self.groups['last_row_of_full_batch'] += 1
            else:
                self.groups['full_batch'] += 1
            self.types[TYPE_NAMES[int(a_type[j])]] += 1
        for j in np.argsort(-m, kind='stable')[:TOP_N]:
            rec = {'window_id': wid, 'action_index': int(j), 'a_type': TYPE_NAMES[int(a_type[j])],
                   'mode_rank': int(loc['rank_at'][j]), 'frame': int(loc['frame_at'][j]), 'coord': 'xy'[int(loc['coord_at'][j])],
                   'm_mm': float(m[j]), 'm_top1_mode_mm': float(loc['m_t1'][j]),
                   'e_mm': None if np.isnan(loc['e'][j]) else float(loc['e'][j])}
            self.top.append((float(m[j]), rec))
        self.top = sorted(self.top, key=lambda t: -t[0])[:TOP_N]

    def result(self):
        m = np.concatenate(self.m) if self.m else np.zeros(0)
        mt = np.concatenate(self.m_t1) if self.m_t1 else np.zeros(0)
        return {'windows': self.windows, 'actions': int(m.size), 'top1_different': self.top1_different,
                'm_all_modes_mm': C.quantiles(m), 'm_top1_mode_mm': C.quantiles(mt),
                'gt_0p1': {'n': self.n_gt, 'mode_rank_at_max': self.rank.tolist(), 'frame_at_max': self.frame.tolist(),
                           'coord_at_max': {'x': int(self.coord[0]), 'y': int(self.coord[1])}, 'batch_group': self.groups,
                           'a_type': self.types},
                'top10': [r for _, r in self.top]}


def run(formal, new, out):
    from cl131 import ledger as L
    from cl131.common import load_json
    if os.path.exists(out):
        print('STOP: output exists'); return 2
    t0 = time.time()
    fh, nh = load_json(os.path.join(formal, 'HEADER.json')), load_json(os.path.join(new, 'HEADER.json'))
    hdr = {k: (fh.get(k) == nh.get(k)) for k in ('version', 'tools_sha256', 'cache_header_sha256', 'split', 'model')}
    frows, nrows = L._ledger_rows(formal), L._ledger_rows(new)
    if not all(hdr.values()) or set(frows) != set(nrows):
        print('STOP: headers or window sets differ', json.dumps(hdr)); return 3
    acc = Accumulator()
    for wid in sorted(frows):
        fa, _ = L.load_shard(formal, frows[wid])
        na, _ = L.load_shard(new, nrows[wid])
        if not all(np.array_equal(fa[k], na[k]) for k in ('a_type', 'o_slot', 'i_index')):
            print('STOP: action identities differ in %s' % wid); return 4
        acc.add(wid, fa['a_type'], locate_window(fa['traj'], fa['probs'], na['traj'], na['probs']))
    res = dict(acc.result(), header_compare=hdr, formal=formal, new=new, wall_s=round(time.time() - t0, 1))
    X.write_new(out, X.canonical(res) + '\n')
    print(X.canonical(res))
    return 0


def selftest(out):
    if os.path.exists(out):
        print('STOP: output exists'); return 2
    rng = np.random.default_rng(715)
    n, modes = 300, 6
    traj = rng.normal(0.0, 20.0, size=(n, modes, 60, 5)).astype(np.float32)
    probs = rng.dirichlet(np.ones(modes), size=n).astype(np.float32)
    new = np.ascontiguousarray(traj[:, :, :30, :2])
    checks = {}
    loc = locate_window(traj, probs, new, probs.copy())
    checks['S1_identical_all_zero'] = bool(np.all(loc['m'] == 0) and np.all(loc['m_t1'] == 0) and np.all(loc['e'] == 0))
    # S2: shift one coordinate of a non-Top-1 mode by +0.5 mm (action 3, frame 17, y).
    t1 = X.top1(probs)
    rank = mode_ranks(probs)
    j_mode = int(np.nonzero(rank[3] == 2)[0][0])                  # the mode of rank 2
    tam = new.copy().astype(np.float64)
    tam[3, j_mode, 17, 1] += 0.0005
    loc = locate_window(traj, probs, tam, probs.copy())
    acc = Accumulator(); acc.add('w', np.full(n, 2), loc)
    r = acc.result()
    checks['S2_nontop1_shift_located'] = bool(
        abs(loc['m'][3] - 0.5) < 1e-3 and loc['rank_at'][3] == 2 and loc['frame_at'][3] == 17 and loc['coord_at'][3] == 1
        and loc['m_t1'][3] < 1e-3 and r['gt_0p1']['n'] == 1 and r['gt_0p1']['mode_rank_at_max'][2] == 1
        and r['gt_0p1']['frame_at_max'][17] == 1 and r['top10'][0]['action_index'] == 3 and r['top10'][0]['coord'] == 'y')
    # S3: a -0.5 mm shift in the Top-1 mode of action 255 (with 300 actions: the last row of the second full batch, frame 4, x) is
    # seen by m_t1, has rank 0 and is grouped as the last row of a full batch.
    tam = new.copy().astype(np.float64)
    tam[255, int(t1[255]), 4, 0] -= 0.0005
    loc = locate_window(traj, probs, tam, probs.copy())
    acc = Accumulator(); acc.add('w', np.full(n, 1), loc)
    r = acc.result()
    checks['S3_top1_shift_located'] = bool(
        abs(loc['m_t1'][255] - 0.5) < 1e-3 and loc['rank_at'][255] == 0 and r['gt_0p1']['batch_group']['last_row_of_full_batch'] == 1
        and r['gt_0p1']['a_type']['D'] == 1 and r['gt_0p1']['coord_at_max']['x'] == 1)
    # S4: a shift below 0.1 mm is not counted.
    tam = new.copy().astype(np.float64)
    tam[270, 0, 0, 0] += 0.00009
    loc = locate_window(traj, probs, tam, probs.copy())
    acc = Accumulator(); acc.add('w', np.full(n, 0), loc)
    checks['S4_below_line_not_counted'] = bool(acc.result()['gt_0p1']['n'] == 0 and loc['m'][270] > 0.08)
    checks['ALL_PASS'] = all(checks.values())
    X.write_new(out, X.canonical(checks) + '\n')
    print(X.canonical(checks))
    return 0 if checks['ALL_PASS'] else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--formal'); ap.add_argument('--new'); ap.add_argument('--out'); ap.add_argument('--selftest')
    a = ap.parse_args()
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8', 'utf8'):
        sys.stdout.reconfigure(errors='backslashreplace')
    if a.selftest:
        return selftest(a.selftest)
    return run(a.formal, a.new, a.out)


if __name__ == '__main__':
    sys.exit(main())
