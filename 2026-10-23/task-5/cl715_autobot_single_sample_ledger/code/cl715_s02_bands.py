"""CL772 supplement 02 section 3 (M), local part: rows M1, M2, M3 and the range of each end of 41 registered bands.

Inputs (all by explicit path): the saved s38 output (the DAYS.json line between DAYS_BEGIN / DAYS_END, checked against the digest
printed on 241); the band function, the named local stat_inference.py (supplement 02 section 6; its digest is printed); the stored
bands in the named local copies: report_P7.json (per-system and three-system bands), the three T1_B1.csv (H), and the three cl168
BANDS.json (migration).

Per band (rows of analyze_effect: city, vehicle_day, B = 1, D = y_d):
  M1  analyze_effect on the day values must reproduce the stored theta_hat, se, q and both ends (relative 1e-12) and the stored
      bootstrap_index_sha256 (bitwise; T1_B1 stores none, so H is compared with the P7 digest of the same seed, which has the same
      city sizes).
  range (supplement 02 section 3, unchanged): b = sum_c w_c mean_c(beta); S = sqrt(sum_c w_c^2 sum_c beta^2 / (n_c (n_c - 1)));
      per replicate r of the registered index (make_index_bundle, the digest above): b*_r, S*_r from the drawn days, theta*_r,
      se*_r, t*_r exactly as analyze_effect computes them; Delta_r = (b*_r + b + |t*_r| S*_r) / (se*_r - S*_r), infinite when
      se*_r <= S*_r; q_hi = ord(|t*| + Delta), q_lo = ord(max(|t*| - Delta, 0)) at the zero-based index 9,874; with the
      analyze_effect denominator den (= sum_c w_c, 1 up to rounding) every bound is divided by den:
      upper end in [theta - b + q_lo max(se - S, 0), theta + b + q_hi (se + S)], lower end in [theta - b - q_hi (se + S),
      theta + b - q_lo max(se - S, 0)].
  M3  reading unchanged when each end's whole range lies on the same side of 0 and of Delta as the stored end (strict >), and
      theta +- b on the same side as theta.
  M2  66 perturbations of the day values within +-beta_d (30 random signs at +-beta_d, 30 uniform, all +, all -, one city + and the
      rest -, and the reverse, for the first two cities): the ends recomputed by analyze_effect must fall in the ranges (relative
      1e-12); the same ends are also checked against the narrowed ranges end +- b, and the number outside is reported.
The three-system bands use the mean over the three seeds of y_d and of beta_d (same days required). H three-system: point only.
Stop conditions (exit 4, the full table is still written): a band not reproduced, a reading that changes, an undefined range.
usage: python -E -s -B cl715_s02_bands.py --days-output S38_OUT.txt --si STAT_INFERENCE.py --p7 JSON --t1b1 S1=CSV,S2=CSV,S3=CSV
                                          --transfer-bands JSON1,JSON2,JSON3 --out NEW.json
       python -E -s -B cl715_s02_bands.py --si STAT_INFERENCE.py --selftest NEW.json
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import math
import os
import sys

import numpy as np

READINGS = ('H', 'U_R_swap', 'U_H_cv', 'U_G_direct', 'U_P_del', 'theta1', 'theta2', 'theta3', 'theta4')
P7KEY = {'U_R_swap': ('R_swap', '1_U'), 'U_H_cv': ('H_cv', '1_U'), 'U_G_direct': ('G_direct', '1_U'), 'U_P_del': ('P_del', '1_U'),
         'theta1': ('P_del', '4_theta1'), 'theta2': ('P_del', '4_theta2'), 'theta3': ('G_direct', '4_F_excess'),
         'theta4': ('G_direct', '4_F')}
T3_TRANSFER = 'oracle-action transfer: day-equal mean of D^(dst)_w(a*_src), all windows (zero extension)'
N_PERTURB = 30


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def load_si(path):
    spec = importlib.util.spec_from_file_location('stat_inference_cl772', path)
    m = importlib.util.module_from_spec(spec)
    sys.modules['stat_inference_cl772'] = m
    spec.loader.exec_module(m)
    return m


def rel_eq(a, b, tol=1e-12):
    a, b = float(a), float(b)
    return a == b or abs(a - b) <= tol * abs(b)


def flags(x, delta):
    return (bool(x > 0), bool(x > delta))


def end_reading(end, r_lo, r_hi, delta):
    """M3: the stored end and both extremes of its range on the same side of 0 and of Delta."""
    f = flags(end, delta)
    return bool(flags(r_lo, delta) == f and flags(r_hi, delta) == f)


def groups_of(days, city, y, beta):
    order = sorted(range(len(days)), key=lambda i: (city[i].encode('utf-8'), days[i].encode('utf-8')))
    g = {}
    for i in order:
        g.setdefault(city[i], []).append(i)
    return {c: (np.array([y[i] for i in ix], dtype=np.float64), np.array([beta[i] for i in ix], dtype=np.float64)) for c, ix in g.items()}


def band_range(SI, days, city, y, beta):
    rows = [{'city': city[i], 'vehicle_day': days[i], 'B': 1.0, 'D': float(y[i])} for i in range(len(days))]
    e = SI.analyze_effect(rows, expected_cities=SI.EXPECTED_CITIES)
    g = groups_of(days, city, y, beta)
    sizes = {c: len(v[0]) for c, v in g.items()}
    n_total = sum(sizes.values())
    w = {c: sizes[c] / n_total for c in g}
    den = 0.0
    for c in g:
        den += w[c] * float(np.mean(np.ones(sizes[c])))
    b = sum(w[c] * float(np.mean(g[c][1])) for c in g) / den
    S = math.sqrt(sum(w[c] ** 2 * float(np.sum(g[c][1] ** 2)) / (sizes[c] * (sizes[c] - 1)) for c in g)) / den
    bundle = SI.make_index_bundle(sizes)
    R = bundle.replicates
    numerator = np.zeros(R); denominator = np.zeros(R); bstar = np.zeros(R); s2 = np.zeros(R)
    sel = {}
    for c in bundle.cities:
        yy, bb = g[c]
        idx = bundle.indices[c]
        ys, bs = yy[idx], np.ones_like(yy)[idx]
        sel[c] = (bs, ys)
        wc = sizes[c] / n_total
        denominator += wc * np.mean(bs, axis=1)
        numerator += wc * np.mean(ys, axis=1)
        bet = bb[idx]
        bstar += wc * np.mean(bet, axis=1)
        s2 += wc ** 2 * np.sum(bet ** 2, axis=1) / (sizes[c] * (sizes[c] - 1))
    theta_star = numerator / denominator
    var = np.zeros(R)
    for c in bundle.cities:
        bs, ys = sel[c]
        wc = sizes[c] / n_total
        var += (wc * wc) * np.var(ys - theta_star[:, None] * bs, axis=1, ddof=1) / sizes[c]
    se_star = np.sqrt(var) / denominator
    t_abs = np.abs((theta_star - e['theta_hat']) / se_star)
    bstar, Sstar = bstar / denominator, np.sqrt(s2) / denominator
    K = int(e['quantile_zero_based_index'])
    q_check = float(np.sort(t_abs)[K])
    with np.errstate(divide='ignore', invalid='ignore'):
        Dl = np.where(se_star > Sstar, (bstar + b + t_abs * Sstar) / (se_star - Sstar), np.inf)
    q_hi = float(np.sort(t_abs + Dl)[K])
    q_lo = float(np.sort(np.maximum(t_abs - Dl, 0.0))[K])
    th, se = float(e['theta_hat']), float(e['se'])
    hi_rng = (th - b + q_lo * max(se - S, 0.0), th + b + q_hi * (se + S))
    lo_rng = (th - b - q_hi * (se + S), th + b - q_lo * max(se - S, 0.0))
    return {'e': e, 'b': b, 'S': S, 'den': den, 'q_lo': q_lo, 'q_hi': q_hi, 'q_recomputed': q_check, 'hi_range': hi_rng,
            'lo_range': lo_rng, 'undefined_replicates': int(np.sum(~np.isfinite(Dl))), 'bundle': bundle, 'rows': rows}


def perturb(SI, rows, beta, city, bundle, rng, n=N_PERTURB):
    """Day-value perturbations within +-beta (M2). Returns a list of (ci_low, ci_high)."""
    y = np.array([r['D'] for r in rows]); beta = np.asarray(beta, dtype=np.float64)
    deltas = [beta * rng.choice([-1.0, 1.0], size=len(y)) for _ in range(n)]
    deltas += [beta * rng.uniform(-1.0, 1.0, size=len(y)) for _ in range(n)]
    deltas += [beta.copy(), -beta]
    cs = sorted(set(city), key=lambda c: c.encode('utf-8'))[:2]
    for c in cs:
        m = np.array([1.0 if x == c else -1.0 for x in city])
        deltas += [beta * m, -beta * m]
    out = []
    for d in deltas:
        rr = [dict(r, D=float(y[i] + d[i])) for i, r in enumerate(rows)]
        e2 = SI.analyze_effect(rr, expected_cities=SI.EXPECTED_CITIES, bundle=bundle)
        out.append((e2['ci_low'], e2['ci_high']))
    return out


def inside(x, lo, hi, tol=1e-12):
    return bool(lo - tol * max(1.0, abs(lo)) <= x <= hi + tol * max(1.0, abs(hi)))


def evaluate(SI, name, days, city, y, beta, stored, delta, rng):
    r = band_range(SI, days, city, y, beta)
    e = r['e']
    repro = {k: rel_eq(e[k2], stored[k]) for k, k2 in (('theta', 'theta_hat'), ('se', 'se'), ('q', 'q'), ('low', 'ci_low'),
                                                        ('high', 'ci_high'))}
    repro['bootstrap_sha'] = bool(e.get('bootstrap_index_sha256') == stored['sha'])
    repro['q_recomputed_equal'] = bool(r['q_recomputed'] == e['q'])
    repro['usable'] = bool(e.get('usable'))
    lo_end, hi_end = e['ci_low'], e['ci_high']
    lo_ok = end_reading(lo_end, r['lo_range'][0], r['lo_range'][1], delta)
    hi_ok = end_reading(hi_end, r['hi_range'][0], r['hi_range'][1], delta)
    th, b = e['theta_hat'], r['b']
    pt_ok = bool(flags(th - b, delta) == flags(th, delta) == flags(th + b, delta))
    defined = all(math.isfinite(x) for x in r['lo_range'] + r['hi_range'])
    mv = max(lo_end - r['lo_range'][0], r['lo_range'][1] - lo_end, hi_end - r['hi_range'][0], r['hi_range'][1] - hi_end)
    pert = perturb(SI, r['rows'], beta, city, r['bundle'], rng)
    out_strict = sum(1 for lo, hi in pert if not (inside(lo, *r['lo_range']) and inside(hi, *r['hi_range'])))
    out_narrow = sum(1 for lo, hi in pert if not (inside(lo, lo_end - b, lo_end + b) and inside(hi, hi_end - b, hi_end + b)))
    margin = lambda lo, hi: min(abs(lo), abs(hi), abs(lo - delta), abs(hi - delta))
    return {'band': name, 'n_days': len(days), 'stored': stored, 'repro': repro, 'reproduced': all(repro.values()),
            'theta_hat': th, 'se': e['se'], 'q': e['q'], 'ends': [lo_end, hi_end], 'b': b, 'S': r['S'], 'den': r['den'],
            'q_lo': r['q_lo'], 'q_hi': r['q_hi'], 'lo_range': list(r['lo_range']), 'hi_range': list(r['hi_range']),
            'max_end_movement': mv, 'movement_over_b': (mv / b) if b > 0 else None, 'undefined_replicates': r['undefined_replicates'],
            'range_defined': defined, 'lo_unchanged': lo_ok, 'hi_unchanged': hi_ok, 'point_unchanged': pt_ok,
            'reading_unchanged': bool(lo_ok and hi_ok and pt_ok and defined),
            'min_distance_of_ranges_to_0_or_delta': min(margin(*r['lo_range']), margin(*r['hi_range'])),
            'M2_perturbations': len(pert), 'M2_outside_strict': out_strict, 'M2_outside_narrowed_end_pm_b': out_narrow}


def extract_days(path):
    lines = open(path, encoding='utf-8').read().splitlines()
    i, j = lines.index('DAYS_BEGIN'), lines.index('DAYS_END')
    body = lines[i + 1:j]
    shas = [l.split()[1] for l in lines if l.startswith('DAYS_SHA256 ')]
    if len(body) != 1 or len(shas) != 1:
        raise SystemExit('STOP: DAYS block malformed')
    got = hashlib.sha256((body[0] + '\n').encode('utf-8')).hexdigest()
    if got != shas[0]:
        raise SystemExit('STOP: DAYS sha256 %s != printed %s' % (got, shas[0]))
    return json.loads(body[0]), got


def run(a):
    if os.path.exists(a.out):
        print('STOP: output exists'); return 2
    SI = load_si(a.si)
    days_all, days_sha = extract_days(a.days_output)
    p7 = json.load(open(a.p7, encoding='utf-8'))
    delta = float(p7['delta_mm'])
    t1 = dict(x.split('=', 1) for x in a.t1b1.split(','))
    tb = [json.load(open(p, encoding='utf-8')) for p in a.transfer_bands.split(',')]
    inputs = {'si': (a.si, sha(a.si)), 'p7': (a.p7, sha(a.p7)), 'days_output': (a.days_output, sha(a.days_output)),
              'days_json_sha256': days_sha}
    inputs.update({'t1b1_' + s: (p, sha(p)) for s, p in t1.items()})
    inputs.update({'transfer_bands_%d' % i: (p, sha(p)) for i, p in enumerate(a.transfer_bands.split(','))})
    seeds = sorted(days_all['seeds'])
    rows = []
    rng = np.random.default_rng(772)

    def p7band(d):
        bd = d['band']
        return {'theta': bd['estimate'], 'se': bd['se'], 'q': bd['q'], 'low': bd['low'], 'high': bd['high'],
                'sha': bd['bootstrap_index_sha256'], 'value': d['value']}

    for s in seeds:
        ser = days_all['seeds'][s]['series']
        for r in READINGS:
            blk = ser[r]
            if r == 'H':
                row = [x for x in csv.DictReader(open(t1[s], encoding='utf-8', newline=''))
                       if x['item'] == 'H (oracle headroom)' and x['stratum'] == 'all' and x['stat'] == 'day-equal mean']
                if len(row) != 1:
                    raise SystemExit('STOP: H row not unique in %s' % t1[s])
                x = row[0]
                st = {'theta': float(x['value']), 'se': float(x['band_se']), 'q': float(x['band_q']), 'low': float(x['band_low']),
                      'high': float(x['band_high']), 'value': float(x['value']),
                      'sha': p7['policies']['R_swap']['per_system'][s]['1_U']['band']['bootstrap_index_sha256'],
                      'sha_source': 'P7 R_swap per_system band of the same seed (T1_B1 stores no index digest)'}
            else:
                pol, key = P7KEY[r]
                st = p7band(p7['policies'][pol]['per_system'][s][key])
            rows.append(dict(evaluate(SI, '%s %s' % (s, r), blk['days'], blk['city'], blk['y'], blk['beta'], st, delta, rng),
                             kind='per_system', seed=s, reading=r))
    # three-system: mean over seeds of y_d and of beta_d (same days and cities required)
    base = days_all['seeds'][seeds[0]]['series']
    for r in READINGS:
        blks = [days_all['seeds'][s]['series'][r] for s in seeds]
        if any(bk['days'] != blks[0]['days'] or bk['city'] != blks[0]['city'] for bk in blks):
            raise SystemExit('STOP: days or cities differ between seeds for %s' % r)
        y = list(np.mean([bk['y'] for bk in blks], axis=0)); beta = list(np.mean([bk['beta'] for bk in blks], axis=0))
        if r == 'H':
            th, b = float(np.mean(y)), float(np.mean(beta))
            rows.append({'band': 'three-system H', 'kind': 'three_system', 'reading': 'H', 'point_only': True, 'theta_hat': th, 'b': b,
                         'point_unchanged': bool(flags(th - b, delta) == flags(th, delta) == flags(th + b, delta)),
                         'reading_unchanged': bool(flags(th - b, delta) == flags(th, delta) == flags(th + b, delta)),
                         'reproduced': None, 'range_defined': True})
            continue
        pol, key = P7KEY[r]
        st = p7band(p7['theta'][r]) if r.startswith('theta') else p7band(p7['policies'][pol]['mean_of_systems'][key])
        rows.append(dict(evaluate(SI, 'three-system %s' % r, blks[0]['days'], blks[0]['city'], y, beta, st, delta, rng),
                         kind='three_system', reading=r))
    for dr, blk in sorted(days_all['migration'].items()):
        key = '3|%s|%s' % (T3_TRANSFER, dr)
        hits = [t[key] for t in tb if key in t]
        if len(hits) != 1:
            raise SystemExit('STOP: transfer band %s found %d times' % (dr, len(hits)))
        h = hits[0]
        st = {'theta': h['theta_hat'], 'se': h['se'], 'q': h['q'], 'low': h['ci_low'], 'high': h['ci_high'],
              'sha': h['bootstrap_index_sha256']}
        rows.append(dict(evaluate(SI, 'migration %s' % dr, blk['days'], blk['city'], blk['y'], blk['beta'], st, delta, rng),
                         kind='migration', direction=dr))
    m1_neg = None
    first = days_all['seeds'][seeds[0]]['series']['U_R_swap']
    y2 = list(first['y']); y2[0] = y2[0] * (1 + 1e-6) if y2[0] != 0 else 1e-6
    st0 = p7band(p7['policies']['R_swap']['per_system'][seeds[0]]['1_U'])
    neg = evaluate(SI, 'M1 must-fail', first['days'], first['city'], y2, first['beta'], st0, delta, np.random.default_rng(1))
    m1_neg = {'reproduced': neg['reproduced'], 'repro': neg['repro']}
    banded = [x for x in rows if not x.get('point_only')]
    summary = {'bands': len(banded), 'point_only': len(rows) - len(banded),
               'all_reproduced': all(x['reproduced'] for x in banded), 'all_ranges_defined': all(x['range_defined'] for x in rows),
               'all_readings_unchanged': all(x['reading_unchanged'] for x in rows),
               'M2_perturbations': sum(x['M2_perturbations'] for x in banded),
               'M2_outside_strict': sum(x['M2_outside_strict'] for x in banded),
               'M2_outside_narrowed': sum(x['M2_outside_narrowed_end_pm_b'] for x in banded),
               'M2_bands_with_narrowed_outside': sum(1 for x in banded if x['M2_outside_narrowed_end_pm_b'] > 0),
               'M1_must_fail_not_reproduced': not m1_neg['reproduced'],
               'max_movement_over_b': max(x['movement_over_b'] for x in banded if x['movement_over_b'] is not None),
               'min_distance_to_0_or_delta': min(x['min_distance_of_ranges_to_0_or_delta'] for x in banded),
               'undefined_replicates_max': max(x['undefined_replicates'] for x in banded)}
    res = {'delta_mm': delta, 'inputs': inputs, 'summary': summary, 'M1_must_fail': m1_neg, 'rows': rows}
    with open(a.out, 'x', encoding='utf-8') as fh:
        fh.write(json.dumps(res, sort_keys=True, ensure_ascii=False, separators=(',', ':'), default=float) + '\n')
    print(json.dumps(summary, sort_keys=True, ensure_ascii=False))
    stop = not (summary['all_reproduced'] and summary['all_ranges_defined'] and summary['all_readings_unchanged']
                and summary['M2_outside_strict'] == 0 and summary['M1_must_fail_not_reproduced'])
    return 4 if stop else 0


def selftest(a):
    if os.path.exists(a.selftest):
        print('STOP: output exists'); return 2
    SI = load_si(a.si)
    checks = {}
    h = 1.0
    checks['T1_M3_upper_end_crosses_0'] = not end_reading(-0.5 * h, -1.5 * h, 0.5 * h, 3.0)
    checks['T2_M3_crosses_delta'] = not end_reading(3.0 - 0.5 * h, 3.0 - 1.5 * h, 3.0 + 0.5 * h, 3.0)
    checks['T3_M3_same_side_unchanged'] = end_reading(1.0, 0.2, 2.9, 3.0) and end_reading(-1.0, -2.0, -0.1, 3.0)
    checks['T4_M3_inward_only_detected'] = not end_reading(0.05, -0.01, 0.06, 3.0)
    rng = np.random.default_rng(5)
    cities = list(SI.EXPECTED_CITIES)
    nd = 40
    city = [cities[i % 5] for i in range(nd)]
    days = ['2021.01.%02d_veh-%02d' % (i % 28 + 1, i) for i in range(nd)]
    out_s, out_n, n = 0, 0, 0
    for trial in range(4):
        y = list(rng.normal(0.5, 2.0, nd)); beta = list(np.abs(rng.exponential(0.01, nd)))
        if trial == 3:
            beta[7] = 0.8
        r = band_range(SI, days, city, y, beta)
        e = r['e']
        for lo, hi in perturb(SI, r['rows'], beta, city, r['bundle'], rng, n=8):
            n += 1
            out_s += not (inside(lo, *r['lo_range']) and inside(hi, *r['hi_range']))
            out_n += not (inside(lo, e['ci_low'] - r['b'], e['ci_low'] + r['b']) and inside(hi, e['ci_high'] - r['b'], e['ci_high'] + r['b']))
        if trial == 0:
            checks['T5_q_recomputed_equals_analyze_effect'] = bool(r['q_recomputed'] == e['q'])
            st = {'theta': e['theta_hat'], 'se': e['se'], 'q': e['q'], 'low': e['ci_low'], 'high': e['ci_high'],
                  'sha': e['bootstrap_index_sha256']}
            ok = evaluate(SI, 't', days, city, y, beta, st, 3.0, np.random.default_rng(0))
            y2 = list(y); y2[3] *= (1 + 1e-6)
            bad = evaluate(SI, 't', days, city, y2, beta, st, 3.0, np.random.default_rng(0))
            checks['T6_M1_reproduce_and_must_fail'] = bool(ok['reproduced'] and not bad['reproduced'])
    checks['T7_M2_synthetic_inside_strict'] = bool(out_s == 0 and n == 4 * (2 * 8 + 2 + 4))
    checks['T8_M2_narrowed_has_outside'] = bool(out_n > 0)
    checks['ALL_PASS'] = all(checks.values())
    with open(a.selftest, 'x', encoding='utf-8') as fh:
        fh.write(json.dumps(dict(checks, counts={'perturbations': n, 'outside_strict': out_s, 'outside_narrowed': out_n}),
                            sort_keys=True) + '\n')
    print(json.dumps(dict(checks, counts={'perturbations': n, 'outside_strict': out_s, 'outside_narrowed': out_n}), sort_keys=True))
    return 0 if checks['ALL_PASS'] else 1


def main():
    ap = argparse.ArgumentParser()
    for k in ('--days-output', '--si', '--p7', '--t1b1', '--transfer-bands', '--out', '--selftest'):
        ap.add_argument(k)
    a = ap.parse_args()
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8', 'utf8'):
        sys.stdout.reconfigure(errors='backslashreplace')
    if a.selftest:
        return selftest(a)
    return run(a)


if __name__ == '__main__':
    sys.exit(main())
