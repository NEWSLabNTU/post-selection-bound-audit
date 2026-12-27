"""CL966 script 1: per-vehicle-day theta series from the CL231 stored actions, the dev features and one label table,
through the frozen cl162 v1.2 reporter (Reporter.policy -> mean_q -> agg3), taken from the '_days' entries before any
JSON writing could drop them.  The comparator (script 3, d2_compare) runs in this same process before the day table
is written; on any mismatch the process ends with rc 3 and no day table exists.

Order: Dev (label-free, SHA-verified) -> rebuild actions and check their digests against the run-time
oof_actions_sha256 (P6; rc 4 on mismatch, before any label is opened) -> open the label table (once) -> Reporter.policy
for P_del and G_direct, three systems -> internal checks (P7; rc 5) -> comparator against --reference (rc 3) ->
day table.  The label arrays are opened once and never written.

Label access: open_label_table(--labels, --features, real_unlock=--unlock).  --unlock is empty in segment A (synthetic
table, the switch is not consulted) and the unlock file in segment B.  The environment variable CL162_REAL_LABEL_UNLOCK
must not be set (rc 2): the unlock is passed only explicitly.

rc: 0 day table written; 2 setup refused; 3 comparator mismatch; 4 actions identity mismatch; 5 internal check failed.
"""
import argparse
import csv
import json
import math
import os
import sys
import time
from d2_b_entry import setup, check_loaded, mark_preopen

import numpy as np

from d2_lib import (SYS, SYS_S, THETA, ActionsMismatch, indep_agg, load_frozen, load_json, rebuild_actions,
                    sha256_file)
import d2_compare as CMP


def now():
    return time.strftime('%Y-%m-%dT%H:%M:%S%z')


def wjson(path, obj):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=1, sort_keys=True, ensure_ascii=False, allow_nan=True)
        f.write('\n')


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--code', required=True, help='directory holding the frozen cl162 package (CL231: supp01/code)')
    ap.add_argument('--features', required=True)
    ap.add_argument('--labels', required=True)
    ap.add_argument('--fixture-root')
    ap.add_argument('--mode', choices=('pc','host-synthetic','formal'), required=True)
    ap.add_argument('--config', required=True)
    ap.add_argument('--config-sha', required=True)
    ap.add_argument('--authority')
    ap.add_argument('--authority-sha')
    ap.add_argument('--access-snapshot')
    ap.add_argument('--unlock')
    ap.add_argument('--delta-lock', required=True)
    ap.add_argument('--actions-dir', required=True)
    ap.add_argument('--selection-dir', required=True)
    ap.add_argument('--reference', required=True, help='P7-shaped JSON; segment B: CL231 runs/own/report_P7.json')
    ap.add_argument('--stat-inference', required=True)
    ap.add_argument('--tol', type=float, default=1e-9)
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    a.delta, lock_sha, bound = setup(a)
    os.makedirs(a.out, exist_ok=False)
    rec = {'start': now(), 'argv': sys.argv, 'args': vars(a), 'python': sys.version, 'numpy': np.__version__}

    def stop(rc, why):
        rec.update(end=now(), rc=rc, stop_reason=why)
        wjson(os.path.join(a.out, 'run_record.json'), rec)
        with open(os.path.join(a.out, 'STOP_rc%d' % rc), 'w', encoding='utf-8') as f:
            f.write(why + '\n')
        print('[d2_dayseries] STOP rc=%d: %s' % (rc, why), file=sys.stderr, flush=True)
        return rc

    C, LB, RP, mod_sha = load_frozen(a.code)
    check_loaded(bound, mod_sha)
    rec['module_sha256'] = mod_sha
    rec['delta_lock_sha256'] = lock_sha
    rec['input_sha256'] = {'reference': sha256_file(a.reference), 'stat_inference': sha256_file(a.stat_inference),
                           'features_MANIFEST.json': sha256_file(os.path.join(a.features, 'MANIFEST.json'))}
    if a.unlock:
        rec['input_sha256']['unlock'] = sha256_file(a.unlock)
    # ---- label-free part
    dev = C.Dev(a.features, verify=True, load_x=False)
    rec['dev'] = {'n_eval': dev.n, 'n_days': len(dev.day_names), 'n_recordings': len(dev.rec_names)}
    print('[d2_dayseries] %s features verified: %d windows, %d days' % (now(), dev.n, len(dev.day_names)),
          file=sys.stderr, flush=True)
    acts, achk, bad = {}, [], False
    for s, sv in enumerate(SYS):
        for pol, fam in (('P_del', 'del'), ('G_direct', 'swap')):
            cp = os.path.join(a.actions_dir, '%s_s%d.csv' % (pol, sv))
            sp = os.path.join(a.selection_dir, '%s_s%d.json' % (pol, sv))
            row = {'system': sv, 'policy': pol, 'csv': cp, 'csv_sha256': sha256_file(cp), 'selection': sp,
                   'selection_sha256': sha256_file(sp)}
            try:
                ac = rebuild_actions(C, dev, cp, fam)
                row['digest_observed'] = ac.digest()
                row['acted'] = int(np.sum(ac.g))
            except ActionsMismatch as exc:
                row['digest_observed'] = None
                row['error'] = str(exc)
                ac = None
            row['digest_expected'] = load_json(sp)['oof_actions_sha256']
            row['pass'] = row['digest_observed'] == row['digest_expected']
            bad = bad or not row['pass']
            achk.append(row)
            acts[(s, pol)] = ac
    wjson(os.path.join(a.out, 'actions_check.json'), achk)
    if bad:
        return stop(4, 'rebuilt actions differ from the run-time oof_actions_sha256 (see actions_check.json)')
    try:
        ref = CMP.reference_points(load_json(a.reference))
        if len(ref) != 16 or not all(math.isfinite(v) for v in ref.values()):
            raise ValueError('reference has a non-finite or incomplete point set')
        SI = RP.load_stat_inference(a.stat_inference)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        return stop(2, 'pre-open reference/stats: ' + str(exc))
    mark_preopen(a, 'wayformer_d2_b')
    rec['pre_open'] = now()
    wjson(os.path.join(a.out, 'run_record.json'), rec)
    # ---- the one label access
    t0 = time.time()
    try:
        lab = LB.open_label_table(a.labels, a.features, real_unlock=(a.unlock or None))
    except Exception as exc:
        return stop(2, 'label boundary failed: ' + type(exc).__name__ + ': ' + str(exc))
    rec['label_open'] = {'time': now(), 'seconds': round(time.time() - t0, 3), 'synthetic': lab['header'].get('synthetic'),
                         'arrays': {k: v['sha256'] for k, v in lab['header']['arrays'].items()}}
    print('[d2_dayseries] %s label table opened (synthetic=%r)' % (now(), lab['header'].get('synthetic')),
          file=sys.stderr, flush=True)
    rep = RP.Reporter(dev, lab, a.delta, SI, RP.Options())
    per = {'P_del': [], 'G_direct': []}
    comps = {}
    for s in range(3):
        for pol, fam in (('P_del', 'del'), ('G_direct', 'swap')):
            R, comp = rep.policy(s, acts[(s, pol)], pol, fam)
            per[pol].append(R)
            comps[(s, pol)] = comp
    avg = {pol: rep.average(per[pol]) for pol in per}
    print('[d2_dayseries] %s reporter done' % now(), file=sys.stderr, flush=True)
    # ---- internal checks (P7) and the recomputed points
    n_days = len(dev.day_names)
    series, points, ichk, ibad = {}, {}, [], False
    for th, pol, _fam, key in THETA:
        comp_name = {'4_theta1': 'U', '4_theta2': 'theta2_term', '4_F_excess': 'F_excess', '4_F': 'F'}[key]
        for s in range(3):
            q = per[pol][s][key]
            days = q['_days']
            v = float(q['value'])
            m_series = math.fsum(days.values()) / len(days) if days else float('nan')
            iv, _ = indep_agg(dev, comps[(s, pol)][comp_name])
            r = {'theta': th, 'scope': SYS_S[s], 'value': v, 'n_days': len(days),
                 'diff_series_mean_vs_value': abs(m_series - v), 'diff_indep_agg_vs_value': abs(iv - v)}
            r['pass'] = (len(days) == n_days and r['diff_series_mean_vs_value'] <= a.tol and
                         r['diff_indep_agg_vs_value'] <= a.tol and math.isfinite(v))
            ibad = ibad or not r['pass']
            ichk.append(r)
            series[(th, SYS_S[s])] = days
            points[(th, SYS_S[s])] = v
        # three-system mean: point = mean of the system points; series = day-wise mean of the three series
        mv = float(avg[pol][key]['value'])
        dsets = [set(series[(th, sc)]) for sc in SYS_S]
        common = sorted(set.intersection(*dsets))
        mine = {d: math.fsum(series[(th, sc)][d] for sc in SYS_S) / 3.0 for d in common}
        theirs = avg[pol][key].get('_days', {})
        r = {'theta': th, 'scope': 'mean', 'value': mv, 'n_days': len(mine),
             'day_sets_equal': all(x == dsets[0] for x in dsets),
             'max_diff_daywise_mean_vs_reporter_average': max([abs(mine[d] - theirs[d]) for d in mine]) if theirs else None,
             'diff_mean_of_points_vs_value': abs(math.fsum(points[(th, sc)] for sc in SYS_S) / 3.0 - mv)}
        r['pass'] = (r['day_sets_equal'] and len(mine) == n_days and r['max_diff_daywise_mean_vs_reporter_average'] is not None
                     and r['max_diff_daywise_mean_vs_reporter_average'] <= a.tol and r['diff_mean_of_points_vs_value'] <= a.tol)
        ibad = ibad or not r['pass']
        ichk.append(r)
        series[(th, 'mean')] = mine
        points[(th, 'mean')] = mv
    wjson(os.path.join(a.out, 'internal_check.json'), ichk)
    if ibad:
        return stop(5, 'internal check failed (see internal_check.json); no day table written')
    # ---- comparator (script 3) before anything day-level is written
    ok, rows = CMP.compare(ref, points, a.tol)
    wjson(os.path.join(a.out, 'compare.json'), rows)
    if not ok:
        return stop(3, 'comparator: recomputed theta points differ from the reference (see compare.json); '
                       'no day table written')
    # ---- day table
    tp = os.path.join(a.out, 'day_table.csv')
    with open(tp, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['system', 'vehicle_day', 'city_stratum', 'theta1', 'theta2', 'theta3', 'theta4'])
        for sc in SYS_S:
            for d in range(n_days):
                w.writerow([sc, dev.day_names[d], dev.day_city[d]] +
                           [repr(float(series[(th, sc)][d])) for th, _p, _f, _k in THETA])
    wjson(os.path.join(a.out, 'day_points.json'),
          {'%s|%s' % k: {'value': v, 'n_days': len(series[k])} for k, v in sorted(points.items())})
    rec.update(end=now(), rc=0, day_table_sha256=sha256_file(tp))
    wjson(os.path.join(a.out, 'run_record.json'), rec)
    with open(os.path.join(a.out, 'DONE'), 'w', encoding='utf-8') as f:
        f.write('rc 0\n')
    print('[d2_dayseries] %s done rc=0' % now(), file=sys.stderr, flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
