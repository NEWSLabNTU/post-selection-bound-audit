"""CL772 supplement 02 section 3 (M), the 241 part: per vehicle-day series of every banded reading and of its bound.

For each seed and each registered reading r: the per-window value v_r and per-window bound b_r stored by the K run
(b/s<seed>/k/per_window.npz) are averaged window -> recording -> vehicle-day (the registered three-level mean without its last
step): y_d and beta_d. For each of the six migration directions src -> dst: the per-window transfer value and the per-window bound
(rule part + own part) from the recorded cl715_x_run functions (load_seed, window_transfer; unchanged), on the same inputs, averaged
the same way over src's recordings and days. The city of a day is the city of its recordings in the city mapping file
(recording_id -> vehicle_day, city); every day must map to one city and every window's day must equal the file's vehicle_day of its
recording (stop otherwise).
Checks (row M4 and binding): mean_d beta_d equals K3's b of that reading (relative 1e-12), and mean_d y_d equals K3's point
(1e-9); for migration, mean_d beta_d equals X_SUMMARY's b_full and mean_d y_d its v_agg3 (1e-12 / 1e-9).
Reads only: this task's K dirs, X_SUMMARY.json, the city file, and through load_seed the stored actions.csv / windows.csv (the
files the K and X runs read). Writes DAYS.json (canonical, one line).
usage: python -B cl715_s02_days.py --seeds S1,S2,S3 --k-dirs D1,D2,D3 --actions A1,A2,A3 --windows W1,W2,W3 --city CSV
                                   --x-summary JSON --out NEW.json
       python -B cl715_s02_days.py --selftest NEW.json
"""
import argparse
import csv
import json
import os
import sys
import time
from collections import OrderedDict

import numpy as np

import cl715_lib as X

READINGS = ('H', 'U_R_swap', 'U_H_cv', 'U_G_direct', 'U_P_del', 'theta1', 'theta2', 'theta3', 'theta4')


def rel_ok(a, b, tol):
    return abs(float(a) - float(b)) <= tol * max(1.0, abs(float(b)))


def day_series(values, recordings, days):
    """window values -> recording means -> day means (equal weights), as cl715_cert.agg3 without its final mean.
    Returns OrderedDict day -> value in order of first appearance."""
    rec_sum, rec_n, rec_day = OrderedDict(), {}, {}
    for v, r, d in zip(values, recordings, days):
        rec_sum[r] = rec_sum.get(r, 0.0) + float(v)
        rec_n[r] = rec_n.get(r, 0) + 1
        rec_day[r] = d
    day_vals = OrderedDict()
    for r, s in rec_sum.items():
        day_vals.setdefault(rec_day[r], []).append(s / rec_n[r])
    return OrderedDict((d, float(np.mean(v))) for d, v in day_vals.items())


def city_of_days(recordings, days, rec_map):
    """rec_map: recording_id -> (vehicle_day, city). Returns ({day: city}, problems)."""
    probs = []
    cities = {}
    for r, d in zip(recordings, days):
        if r not in rec_map:
            probs.append('recording not in city file: %s' % r); continue
        vd, c = rec_map[r]
        if vd != d:
            probs.append('day differs for %s: windows %s, file %s' % (r, d, vd))
        if cities.setdefault(d, c) != c:
            probs.append('day %s has two cities: %s, %s' % (d, cities[d], c))
    return cities, sorted(set(probs))


def series_block(values, bounds, recordings, days, cities):
    y = day_series(values, recordings, days)
    beta = day_series(bounds, recordings, days)
    order = sorted(y, key=lambda d: d.encode('utf-8'))
    return {'days': order, 'city': [cities[d] for d in order], 'y': [y[d] for d in order], 'beta': [beta[d] for d in order]}


def run(a):
    if os.path.exists(a.out):
        print('STOP: output exists'); return 2
    t0 = time.time()
    seeds = a.seeds.split(',')
    kd, act, win = (x.split(',') for x in (a.k_dirs, a.actions, a.windows))
    rec_map = {}
    with open(a.city, encoding='utf-8', newline='') as fh:
        for r in csv.DictReader(fh):
            rec_map[r['recording_id']] = (r['vehicle_day'], r['city'])
    out = {'seeds': {}, 'migration': {}, 'checks': {}}
    problems = []
    pws, summ = {}, {}
    for s, k in zip(seeds, kd):
        z = np.load(os.path.join(k, 'per_window.npz'), allow_pickle=False)
        pws[s] = {key: z[key] for key in z.files}
        summ[s] = json.load(open(os.path.join(k, 'K_SUMMARY.json'), encoding='utf-8'))
    cities = None
    for s in seeds:
        pw = pws[s]
        rec, day = [str(x) for x in pw['recording']], [str(x) for x in pw['day']]
        c, p = city_of_days(rec, day, rec_map)
        problems += ['%s: %s' % (s, x) for x in p]
        cities = cities or c
        if c != cities:
            problems.append('%s: day-to-city map differs between seeds' % s)
        blocks, chk = {}, {}
        for r in READINGS:
            blk = series_block(pw['v_' + r], pw['b_' + r], rec, day, c)
            k3 = summ[s]['K3'][r]
            chk[r] = {'b_days': float(np.mean(blk['beta'])), 'b_k3': float(k3['b']), 'b_equal': rel_ok(np.mean(blk['beta']), k3['b'], 1e-12),
                      'point_days': float(np.mean(blk['y'])), 'point_k3': float(k3['point']),
                      'point_equal': rel_ok(np.mean(blk['y']), k3['point'], 1e-9)}
            blocks[r] = blk
        out['seeds'][s] = {'series': blocks, 'checks': chk}
    # migration: the recorded cl715_x_run functions on the same inputs, unchanged
    import cl715_x_run as XR
    data = {s: XR.load_seed(kd[i], act[i], win[i]) for i, s in enumerate(seeds)}
    xs = json.load(open(a.x_summary, encoding='utf-8'))
    for s in seeds:
        for t in seeds:
            if s == t:
                continue
            src, dst = data[s], data[t]
            pw = src['pw']
            v, full = [], []
            for w, r in enumerate(src['idx']):
                off, n = int(r['offset']), int(r['n'])
                sl = slice(off, off + n)
                vw, rw, ow, _ = XR.window_transfer(src['at'][sl], src['D'][sl], dst['D'][sl], src['e'][sl], dst['e'][sl],
                                                   str(pw['cert_kind'][w]), bool(pw['cert'][w]), int(pw['best_index'][w]))
                v.append(vw); full.append(rw + ow)
            rec, day = [str(x) for x in pw['recording']], [str(x) for x in pw['day']]
            blk = series_block(v, full, rec, day, cities)
            key = '%s -> %s' % (s, t)
            xm = xs['K4_migration'][key]
            blk['checks'] = {'b_days': float(np.mean(blk['beta'])), 'b_full_x': xm['b_full'],
                             'b_equal': rel_ok(np.mean(blk['beta']), xm['b_full'], 1e-12),
                             'point_days': float(np.mean(blk['y'])), 'v_agg3_x': xm['v_agg3'],
                             'point_equal': rel_ok(np.mean(blk['y']), xm['v_agg3'], 1e-9)}
            out['migration'][key] = blk
    allb = [c['b_equal'] and c['point_equal'] for s in seeds for c in out['seeds'][s]['checks'].values()]
    allb += [m['checks']['b_equal'] and m['checks']['point_equal'] for m in out['migration'].values()]
    out['checks'] = {'problems': problems, 'M4_and_points_all_equal': all(allb), 'n_series': len(allb),
                     'city_sizes': {c: sum(1 for d in cities.values() if d == c) for c in sorted(set(cities.values()))} if cities else {}}
    out['wall_s'] = round(time.time() - t0, 1)
    X.write_new(a.out, X.canonical(out) + '\n')
    print(X.canonical(out['checks']))
    return 0 if (not problems and all(allb)) else 4


def selftest(out):
    if os.path.exists(out):
        print('STOP: output exists'); return 2
    checks = {}
    # 6 windows, 3 recordings, 2 days: r1 (d1): w 1, 3; r2 (d1): w 5; r3 (d2): w 2, 4, 6.
    vals = [1.0, 3.0, 5.0, 2.0, 4.0, 6.0]
    recs = ['r1', 'r1', 'r2', 'r3', 'r3', 'r3']
    days = ['d1', 'd1', 'd1', 'd2', 'd2', 'd2']
    ds = day_series(vals, recs, days)
    checks['D1_day_means'] = bool(list(ds) == ['d1', 'd2'] and abs(ds['d1'] - 3.5) < 1e-15 and abs(ds['d2'] - 4.0) < 1e-15)
    import cl715_cert as C
    checks['D2_mean_of_days_is_agg3'] = bool(abs(np.mean(list(ds.values())) - C.agg3(vals, recs, days)) < 1e-15)
    # M4 must-fail: dropping one day changes the mean -> not equal to the full agg3
    checks['D3_missing_day_not_equal'] = bool(not rel_ok(ds['d1'], C.agg3(vals, recs, days), 1e-12))
    rec_map = {'r1': ('d1', 'boston'), 'r2': ('d1', 'boston'), 'r3': ('d2', 'singapore')}
    c, p = city_of_days(recs, days, rec_map)
    checks['D4_city_map'] = bool(c == {'d1': 'boston', 'd2': 'singapore'} and p == [])
    c2, p2 = city_of_days(recs, days, dict(rec_map, r2=('d1', 'pittsburgh')))
    checks['D5_two_cities_refused'] = bool(len(p2) == 1 and 'two cities' in p2[0])
    c3, p3 = city_of_days(recs, days, dict(rec_map, r3=('d9', 'singapore')))
    checks['D6_day_mismatch_refused'] = bool(any('day differs' in x for x in p3))
    checks['ALL_PASS'] = all(checks.values())
    X.write_new(out, X.canonical(checks) + '\n')
    print(X.canonical(checks))
    return 0 if checks['ALL_PASS'] else 1


def main():
    ap = argparse.ArgumentParser()
    for k in ('--seeds', '--k-dirs', '--actions', '--windows', '--city', '--x-summary', '--out', '--selftest'):
        ap.add_argument(k)
    a = ap.parse_args()
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8', 'utf8'):
        sys.stdout.reconfigure(errors='backslashreplace')
    if a.selftest:
        return selftest(a.selftest)
    return run(a)


if __name__ == '__main__':
    sys.exit(main())
