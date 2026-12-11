"""CL715 plan addendum 02, row K0b: reading rule CL716 (a0d1b29a) section 3 item 1 for one seed, label-free, CPU only.

The registered two-level line says: "any Top-1 index different: not read, find the cause first". The B comparison gave only the
count of such actions. This script finds each of them and the quantities that show why its Top-1 changed. It reads only the two
ledgers' shards through the deployed ledger.load_shard (SHA verified against each LEDGER.jsonl). It calls no scoring function and
opens no truth or label file.

Top-1 is recomputed from the stored probabilities with the deployed convention (argmax, lowest index on exact ties; cl715_lib.top1)
and checked against each ledger's stored top1 field (count of mismatches reported). Mode ranks: stable descending order of the
probabilities (0 = Top-1, lowest index first on ties).

For every action a whose Top-1 index differs (t_f in the formal ledger, t_n in the batch-1 ledger):
  identity ............ window id, action index, type, o_slot, i_index, batch number and row (batch 128), batch group
                        (full batch / last row of a full batch / partial last batch), number of actions in the window;
  ranks ............... rank of t_n in the formal ledger, rank of t_f in the batch-1 ledger;
  margins ............. margin_formal = p_f[t_f] - p_f[t_n] (>= 0), margin_new = p_n[t_n] - p_n[t_f] (>= 0);
                        max_abs_dp = max over the six modes of |p_f - p_n| for this action;
  distances (mm) ...... e(a) of reading rule section 1 (each ledger's own Top-1 trajectory, 30-frame mean distance);
                        d_same(t_f), d_same(t_n): mode j of one ledger against mode j of the other, 30-frame mean distance;
                        m(a): max over the six modes, 30 frames and x/y of the same-index coordinate difference.
For all actions (context): the formal top-two margin p(rank 0) - p(rank 1); its quantiles; counts at 0 (exact ties) and at or below
1e-7, 1e-6, 1e-5, 1e-4; and the actions "within reach", formal top-two margin <= 2 * max_abs_dp. Within reach is a necessary
condition for a Top-1 change (a change needs p_n[t_n] >= p_n[t_f], i.e. |dp[t_n]| + |dp[t_f]| >= margin to t_n >= top-two
margin), so every changed action must be within reach; the count of changed actions outside reach is reported and must be 0.
Differences, margins, counts, ranks and identities only: no trajectory values and no raw probabilities.
usage: python -B cl715_b_top1diff.py --formal DIR --new DIR --out NEW.json
       python -B cl715_b_top1diff.py --selftest NEW.json
"""
import argparse
import os
import sys
import time

import numpy as np

import cl715_cert as C
import cl715_lib as X

TYPE_NAMES = {0: 'S0', 1: 'D', 2: 'R'}
BATCH = 128
MARGIN_LINES = (1e-7, 1e-6, 1e-5, 1e-4)
MAX_LISTED = 1000


def mode_ranks(probs):
    """rank[i, j] = probability rank of mode j for action i (0 = Top-1), stable descending."""
    p = np.asarray(probs, dtype=np.float64)
    order = np.argsort(-p, axis=1, kind='stable')
    rank = np.empty_like(order)
    rows = np.arange(p.shape[0])[:, None]
    rank[rows, order] = np.arange(p.shape[1])[None, :]
    return rank


def top_two_margin(probs):
    p = np.asarray(probs, dtype=np.float64)
    s = -np.sort(-p, axis=1)
    return s[:, 0] - s[:, 1]


def window_flips(wid, fa, na):
    """fa, na: shard arrays (traj, probs, top1, a_type, o_slot, i_index). Returns per-action arrays and the changed records."""
    fp = np.asarray(fa['probs']).astype(np.float64)
    npr = np.asarray(na['probs']).astype(np.float64)
    if fp.shape != npr.shape:
        raise ValueError('probability shapes differ: %s vs %s' % (fp.shape, npr.shape))
    n = fp.shape[0]
    tf = X.top1(fa['probs']).astype(np.int64)
    tn = X.top1(na['probs']).astype(np.int64)
    stored_mismatch = int(np.sum(np.asarray(fa['top1']).astype(np.int64) != tf)
                          + np.sum(np.asarray(na['top1']).astype(np.int64) != tn))
    margin = top_two_margin(fp)
    maxdp = np.abs(fp - npr).max(axis=1)
    reach = margin <= 2.0 * maxdp
    diff = tf != tn
    recs = []
    if diff.any():
        fx = np.asarray(fa['traj'])[:, :, 0:30, 0:2].astype(np.float64)
        nx = np.asarray(na['traj'])[:, :, 0:30, 0:2].astype(np.float64)
        if fx.shape != nx.shape:
            raise ValueError('trajectory shapes differ after slicing: %s vs %s' % (fx.shape, nx.shape))
        full, last_row = C.batch_groups(n, BATCH)
        rf, rn = mode_ranks(fp), mode_ranks(npr)
        for j in np.flatnonzero(diff):
            j = int(j)
            a, b = int(tf[j]), int(tn[j])
            e = float(C.e_per_action(fx[j:j + 1], tf[j:j + 1], nx[j:j + 1], tn[j:j + 1])[0])
            d_same = np.sqrt(((fx[j] - nx[j]) ** 2).sum(-1)).mean(-1) * 1000.0          # (modes,)
            group = 'partial_last_batch' if not full[j] else ('last_row_of_full_batch' if last_row[j] else 'full_batch')
            recs.append({'window_id': wid, 'action_index': j, 'a_type': TYPE_NAMES[int(fa['a_type'][j])],
                         'o_slot': int(fa['o_slot'][j]), 'i_index': int(fa['i_index'][j]), 'n_actions_in_window': n,
                         'batch': j // BATCH, 'row_in_batch': j % BATCH, 'batch_group': group,
                         't1_formal': a, 't1_new': b, 'rank_in_formal_of_t1_new': int(rf[j, b]),
                         'rank_in_new_of_t1_formal': int(rn[j, a]),
                         'margin_formal': float(fp[j, a] - fp[j, b]), 'margin_new': float(npr[j, b] - npr[j, a]),
                         'max_abs_dp': float(maxdp[j]), 'within_reach': bool(reach[j]), 'e_mm': e,
                         'd_same_t1_formal_mm': float(d_same[a]), 'd_same_t1_new_mm': float(d_same[b]),
                         'm_all_modes_mm': float(np.abs(fx[j] - nx[j]).max() * 1000.0)})
    return {'margin': margin, 'maxdp': maxdp, 'reach': reach, 'diff': diff, 'stored_mismatch': stored_mismatch, 'recs': recs}


class Accumulator:
    def __init__(self):
        self.margin, self.maxdp = [], []
        self.n_reach = self.n_changed = self.n_changed_outside_reach = self.stored_mismatch = 0
        self.windows = 0
        self.recs = []

    def add(self, res):
        self.windows += 1
        self.margin.append(res['margin']); self.maxdp.append(res['maxdp'])
        self.n_reach += int(res['reach'].sum())
        self.n_changed += int(res['diff'].sum())
        self.n_changed_outside_reach += int((res['diff'] & ~res['reach']).sum())
        self.stored_mismatch += res['stored_mismatch']
        self.recs.extend(res['recs'])

    def result(self):
        m = np.concatenate(self.margin) if self.margin else np.zeros(0)
        d = np.concatenate(self.maxdp) if self.maxdp else np.zeros(0)
        q = lambda x: {k: v for k, v in C.quantiles(x).items() if not k.startswith('n_gt')}
        listed = self.recs[:MAX_LISTED]
        return {'windows': self.windows, 'actions': int(m.size), 'top1_different': self.n_changed,
                'changed_listed': len(listed), 'changed_not_listed': len(self.recs) - len(listed),
                'changed_outside_reach': self.n_changed_outside_reach, 'stored_top1_mismatch': self.stored_mismatch,
                'within_reach': self.n_reach,
                'formal_top_two_margin': dict(q(m), n_exact_tie=int(np.sum(m == 0.0)),
                                              **{'n_le_%g' % t: int(np.sum(m <= t)) for t in MARGIN_LINES}),
                'max_abs_dp_per_action': q(d),
                'changed': listed}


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
        print('STOP: headers or window sets differ', X.canonical(hdr)); return 3
    acc = Accumulator()
    for wid in sorted(frows):
        fa, _ = L.load_shard(formal, frows[wid])
        na, _ = L.load_shard(new, nrows[wid])
        if not all(np.array_equal(fa[k], na[k]) for k in ('a_type', 'o_slot', 'i_index')):
            print('STOP: action identities differ in %s' % wid); return 4
        acc.add(window_flips(wid, fa, na))
    res = dict(acc.result(), header_compare=hdr, formal=formal, new=new, wall_s=round(time.time() - t0, 1))
    X.write_new(out, X.canonical(res) + '\n')
    print(X.canonical(res))
    return 0


def _synthetic(n=300, modes=6, seed=716):
    rng = np.random.default_rng(seed)
    traj = rng.normal(0.0, 20.0, size=(n, modes, 60, 5)).astype(np.float32)
    probs = rng.dirichlet(np.ones(modes), size=n).astype(np.float32)
    a_type = np.full(n, 2, dtype=np.int8); a_type[0] = 0; a_type[1:20] = 1
    fa = {'traj': traj, 'probs': probs, 'top1': X.top1(probs), 'a_type': a_type,
          'o_slot': np.arange(n, dtype=np.int16) % 7, 'i_index': np.arange(n, dtype=np.int16) % 11}
    return fa


def _new_from(fa, probs=None, traj=None):
    p = fa['probs'].copy() if probs is None else probs
    t = np.ascontiguousarray(fa['traj'][:, :, :30, :2]).copy() if traj is None else traj
    return {'traj': t, 'probs': p, 'top1': X.top1(p), 'a_type': fa['a_type'].copy(), 'o_slot': fa['o_slot'].copy(),
            'i_index': fa['i_index'].copy()}


def _set_pair(probs, j, hi_mode, hi, lo_mode, lo):
    """Set two modes of action j and spread the rest evenly so the row sums to 1 (float32)."""
    modes = probs.shape[1]
    rest = (1.0 - hi - lo) / (modes - 2)
    probs[j, :] = np.float32(rest)
    probs[j, hi_mode] = np.float32(hi)
    probs[j, lo_mode] = np.float32(lo)


def selftest(out):
    if os.path.exists(out):
        print('STOP: output exists'); return 2
    checks = {}
    # T1: identical ledgers -> nothing changed, nothing within reach (Dirichlet rows have no exact ties), stored top1 consistent.
    fa = _synthetic()
    acc = Accumulator(); acc.add(window_flips('w', fa, _new_from(fa))); r = acc.result()
    checks['T1_identical_none'] = bool(r['top1_different'] == 0 and r['changed'] == [] and r['within_reach'] == 0
                                       and r['stored_top1_mismatch'] == 0 and r['formal_top_two_margin']['n_exact_tie'] == 0)
    # T2: three planted changes, one per batch group, each with known margins and a known e.
    #   action 200 (batch 1, row 72, full batch, type R): formal mode 4 = 0.40, mode 1 = 0.40 - 1e-6; new mode 1 + 2e-6;
    #     mode 1 trajectory = mode 4 + (3 m, 4 m) in both ledgers -> e = 5000 mm, same-index distances 0.
    #   action 127 (batch 0, row 127, last row of a full batch, type R): exact tie formal modes 0 and 2 = 0.30 -> Top-1 0;
    #     new mode 2 + 1e-6 -> Top-1 2; margin_formal = 0.
    #   action 280 (batch 2, row 24, partial last batch, type R): formal mode 3 = 0.5, mode 5 = 0.5 - 2e-6; new mode 3 - 3e-6.
    fa = _synthetic()
    p = fa['probs'].copy()
    _set_pair(p, 200, 4, 0.40, 1, 0.40 - 1e-6)
    _set_pair(p, 127, 0, 0.30, 2, 0.30)
    _set_pair(p, 280, 3, 0.50, 5, 0.50 - 2e-6)
    t = fa['traj'].copy()
    t[200, 1, :, 0] = t[200, 4, :, 0] + np.float32(3.0)
    t[200, 1, :, 1] = t[200, 4, :, 1] + np.float32(4.0)
    fa = dict(fa, probs=p, traj=t, top1=X.top1(p))
    pn = p.copy()
    pn[200, 1] = np.float32(float(p[200, 1]) + 2e-6)
    pn[127, 2] = np.float32(float(p[127, 2]) + 1e-6)
    pn[280, 3] = np.float32(float(p[280, 3]) - 3e-6)
    acc = Accumulator(); acc.add(window_flips('w', fa, _new_from(fa, probs=pn))); r = acc.result()
    by = {c['action_index']: c for c in r['changed']}
    c200, c127, c280 = by.get(200), by.get(127), by.get(280)
    checks['T2_three_found_only'] = bool(r['top1_different'] == 3 and sorted(by) == [127, 200, 280]
                                         and r['changed_outside_reach'] == 0 and r['stored_top1_mismatch'] == 0)
    checks['T2_a200'] = bool(c200 and c200['t1_formal'] == 4 and c200['t1_new'] == 1 and c200['batch'] == 1
                             and c200['row_in_batch'] == 72 and c200['batch_group'] == 'full_batch' and c200['a_type'] == 'R'
                             and c200['rank_in_formal_of_t1_new'] == 1 and c200['rank_in_new_of_t1_formal'] == 1
                             and abs(c200['margin_formal'] - 1e-6) < 1e-7 and abs(c200['margin_new'] - 1e-6) < 1e-7
                             and abs(c200['e_mm'] - 5000.0) < 1e-2 and c200['d_same_t1_formal_mm'] == 0.0
                             and c200['d_same_t1_new_mm'] == 0.0 and c200['m_all_modes_mm'] == 0.0 and c200['within_reach'])
    checks['T2_a127'] = bool(c127 and c127['t1_formal'] == 0 and c127['t1_new'] == 2 and c127['margin_formal'] == 0.0
                             and c127['batch_group'] == 'last_row_of_full_batch' and c127['row_in_batch'] == 127
                             and abs(c127['margin_new'] - 1e-6) < 1e-7)
    checks['T2_a280'] = bool(c280 and c280['t1_formal'] == 3 and c280['t1_new'] == 5
                             and c280['batch_group'] == 'partial_last_batch' and c280['batch'] == 2 and c280['row_in_batch'] == 24
                             and abs(c280['margin_formal'] - 2e-6) < 1e-7 and abs(c280['margin_new'] - 1e-6) < 1e-7
                             and abs(c280['max_abs_dp'] - 3e-6) < 1e-7)
    checks['T2_exact_tie_counted'] = bool(r['formal_top_two_margin']['n_exact_tie'] == 1)
    # T3: a probability change smaller than the margin is not reported; a change within reach in the wrong direction is counted
    #   within reach but not changed. action 50: margin 1e-5, second mode + 3e-6 (not within reach); action 60: margin 1e-6,
    #   Top-1 mode + 1e-6 (within reach, no change).
    fa = _synthetic()
    p = fa['probs'].copy()
    _set_pair(p, 50, 2, 0.45, 3, 0.45 - 1e-5)
    _set_pair(p, 60, 1, 0.45, 0, 0.45 - 1e-6)
    fa = dict(fa, probs=p, top1=X.top1(p))
    pn = p.copy()
    pn[50, 3] = np.float32(float(p[50, 3]) + 3e-6)
    pn[60, 1] = np.float32(float(p[60, 1]) + 1e-6)
    acc = Accumulator(); acc.add(window_flips('w', fa, _new_from(fa, probs=pn))); r = acc.result()
    checks['T3_sub_margin_not_reported'] = bool(r['top1_different'] == 0 and r['changed'] == [] and r['within_reach'] == 1)
    # T4: a stored top1 field that disagrees with the probabilities is counted.
    fa = _synthetic()
    fa_bad = dict(fa, top1=fa['top1'].copy())
    fa_bad['top1'][5] = (int(fa_bad['top1'][5]) + 1) % 6
    acc = Accumulator(); acc.add(window_flips('w', fa_bad, _new_from(fa))); r = acc.result()
    checks['T4_stored_mismatch_counted'] = bool(r['stored_top1_mismatch'] == 1 and r['top1_different'] == 0)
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
