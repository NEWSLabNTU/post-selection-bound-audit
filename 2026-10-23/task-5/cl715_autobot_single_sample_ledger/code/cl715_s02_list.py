"""CL772 supplement 02 section 2: the window list for the rebuild of seed 20261008 (row R1). Label-free, CPU, read-only.

Rules (dispatch section 2, fixed before any rebuild):
  1. W1, the 0.862 mm window;
  2. the two control windows W2 (shards written before the co-tenancy);
  3. population P = windows of the batch-1 ledger whose shard file time (st_mtime) is not earlier than 2026-11-28T22:33:54+08:00;
     from P minus item 1, the 20 windows with the smallest SHA-256 of the window id's UTF-8 bytes;
  4. from P minus items 1 and 3, the 5 windows with the largest m, where m = max over all actions, six modes, first 30 frames and
     x/y of |formal - batch-1| (the K0 definition: cl715_b_locate.locate_window), ties broken by the smaller window-id SHA-256.
Reads only the two ledgers (deployed ledger.load_shard, SHA-verified) and the batch-1 shard file times. Writes LIST.json (canonical)
and LIST.txt (the 28 window ids, one per line, in item order: the --windows file of the rebuild).
usage: python -B cl715_s02_list.py --new DIR --formal DIR --out-dir NEW_DIR
       python -B cl715_s02_list.py --selftest NEW.json
"""
import argparse
import datetime as dt
import hashlib
import os
import sys
import time

import numpy as np

import cl715_lib as X

W1 = '2021.09.20.17.42.50_veh-08|1632161010000014|ego'
W2 = ('2021.06.10.17.18.58_veh-26|1623362309986539|ego', '2021.05.13.17.53.42_veh-35|1620932265000377|ego')
T0 = dt.datetime(2026, 11, 28, 22, 33, 54, tzinfo=dt.timezone(dt.timedelta(hours=8))).timestamp()
N3, N4 = 20, 5


def wsha(w):
    return hashlib.sha256(w.encode('utf-8')).hexdigest()


def select(times, m_of, t0=T0, w1=W1, w2=W2, n3=N3, n4=N4):
    """times: {window_id: shard mtime}; m_of(list of ids) -> {id: m}. Returns the items and the population."""
    missing = [w for w in (w1,) + tuple(w2) if w not in times]
    if missing:
        raise ValueError('named windows missing: %s' % missing)
    pop = sorted((w for w, t in times.items() if t >= t0), key=lambda w: w.encode('utf-8'))
    rest = [w for w in pop if w != w1]
    item3 = sorted(rest, key=wsha)[:n3]
    s3 = set(item3)
    cand = [w for w in rest if w not in s3]
    m = m_of(cand)
    ranked = sorted(cand, key=lambda w: (-m[w], wsha(w)))
    item4 = ranked[:n4]
    return {'population': pop, 'item1': [w1], 'item2': list(w2), 'item3': item3, 'item4': item4,
            'item4_top10': [{'window_id': w, 'm_mm': float(m[w]), 'sha256': wsha(w)} for w in ranked[:10]],
            'w1_in_population': w1 in set(pop), 'w2_in_population': [w in set(pop) for w in w2],
            'candidates_item4': len(cand)}


def run(new, formal, out_dir):
    from cl131 import ledger as L
    import cl715_b_locate as LOC
    os.makedirs(out_dir)
    t_start = time.time()
    nrows, frows = L._ledger_rows(new), L._ledger_rows(formal)
    times = {w: os.stat(os.path.join(new, r['file'])).st_mtime for w, r in nrows.items()}

    def m_of(ids):
        out = {}
        for w in ids:
            fa, _ = L.load_shard(formal, frows[w])
            na, _ = L.load_shard(new, nrows[w])
            if not all(np.array_equal(fa[k], na[k]) for k in ('a_type', 'o_slot', 'i_index')):
                raise SystemExit('STOP: action identities differ in %s' % w)
            out[w] = float(np.max(LOC.locate_window(fa['traj'], fa['probs'], na['traj'], na['probs'])['m']))
        return out

    sel = select(times, m_of)
    order = sel['item1'] + sel['item2'] + sel['item3'] + sel['item4']
    if len(order) != 28 or len(set(order)) != 28:
        raise SystemExit('STOP: list is not 28 distinct windows: %d / %d' % (len(order), len(set(order))))
    n_actions = {w: int(nrows[w]['n_actions']) for w in order}
    iso = lambda t: dt.datetime.fromtimestamp(t, dt.timezone(dt.timedelta(hours=8))).isoformat()
    res = {'rule_threshold': iso(T0), 'population_size': len(sel['population']), 'windows_total': len(times),
           'items': {k: sel[k] for k in ('item1', 'item2', 'item3', 'item4')}, 'item4_top10': sel['item4_top10'],
           'w1_in_population': sel['w1_in_population'], 'w2_in_population': sel['w2_in_population'],
           'candidates_item4': sel['candidates_item4'], 'shard_time': {w: iso(times[w]) for w in order},
           'n_actions': n_actions, 'n_actions_total': sum(n_actions.values()), 'wall_s': round(time.time() - t_start, 1)}
    text = '\n'.join(order) + '\n'
    X.write_new(os.path.join(out_dir, 'LIST.txt'), text)
    res['list_txt_sha256'] = hashlib.sha256(text.encode('utf-8')).hexdigest()
    X.write_new(os.path.join(out_dir, 'LIST.json'), X.canonical(res) + '\n')
    print(X.canonical(res))
    return 0


def selftest(out):
    if os.path.exists(out):
        print('STOP: output exists'); return 2
    checks = {}
    t0 = 1000.0
    ids = ['win-%02d' % i for i in range(40)]
    w1, w2 = 'win-30', ('win-01', 'win-02')
    times = {w: (t0 - 100.0 if i < 10 else t0 + i) for i, w in enumerate(ids)}
    times['win-10'] = t0                     # exactly at the threshold: in the population
    times['win-09'] = t0 - 1e-6              # just before: not in the population
    m = {w: float(i % 7) for i, w in enumerate(ids)}
    sel = select(times, lambda c: {w: m[w] for w in c}, t0=t0, w1=w1, w2=w2, n3=20, n4=5)
    pop = sorted(w for w in ids[10:])
    exp3 = sorted([w for w in pop if w != w1], key=wsha)[:20]
    cand = [w for w in pop if w != w1 and w not in set(exp3)]
    exp4 = sorted(cand, key=lambda w: (-m[w], wsha(w)))[:5]
    checks['L1_population_threshold'] = bool(sorted(sel['population']) == pop and 'win-09' not in sel['population']
                                             and 'win-10' in sel['population'])
    checks['L2_item3_smallest_sha'] = bool(sel['item3'] == exp3 and w1 not in sel['item3'])
    checks['L3_item4_largest_m_ties_by_sha'] = bool(sel['item4'] == exp4 and not set(sel['item4']) & set(exp3))
    # ties: two candidates with the same largest m -> the smaller SHA first
    m2 = dict(m)
    top = sorted(cand, key=wsha)[:2]
    for w in top:
        m2[w] = 99.0
    sel2 = select(times, lambda c: {w: m2[w] for w in c}, t0=t0, w1=w1, w2=w2, n3=20, n4=5)
    checks['L4_tie_order'] = bool(sel2['item4'][:2] == top)
    checks['L5_controls_not_in_population'] = bool(sel['w2_in_population'] == [False, False])
    try:
        select({w: t for w, t in times.items() if w != w1}, lambda c: {}, t0=t0, w1=w1, w2=w2)
        checks['L6_missing_named_window_refused'] = False
    except ValueError:
        checks['L6_missing_named_window_refused'] = True
    checks['ALL_PASS'] = all(checks.values())
    X.write_new(out, X.canonical(checks) + '\n')
    print(X.canonical(checks))
    return 0 if checks['ALL_PASS'] else 1


def main():
    ap = argparse.ArgumentParser()
    for k in ('--new', '--formal', '--out-dir', '--selftest'):
        ap.add_argument(k)
    a = ap.parse_args()
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8', 'utf8'):
        sys.stdout.reconfigure(errors='backslashreplace')
    if a.selftest:
        return selftest(a.selftest)
    return run(a.new, a.formal, a.out_dir)


if __name__ == '__main__':
    sys.exit(main())
