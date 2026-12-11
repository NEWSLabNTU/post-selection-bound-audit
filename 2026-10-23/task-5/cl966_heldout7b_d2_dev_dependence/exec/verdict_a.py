"""CL966 segment A verdict (local, read-only on fetched outputs).  Prints observed vs expected for P6-P10, and runs each
property's must-fail case.  Exit 1 if any line is FAIL.

usage: python -I -B verdict_a.py --fetched DIR --cl231 CL231_RESULTS_DIR --bundle records/bundle_sha256.txt
                                 --p10 P10_B_INPUTS.tsv --spec F1_SPEC_v1.md --code exec/code --features-sha s06.out --out FILE
"""
import argparse
import csv
import json
import os
import sys

L = []


def chk(name, ok, observed, expected):
    L.append('%s %s | observed: %s | expected: %s' % ('OK  ' if ok else 'FAIL', name, observed, expected))


def lj(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def rtxt(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def sha_list(p, strip='./'):
    out = {}
    for line in rtxt(p).splitlines():
        parts = line.split()
        if len(parts) >= 2 and len(parts[0]) == 64:
            out[parts[1].lstrip('*')] = parts[0]
    return out


def p8_verdict(run_dir):
    """True iff the run shows the comparator refusing: s1 rc 3, STOP_rc3, compare.json with a failing row, no table."""
    rc = rtxt(os.path.join(run_dir, 'rc')).strip() if os.path.exists(os.path.join(run_dir, 'rc')) else None
    stop3 = os.path.exists(os.path.join(run_dir, 's1', 'STOP_rc3'))
    table = os.path.exists(os.path.join(run_dir, 's1', 'day_table.csv'))
    s2 = os.path.exists(os.path.join(run_dir, 's2'))
    cmpf = os.path.join(run_dir, 's1', 'compare.json')
    nfail = sum(1 for r in lj(cmpf) if not r['pass']) if os.path.exists(cmpf) else None
    ok = rc == 's1=3 s2=skipped' and stop3 and not table and not s2 and bool(nfail)
    return ok, 'rc=%r STOP_rc3=%s day_table=%s s2=%s compare_fail_rows=%s' % (rc, stop3, table, s2, nfail)


REQUIRED_P10 = ('label_table_HEADER', 'unlock_file', 'label_array_D', 'label_array_Gdel', 'label_array_JS0',
                'label_array_switch', 'code_core', 'code_labels', 'code_report', 'stat_inference', 'features_MANIFEST',
                'report_P7', 'launcher', 'script_dayseries', 'script_compare', 'script_f1', 'facts_cluster_structure',
                'features_x_oi.npy', 'features_x_o.npy', 'features_index_oi.npy', 'features_windows_index.csv',
                'features_eval_windows.csv')
REAL_ITEMS = ('label_table_HEADER', 'unlock_file', 'label_array_D', 'label_array_Gdel', 'label_array_JS0',
              'label_array_switch')


def p10_check(rows, observed, runs_sha, bundle):
    """Returns (ok, details).  Every required item present with a source; real-table items never checked;
    every check_in_A=yes item equals its expected digest in the A observation."""
    items = {r['item']: r for r in rows}
    det, ok = [], True
    for k in REQUIRED_P10:
        if k not in items:
            det.append('missing ' + k)
            ok = False
    for k in ('actions_%s_s%d' % (p, s) for p in ('P_del', 'G_direct') for s in (20261006, 20261007, 20261008)):
        if k not in items:
            det.append('missing ' + k)
            ok = False
    for k, r in items.items():
        if not r['expected_source'].strip() or not r['expected_sha256'].strip():
            det.append('%s: no expected digest or source' % k)
            ok = False
        if k in REAL_ITEMS:
            if r['check_in_A'].startswith('yes'):
                det.append('%s: real-table item marked for checking in A' % k)
                ok = False
            continue
        if not r['check_in_A'].startswith('yes'):
            continue
        p = r['path_241']
        exp = r['expected_sha256']
        if exp.startswith('from runs_sha256'):
            exp = runs_sha.get('./' + p.split('/policy_real_cl231/runs/')[1])
        elif exp.startswith('from records/bundle'):
            exp = bundle.get(os.path.basename(p))
        obs = observed.get(p)
        if exp is not None and exp.startswith('prefix '):
            pre = exp.split()[1]
            if obs is None or not obs.startswith(pre):
                det.append('%s: observed %s expected prefix %s' % (k, obs, pre))
                ok = False
            continue
        if exp is None or obs != exp:
            det.append('%s: observed %s expected %s' % (k, obs, exp))
            ok = False
    return ok, det


def main(argv=None):
    ap = argparse.ArgumentParser()
    for k in ('fetched', 'cl231', 'bundle', 'p10', 'spec', 'code', 'out', 'features-sha'):
        ap.add_argument('--' + k, required=True)
    a = ap.parse_args(argv)
    H = a.fetched
    runs_sha = sha_list(os.path.join(a.cl231, 'logs', 'runs_sha256.txt'))
    bundle = sha_list(a.bundle)
    # ---- P6 actions identity (A2 run) + must-fail from the server self-test
    ac = lj(os.path.join(H, 'a2', 's1', 'actions_check.json'))
    for r in ac:
        sel = './own/selection/%s_s%d.json' % (r['policy'], r['system'])
        csvp = './own/actions/%s_s%d.csv' % (r['policy'], r['system'])
        chk('P6 %s s%d digest == selection oof_actions_sha256' % (r['policy'], r['system']), r['pass'],
            str(r['digest_observed'])[:16], str(r['digest_expected'])[:16])
        chk('P6 %s s%d CSV/selection files are the CL231 ones' % (r['policy'], r['system']),
            r['csv_sha256'] == runs_sha.get(csvp) and r['selection_sha256'] == runs_sha.get(sel),
            '%s/%s' % (r['csv_sha256'][:12], r['selection_sha256'][:12]),
            '%s/%s (runs_sha256.txt)' % (str(runs_sha.get(csvp))[:12], str(runs_sha.get(sel))[:12]))
    chk('P6 six pairs checked', len(ac) == 6, len(ac), 6)
    st = rtxt(os.path.join(H, 'selftest_server.txt')).splitlines()
    for line in st:
        if line[5:].startswith('P6'):
            chk('P6 server: ' + line[5:].split(' | ')[0], line.startswith('OK'), line.split(' | ')[1], line.split(' | ')[2])
    # ---- P7 day series mean == point; independent aggregation; must-fail
    ic = lj(os.path.join(H, 'a2', 's1', 'internal_check.json'))
    for r in ic:
        if r['scope'] == 'mean':
            chk('P7 %s mean: day-wise average == reporter average, mean of points == value' % r['theta'], r['pass'],
                '%r / %r' % (r['max_diff_daywise_mean_vs_reporter_average'], r['diff_mean_of_points_vs_value']),
                '<= 1e-9 each, n_days 40')
        else:
            chk('P7 %s %s: series mean == value; indep == value; n_days' % (r['theta'], r['scope']), r['pass'],
                '%r / %r / %d' % (r['diff_series_mean_vs_value'], r['diff_indep_agg_vs_value'], r['n_days']),
                '<= 1e-9 / <= 1e-9 / 40')
    chk('P7 16 internal rows', len(ic) == 16, len(ic), 16)
    for line in st:
        if line[5:].startswith('P7'):
            chk('P7 server: ' + line[5:].split(' | ')[0], line.startswith('OK'), line.split(' | ')[1], line.split(' | ')[2])
    # ---- P8 comparator refuses under synthetic labels; must-fail = the same verdict applied to the A2 pass run
    ok, d = p8_verdict(os.path.join(H, 'a1'))
    chk('P8 A1 (synthetic labels vs CL231 P7): comparator refuses, no table', ok, d,
        "rc='s1=3 s2=skipped', STOP_rc3, no day_table, no s2, >=1 failing compare row")
    ok2, d2 = p8_verdict(os.path.join(H, 'a2'))
    chk('P8 must-fail: the P8 verdict on A2 (comparator passed) says not-refused', not ok2, d2, 'verdict False')
    a2rc = rtxt(os.path.join(H, 'a2', 'rc')).strip()
    chk('P8 pass path A2 rc', a2rc == 's1=0 s2=0', a2rc, 's1=0 s2=0')
    # ---- P9 and P2-P5 (F1 self-test)
    for line in rtxt(os.path.join(H, 'selftest_f1.txt')).splitlines():
        if line[:4] in ('OK  ', 'FAIL'):
            chk('F1 selftest: ' + line[5:].split(' | ')[0], line.startswith('OK'), line.split(' | ')[1],
                line.split(' | ')[2] if line.count(' | ') >= 2 else '')
    # ---- Boston disclosure text equals F1 spec line 56 content
    spec = rtxt(a.spec).splitlines()
    sys.path.insert(0, a.code)
    import d2_f1
    chk('Boston disclosure string is in F1_SPEC line 56', d2_f1.BOSTON_DISCLOSURE in spec[55],
        d2_f1.BOSTON_DISCLOSURE[:20], 'substring of line 56')
    res = lj(os.path.join(H, 'a2', 's2', 'f1_results.json'))
    chk('A2 f1_results has 4 scopes', len(res.get('scopes', res)) >= 4, sorted(res.get('scopes', res))[:6], '>= 4 scopes')
    # ---- P10
    obs = {}
    for line in (rtxt(os.path.join(H, 'inputs_sha256.txt')) + '\n' + rtxt(a.features_sha)).splitlines():
        parts = line.split()
        if len(parts) == 2 and len(parts[0]) == 64:
            obs[parts[1]] = parts[0]
    with open(a.p10, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    ok, det = p10_check(rows, obs, runs_sha, bundle)
    chk('P10 B input list complete, A-checkable items match', ok, det or 'no discrepancies',
        '22 required items + 6 actions present; yes-items equal expected')
    mut = [r for r in rows if r['item'] != 'unlock_file']
    okm, detm = p10_check(mut, obs, runs_sha, bundle)
    chk('P10 must-fail: list without the unlock row is refused', not okm, detm, "refused with 'missing unlock_file'")
    mut2 = [r for r in rows if r['item'] != 'label_table_HEADER']
    okm2, detm2 = p10_check(mut2, obs, runs_sha, bundle)
    chk('P10 must-fail: list without the table header row is refused', not okm2, detm2,
        "refused with 'missing label_table_HEADER'")
    nyes = sum(1 for r in rows if r['check_in_A'].startswith('yes'))
    chk('P10 real-table items listed but not checked', all(not r['check_in_A'].startswith('yes') for r in rows
                                                          if r['item'] in REAL_ITEMS),
        '%d rows, %d checked in A' % (len(rows), nyes), 'six real-table rows check_in_A=no')
    with open(a.out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))
    nf = sum(1 for l in L if l.startswith('FAIL'))
    print('FAIL count: %d of %d' % (nf, len(L)))
    return 1 if nf else 0


if __name__ == '__main__':
    sys.exit(main())
