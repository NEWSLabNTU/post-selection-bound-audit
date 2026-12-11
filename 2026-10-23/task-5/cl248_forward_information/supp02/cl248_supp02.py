"""CL248 supplement 02 (post hoc): paired differences and a concentration summary from CL248's stored per-window totals.

No truth: no H5Truth, no check_split, no dev H5, and no label table.  The v1.2 Reporter is built with zero-filled
stand-in label arrays: Reporter.mean_q / band / average read only dev (agg3 over the evaluation windows, day cities,
day names), the stat_inference module and the options; the label arrays are read only in __init__ (to precompute H, W,
H_del) and in methods this script never calls.  The self-check (CL248's two primary endpoints, value and band, bit for
bit) confirms that the aggregation and the bands are the ones CL248 used.

Pairs use cl244_run.paired(rep, ua, ub) = {'1_U': rep.mean_q(ua - ub)} and rep.average, as CL248.
"""
import argparse
import csv
import hashlib
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SYSTEMS = (20261006, 20261007, 20261008)
PAIRS = [
    ('1', 'CG|F3', 'CG|F1'), ('1', 'CG|F2', 'CG|F1'), ('1', 'S|F3', 'S|F1'), ('1', 'S|F2', 'S|F1'), ('1', 'C|F3', 'C|F1'),
    ('2', 'CG|F1', 'CGc|F0'), ('2', 'S|F1', 'Sc|F0'), ('2', 'S|F3', 'Sc|F0'), ('2', 'CG|F3', 'CGc|F0'),
    ('3', 'CGc|F0', 'Cc|F0'), ('3', 'Sc|F0', 'CGc|F0'),
    ('4', 'CG|F1', 'S|F3'), ('4', 'CG|F1', 'Sc|F0'),
]
CHECK = [('1: S(F3) - S(F0)', 'S|F3', 'S|F0'), ('1: CG(F3) - CG(F0)', 'CG|F3', 'CG|F0')]


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    cfg = json.load(open(a.config, encoding='utf-8'))
    if os.path.exists(a.out):
        raise SystemExit('%s exists' % a.out)
    checks = {'inputs': {}}
    for name, (path, want) in cfg['files'].items():
        got = sha256_file(path)
        checks['inputs'][name] = got
        if got != want:
            raise SystemExit('STOP: %s SHA %s != %s' % (name, got, want))
    sys.path.insert(0, cfg['cl248_code'])
    sys.path.insert(0, cfg['v12_code'])
    from cl162 import core as PC
    from cl162 import report as RP
    import cl244_run as R244
    dev = PC.Dev(cfg['features'], verify=True, load_x=False)
    SI = RP.load_stat_inference(cfg['stat_inference'])
    stub = {'D': np.zeros((3, 3, dev.n_oi)), 'Gdel': np.zeros((3, 3, PC.K * dev.n_repl))}
    rep = RP.Reporter(dev, stub, float(cfg['delta']), SI, RP.Options())
    T = {}
    for s in SYSTEMS:
        with open(cfg['totals'][str(s)], newline='', encoding='utf-8') as f:
            rows = list(csv.DictReader(f))
        if [r['window_id'] for r in rows] != list(dev.window_id):
            raise SystemExit('STOP: window_id order differs from dev.window_id (%d)' % s)
        T[s] = {c: np.array([float(r[c]) for r in rows]) for c in rows[0] if c != 'window_id'}
    checks['window_id_order_equals_dev'] = True
    out = {'pairs': {'systems': {}, 'average': {}}, 'concentration': {}}
    for grp, x, y in PAIRS + [(None, b, c) for _, b, c in CHECK]:
        lab = '%s - %s' % (x, y)
        per = []
        for s in SYSTEMS:
            q = R244.paired(rep, T[s][x], T[s][y])
            out['pairs']['systems'].setdefault(str(s), {})[lab] = q
            per.append(q)
        out['pairs']['average'][lab] = rep.average(per)
    # self-check against CL248's two primary endpoints
    ref = json.load(open(cfg['cl248_summary'], encoding='utf-8'))['results']['pairs']
    sc = {}
    for lab248, x, y in CHECK:
        mine = '%s - %s' % (x, y)
        for s in SYSTEMS:
            sc['%s|%d' % (lab248, s)] = R244.strip(out['pairs']['systems'][str(s)][mine]['1_U']) == ref['systems'][str(s)][lab248]['1_U']
        sc['%s|average' % lab248] = R244.strip(out['pairs']['average'][mine]['1_U']) == ref['average'][lab248]['1_U']
    checks['self_check_vs_CL248_primary_endpoints'] = sc
    bad = [k for k, v in sc.items() if not v]
    # concentration of CG|F1 - baseline (aggregates only)
    for s in SYSTEMS:
        d = T[s]['CG|F1'] - T[s]['baseline']
        nz = d != 0
        contrib = {}
        for e in range(dev.n):
            contrib.setdefault(int(dev.day[e]), []).append(float(dev.alpha[e] * d[e]))
        day_c = {k: math.fsum(v) for k, v in contrib.items()}
        pos = sorted((v for v in day_c.values() if v > 0), reverse=True)
        order = sorted(day_c, key=lambda k: (-day_c[k], dev.day_names[k].encode('utf-8')))
        res = {'windows_nonzero': int(nz.sum()), 'days_with_nonzero': len({int(dev.day[e]) for e in np.flatnonzero(nz)}),
               'U_increment_all_days': PC.agg3(dev, d)['mean'],
               'days_with_positive_contribution': len(pos),
               'top5_days_share_of_positive_contribution': (math.fsum(pos[:5]) / math.fsum(pos)) if pos else None}
        for kdrop in (1, 3):
            drop = set(order[:kdrop])
            keep = ~np.isin(dev.day, sorted(drop))
            res['U_increment_without_top%d_days' % kdrop] = PC.agg3(dev, d, keep)['mean']
        out['concentration'][str(s)] = res
    os.makedirs(a.out)
    json.dump(R244.strip(out), open(os.path.join(a.out, 'SUPP02.json'), 'w', encoding='utf-8'), indent=1, sort_keys=True)
    json.dump(R244.strip(checks), open(os.path.join(a.out, 'SUPP02_CHECKS.json'), 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print(json.dumps({'self_check_not_identical': bad}))
    return 3 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
