"""CL966 supplement 02 section 4: acceptance on the real outputs of b_real (local, read-only on fetched files).
P1 comparator rows; label arrays at open == CL231 CONFIG label_header; run-record input/module digests; P6; P7 (internal
rows + the synthetic day-level self-test of supplement 02 section 2); F1 checks on f1_results.json:
  P2 every SE recomputed by an independent slow loop over re-drawn indices (replicate mean = all drawn day values with
     multiplicity / drawn day instances; ddof 1), within 1e-12 relative;
  P3 stream records (PCG64, seed, fresh, B = 10,000) and index SHA reproduced by a fresh generator; one index matrix per
     scheme shared by the four thetas (one stream record per scheme);
  P4 every missing SE / DE carries an NA reason, replicate count 10,000 wherever an SE exists;
  P5 the fixed Boston disclosure on all 2A and DE_veh records; unknown-city group listed with the facts count.
usage: python -I -B verdict_b.py FETCHED_B_DIR CL231_RESULTS CODE_DIR FACTS OUT.txt
"""
import csv
import hashlib
import json
import math
import os
import sys

import numpy as np

L = []
TOL = 1e-9


def chk(name, ok, observed, expected):
    L.append('%s %s | observed: %s | expected: %s' % ('OK  ' if ok else 'FAIL', name, observed, expected))


def lj(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def fsha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def my_clusters(vds, scheme):
    if scheme == 'day':
        key = list(vds)
    elif scheme == '2A':
        key = [vd.split('_', 1)[1] for vd in vds]
    else:
        key = [vd.split('_', 1)[0] for vd in vds]
    ks = sorted(set(key), key=lambda s: s.encode('utf-8'))
    return [[j for j in range(len(vds)) if key[j] == k] for k in ks]


def main(a):
    H, R31, code, facts_p, out = a[1], a[2], a[3], a[4], a[5]
    B1 = os.path.join(H, 'b_real', 's1')
    runs = {}
    with open(os.path.join(R31, 'logs', 'runs_sha256.txt'), encoding='utf-8') as f:
        for line in f:
            p = line.split()
            if len(p) == 2:
                runs[p[1]] = p[0]
    rcf = open(os.path.join(H, 'b_real', 'rc'), encoding='utf-8').read().strip()
    chk('run rc file', rcf == 's1=0 s2=0', rcf, 's1=0 s2=0')
    # ---- P1
    cmp_ = lj(os.path.join(B1, 'compare.json'))
    mx = max(r['abs_diff'] for r in cmp_)
    chk('P1 16 comparator rows all within 1e-9 mm', len(cmp_) == 16 and all(r['pass'] for r in cmp_),
        '%d rows, %d pass, max |diff| %r' % (len(cmp_), sum(r['pass'] for r in cmp_), mx), '16 rows, all pass')
    # ---- label arrays at open, run-record digests
    rr = lj(os.path.join(B1, 'run_record.json'))
    cfg = lj(os.path.join(R31, 'runs', 'own', 'CONFIG.json'))
    exp = {k: v['sha256'] for k, v in cfg['label_header']['arrays'].items()}
    got = rr['label_open']['arrays']
    chk('label arrays at open == CL231 CONFIG label_header (4 arrays)', got == exp and len(got) == 4,
        {k: v[:12] for k, v in sorted(got.items())}, {k: v[:12] for k, v in sorted(exp.items())})
    chk('label table opened as real (synthetic False)', rr['label_open']['synthetic'] is False,
        rr['label_open']['synthetic'], False)
    ins = rr['input_sha256']
    want = {'unlock': 'ca2992dbcd681d4cf53576b54c542bdf33e08bfea0835597b97250a9d8f29342',
            'reference': runs.get('./own/report_P7.json'),
            'stat_inference': 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df',
            'features_MANIFEST.json': cfg['features_manifest_sha256']}
    chk('run record input digests (unlock, reference, stat_inference, MANIFEST)', all(ins.get(k) == v for k, v in want.items()),
        {k: str(ins.get(k))[:12] for k in want}, {k: str(v)[:12] for k, v in want.items()})
    ms = rr['module_sha256']
    wm = {'cl162.core': '933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60',
          'cl162.labels': '8aaa2dfda3d182893436c723b9e345fd3f47d3e5b37fcc00920267e2732cae22',
          'cl162.report': '96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa'}
    chk('run record module digests (core, labels, report)', all(ms.get(k) == v for k, v in wm.items()),
        {k: str(ms.get(k))[:12] for k in wm}, {k: v[:12] for k, v in wm.items()})
    # ---- P6
    ac = lj(os.path.join(B1, 'actions_check.json'))
    ok6 = len(ac) == 6 and all(r['pass'] and r['csv_sha256'] == runs.get('./own/actions/%s_s%d.csv' % (r['policy'], r['system']))
                               and r['selection_sha256'] == runs.get('./own/selection/%s_s%d.json' % (r['policy'], r['system']))
                               for r in ac)
    chk('P6 six rebuilt action digests == selection oof_actions_sha256; files == CL231 runs_sha256', ok6,
        ['%s s%d %s' % (r['policy'], r['system'], str(r['digest_observed'])[:12]) for r in ac], 'six pass')
    # ---- P7
    ic = lj(os.path.join(B1, 'internal_check.json'))
    worst = max(max(r.get('diff_series_mean_vs_value', 0.0), r.get('diff_indep_agg_vs_value', 0.0),
                    r.get('max_diff_daywise_mean_vs_reporter_average') or 0.0, r.get('diff_mean_of_points_vs_value', 0.0))
                for r in ic)
    chk('P7 16 internal rows pass (series mean, independent aggregation, three-system day-wise mean)',
        len(ic) == 16 and all(r['pass'] for r in ic), '%d rows, max diff %r, n_days %s' %
        (len(ic), worst, sorted({r['n_days'] for r in ic})), '16 rows <= 1e-9, n_days 40')
    st = open(os.path.join(H, 'b_pre', 'selftest_p7_daylevel.txt'), encoding='utf-8').read().splitlines()
    chk('P7 must-fail (supplement 02): day-level self-test on the A2 synthetic table',
        sum(l.startswith('OK') for l in st) == 3 and not any(l.startswith('FAIL') for l in st),
        [l.split(' | ')[1] for l in st if 'must-fail' in l], '3 OK, must-fail line OK')
    # ---- F1
    sys.path.insert(0, code)
    import d2_f1 as F
    tp = os.path.join(B1, 'day_table.csv')
    res = lj(os.path.join(H, 'b_real', 's2', 'f1_results.json'))
    chk('F1 input day table digest == fetched day table', res['inputs']['day_table_sha256'] == fsha(tp),
        res['inputs']['day_table_sha256'][:12], fsha(tp)[:12])
    chk('F1 B and seed', (res['inputs']['replicates'], res['inputs']['seed']) == (10000, 20261021),
        (res['inputs']['replicates'], res['inputs']['seed']), (10000, 20261021))
    mats = F.scope_matrices(F.read_day_table(tp))
    facts = lj(facts_p)
    p2_worst, p2_n, p3_bad, p4_bad, p5_n, p5_bad = 0.0, 0, [], [], 0, []
    for sc, (vds, city, X) in mats.items():
        S = res['scopes'][sc]
        for scheme in ('2A', '2B', 'day'):
            members = my_clusters(vds, scheme)
            G = len(members)
            srec = S['streams'][scheme]
            rng = np.random.Generator(np.random.PCG64(20261021))
            idx = rng.integers(0, G, size=(10000, G))
            ish = hashlib.sha256(np.ascontiguousarray(idx, dtype='<i8').tobytes()).hexdigest()
            if not (srec.get('bit_generator') == 'PCG64' and srec.get('seed') == 20261021 and srec.get('fresh_generator')
                    is True and srec.get('B') == 10000 and srec.get('G') == G and srec.get('index_sha256') == ish):
                p3_bad.append('%s %s' % (sc, scheme))
            reps = np.empty((10000, 4))
            for b in range(10000):
                rows = [j for c in idx[b] for j in members[c]]
                reps[b] = X[rows].sum(axis=0) / len(rows)
            for k, th in enumerate(('theta1', 'theta2', 'theta3', 'theta4')):
                r = S['schemes'][scheme][th]
                if r['se'] is None:
                    if not r.get('na'):
                        p4_bad.append('%s %s %s se None without reason' % (sc, scheme, th))
                    continue
                if r.get('replicates') != 10000:
                    p4_bad.append('%s %s %s replicates %r' % (sc, scheme, th, r.get('replicates')))
                se = float(np.std(reps[:, k], ddof=1))
                p2_worst = max(p2_worst, abs(se - r['se']) / se)
                p2_n += 1
                if scheme == '2A':
                    p5_n += 1
                    if r.get('fixed_disclosure') != F.BOSTON_DISCLOSURE:
                        p5_bad.append('%s 2A %s' % (sc, th))
        for th in ('theta1', 'theta2', 'theta3', 'theta4'):
            for nm in ('DE_veh', 'DE_date'):
                d = S['DE'][th][nm]
                if d['value'] is None and not d.get('na'):
                    p4_bad.append('%s %s %s value None without reason' % (sc, th, nm))
            p5_n += 1
            if S['DE'][th]['DE_veh'].get('fixed_disclosure') != F.BOSTON_DISCLOSURE:
                p5_bad.append('%s DE_veh %s' % (sc, th))
        if S['city_unknown']['n_vehicle_days'] != facts['group_vehicle_day_counts']['城市未知组']:
            p5_bad.append('%s unknown group count %r' % (sc, S['city_unknown']['n_vehicle_days']))
    chk('P2 independent slow-loop SE == recorded SE (all scopes, schemes, thetas with an SE)', p2_worst <= 1e-12,
        'max relative diff %r over %d SEs' % (p2_worst, p2_n), '<= 1e-12')
    chk('P3 stream records and index SHA reproduced by a fresh PCG64(20261021), B = 10,000 (12 streams)', not p3_bad,
        p3_bad or '12 of 12', 'all reproduced')
    chk('P4 every missing SE / DE has an NA reason; replicates 10,000 where an SE exists', not p4_bad, p4_bad or 'none', 'none')
    chk('P5 fixed Boston disclosure on all 2A and DE_veh records; unknown-city group with the facts count', not p5_bad and p5_n == 32,
        p5_bad or '%d records carry it; unknown group count %d' % (p5_n, facts['group_vehicle_day_counts']['城市未知组']),
        '32 records; count from facts')
    na_list = []
    for sc in res['scopes']:
        S = res['scopes'][sc]
        for scheme in ('2A', '2B', 'day'):
            for th in ('theta1', 'theta2', 'theta3', 'theta4'):
                if S['schemes'][scheme][th].get('na'):
                    na_list.append('%s %s %s: %s' % (sc, scheme, th, S['schemes'][scheme][th]['na']))
    L.append('     info NA entries in schemes: %s' % (na_list or 'none'))
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))
    nf = sum(1 for l in L if l.startswith('FAIL'))
    print('FAIL count: %d of %d' % (nf, sum(1 for l in L if l[:4] in ('OK  ', 'FAIL'))))
    return 1 if nf else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
