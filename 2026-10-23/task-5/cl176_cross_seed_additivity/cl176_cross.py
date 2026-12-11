"""CL176: post-hoc exploratory analysis of registration amendment v1.0, addendum 05 (ee328110...).

Part 1: within-window rank agreement between seeds 20261007 and 20261008 of the additive row effects (swap-out,
alpha) and column effects (swap-in, beta): r_out, r_in, d = r_out - r_in on the common support (L_w >= 2 and all four
vectors non-constant).  Part 2: the additive split of D_dst(a*_src) in the destination seed's own full-table fit, for
2->3, 3->2, 2->2, 3->3: mu, swap-out term alpha_dst(o*), swap-in term beta_dst(i*), interaction residual
e_dst(o*, i*), and the L_w = 1 column D_dst(a*_src); all 2,915 windows, L_w = 0 / abstaining windows 0.

Inputs (read only, SHA-checked, no truth): the CL169 per-action metric stores of both seeds, the two window tables
(CL152, CL167), CL172's per-window B7 table (R2 reconciliation), CL168 table 3 (reconciliation targets).
Reused unchanged: CL172 cl172_analysis.py (60965bf6..., full-table fit `full_fit`, store reader `window_tables`,
average-rank `spearman`), cl152_desc.py (072fa085..., three-level aggregation `agg` = ego_scorer.aggregate and the
nominal band `band`), the registered stat_inference.py (f102a34b...) and city table (8998cbaa...).
Oracle swap a*_s (general rules of part B, as CL168): max gain <= 0 -> abstain; ties -> earliest in ledger order.
CL168 recorded that the ledger swap order equals its tie order (o slot, then i_id UTF-8 order) in every window of both
seeds; this script counts tied maxima and stops if any exists (then the two orders would have to be compared).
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

REGISTERED = {
    'cl172_analysis': '60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f',
    'cl172_sampler': 'e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08',
    'cl152_desc': '072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59',
    'stat_inference': 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df',
    'city_csv': '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df',
    'store_2': 'b229a8cd8ad3cf33bc39eef3a9ed88bee753c98b1adb090323409de367822a65',
    'store_3': '75d2963f483e697546784f0fb4e7f5b0d93caaa5c61625fd6dc9cb00030ecde0',
    'windows_2': 'bb77c1e11aaa24c514e015a7764952a44e0eaa15c2c2b83b33b2f71d7a55c767',
    'windows_3': '31e802aaee06d38600833bd7301904e0680eb16cff7d87a9fff637a99089127d',
    'b7_2': '816586c3a030d076fafc81b6f1d565d48cc9fe8fc6e9a1c74aa81d6c9e1d05cb',
    'b7_3': 'a40228d9cbc3c3b998195882451e7798eb129247e64027e453cfe6fccb0de916',
    'cl168_t3': '44e693ac92d80100ce00f653006ba81f18e67487caf43d5674a6909afd75c897',
}
SEED = {'2': '20261007', '3': '20261008'}
# dispatch reconciliation targets (also read from CL168 table 3 and compared)
TARGET = {'23': 36.88089981754878, '32': 33.17751691969761, '22': 63.99400844873285, '33': 70.34919138811323}
SAME_A_TARGET = 193
TOL = 1e-9
K = 14
DIRS = (('23', '2', '3'), ('32', '3', '2'), ('22', '2', '2'), ('33', '3', '3'))
TERMS = (('mu', 'table mean mu_dst'), ('out', 'swap-out term alpha_dst(o*)'), ('in', 'swap-in term beta_dst(i*)'),
         ('resid', 'interaction residual e_dst(o*, i*)'), ('l1', 'L_w = 1 column D_dst(a*_src)'))
QUANTS = (('min', 0.0), ('Q1', 0.25), ('median', 0.5), ('Q3', 0.75), ('max', 1.0))
STRATA = (('L_w 2-26', 2, 26), ('L_w 27-52', 27, 52), ('L_w >= 53', 53, 10 ** 9))


class Stop(Exception):
    pass


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def check_sha(path, want, label):
    got = sha256_file(path)
    if want is not None and got != want:
        raise Stop('%s SHA %s != %s (%s)' % (label, got, want, path))
    return got


def load_module(path, name, want, label):
    check_sha(path, want, label)
    d = os.path.dirname(os.path.abspath(path))
    if d not in sys.path:
        sys.path.insert(0, d)
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def load_store(path):
    z = np.load(path, allow_pickle=False)
    wids = json.loads(bytes(z['window_ids_json']).decode('utf-8'))
    return wids, {k: z[k] for k in ('offsets', 'top1_ade', 'pw_ade', 'min_ade', 'top1_mode')}


def read_csv(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def is_const(v):
    v = np.asarray(v)
    return bool(np.all(v == v[0]))


def oracle(flat):
    """General rules of part B: max gain <= 0 -> abstain (None); ties -> earliest (ledger order).  Returns (index, ties)."""
    if flat.size == 0 or float(flat.max()) <= 0:
        return None, 0
    hit = np.flatnonzero(flat == flat.max())
    return int(hit[0]), int(len(hit))


# ------------------------------------------------------------------------------------------------ per window
def window_pair(A, k, w2, w3, st2, st3, b7):
    wid = w2['window_id']
    for f in ('vehicle_day', 'recording_id', 'L_w', 'n_occ'):
        if w2[f] != w3[f]:
            raise Stop('%s: window table %s differs between seeds' % (wid, f))
    L = int(w2['L_w'])
    D = {}
    for s, w, st in (('2', w2, st2), ('3', w3, st3)):
        Dm, _, _, _ = A.window_tables(st, k, w)
        D[s] = Dm['top1']
    row = {'window_id': wid, 'vehicle_day': w2['vehicle_day'], 'recording_id': w2['recording_id'], 'L_w': L}
    chk = {'dH': 0.0, 'dR2': 0.0, 'ties': 0, 'identity': 0.0, 'r_means_differ': 0, 'near_const': 0}
    a, fit = {}, {}
    for s, w in (('2', w2), ('3', w3)):
        flat = D[s].ravel()
        H = max(0.0, float(flat.max())) if L else 0.0
        chk['dH'] = max(chk['dH'], abs(H - float(w['H_top1'])) if math.isfinite(H) else math.inf)
        row['H_' + s] = H
        a[s], t = oracle(flat) if L else (None, 0)
        if t > 1:
            chk['ties'] += 1
        row['a_' + s] = a[s]
        if L >= 2:
            fit[s] = A.full_fit(D[s])
            row['R2_' + s] = fit[s]['R2']
            want = b7[s].get(wid)
            if want is None:
                raise Stop('%s: no CL172 B7 row for seed %s' % (wid, s))
            if (fit[s]['R2'] is None) != (want == 'NA'):
                chk['dR2'] = math.inf
            elif fit[s]['R2'] is not None:
                chk['dR2'] = max(chk['dR2'], abs(fit[s]['R2'] - float(want)))
        else:
            row['R2_' + s] = None
    row['same_a'] = int(L >= 1 and a['2'] is not None and a['2'] == a['3'])
    row['both_abstain'] = int(L >= 1 and a['2'] is None and a['3'] is None)
    # ---------------- part 1
    for kk in ('const_alpha_2', 'const_alpha_3', 'const_beta_2', 'const_beta_3', 'common_support', 'r_out', 'r_in', 'd',
               'r_out_means', 'r_in_means'):
        row[kk] = None
    if L >= 2:
        cs = {}
        for s in ('2', '3'):
            cs['alpha_' + s] = is_const(fit[s]['alpha'])
            cs['beta_' + s] = is_const(fit[s]['beta'])
            row['const_alpha_' + s], row['const_beta_' + s] = int(cs['alpha_' + s]), int(cs['beta_' + s])
        row['common_support'] = int(not any(cs.values()))
        if row['common_support']:
            row['r_out'] = A.spearman(fit['2']['alpha'], fit['3']['alpha'])
            row['r_in'] = A.spearman(fit['2']['beta'], fit['3']['beta'])
            if row['r_out'] is None or row['r_in'] is None:
                raise Stop('%s: Spearman NA on the common support' % wid)
            row['d'] = row['r_out'] - row['r_in']
            # census A1: ranking alpha-hat (row mean - mu) vs the raw row/column means (float shift can tie values)
            ro_m = A.spearman(fit['2']['rowmean'], fit['3']['rowmean'])
            ri_m = A.spearman(fit['2']['colmean'], fit['3']['colmean'])
            row['r_out_means'], row['r_in_means'] = ro_m, ri_m
            if ro_m != row['r_out'] or ri_m != row['r_in']:
                chk['r_means_differ'] += 1
        # census A2: vectors that are not exactly constant but have a range below 1e-9 mm
        for s in ('2', '3'):
            for v in (fit[s]['alpha'], fit[s]['beta']):
                rg = float(np.max(v) - np.min(v))
                if 0.0 < rg < 1e-9:
                    chk['near_const'] += 1
    # ---------------- part 2
    for dn, src, dst in DIRS:
        terms = {t: 0.0 for t, _ in TERMS}
        total = 0.0
        j = a[src]
        if L >= 1 and j is not None:
            o, i = divmod(j, L)
            total = float(D[dst][o, i])
            if L == 1:
                terms['l1'] = total
            else:
                f = fit[dst]
                terms['mu'] = f['mu']
                terms['out'] = float(f['alpha'][o])
                terms['in'] = float(f['beta'][i])
                terms['resid'] = float(D[dst][o, i] - f['Dhat'][o, i])
                ident = abs(terms['mu'] + terms['out'] + terms['in'] + terms['resid'] - total)
                chk['identity'] = max(chk['identity'], ident)
        for t, _ in TERMS:
            row['%s_%s' % (t, dn)] = terms[t]
        row['total_' + dn] = total
    return row, chk


def process(A, st2, st3, wt2, wt3, b7, log=None):
    if [r['window_id'] for r in wt2] != [r['window_id'] for r in wt3]:
        raise Stop('window tables list different window ids')
    rows = []
    chk = {'max_abs_dH_vs_window_table_mm': 0.0, 'max_abs_dR2_vs_cl172': 0.0, 'windows_tied_max': 0,
           'max_abs_split_identity_mm': 0.0, 'windows_r_differs_alpha_vs_rowmeans': 0, 'near_constant_vectors': 0}
    for k in range(len(wt2)):
        r, c = window_pair(A, k, wt2[k], wt3[k], st2, st3, b7)
        chk['max_abs_dH_vs_window_table_mm'] = max(chk['max_abs_dH_vs_window_table_mm'], c['dH'])
        chk['max_abs_dR2_vs_cl172'] = max(chk['max_abs_dR2_vs_cl172'], c['dR2'])
        chk['windows_tied_max'] += c['ties']
        chk['max_abs_split_identity_mm'] = max(chk['max_abs_split_identity_mm'], c['identity'])
        chk['windows_r_differs_alpha_vs_rowmeans'] += c['r_means_differ']
        chk['near_constant_vectors'] += c['near_const']
        rows.append(r)
        if log and (k + 1) % 500 == 0:
            log('[cl176] %d windows' % (k + 1))
    return rows, chk


# ------------------------------------------------------------------------------------------------ tables
COLUMNS = ['table', 'item', 'direction', 'stratum', 'stat', 'value', 'band_low', 'band_high', 'band_status', 'band_se',
           'band_q', 'n_windows', 'n_recordings', 'n_days', 'note']


class Builder:
    def __init__(self, rows, D152, ES, SI, city):
        self.rows, self.D, self.ES, self.SI, self.city = rows, D152, ES, SI, city
        self.out, self.bands = [], {}

    def put(self, table, item, stat, value, direction='', stratum='all', nw='', nr='', nd='', note='', band=None):
        rec = {'table': table, 'item': item, 'direction': direction, 'stratum': stratum, 'stat': stat, 'value': value,
               'band_low': None, 'band_high': None, 'band_status': 'point only', 'band_se': None, 'band_q': None,
               'n_windows': nw, 'n_recordings': nr, 'n_days': nd, 'note': note}
        if band is not None:
            rec['band_se'], rec['band_q'] = band['se'], band['q']
            if band['usable']:
                rec['band_low'], rec['band_high'] = band['ci_low'], band['ci_high']
                rec['band_status'] = 'nominal 98.75%% (stat_inference f102a34b, quantile %.4f, B=1)' % band['interval_quantile']
            else:
                rec['band_status'] = 'not reported: ' + '; '.join(band['reasons'])
        self.out.append(rec)

    def mean(self, table, item, field, sel, direction='', stratum='all', with_band=True, note=''):
        valid = [r for r in sel if r[field] is not None]
        a = self.D.agg(self.ES, valid, field)
        b = None
        if with_band and a is not None and self.SI is not None:
            b = self.D.band(self.SI, a, self.city)
            self.bands['%s|%s|%s|%s' % (table, item, direction, stratum)] = b
        self.put(table, item, 'day-equal mean', a['total'] if a else None, direction, stratum,
                 a['n_windows'] if a else 0, a['n_recordings'] if a else 0, a['n_days'] if a else 0, note, b)
        return a

    def dist(self, table, item, field, sel, direction='', stratum='all'):
        vals = np.array([r[field] for r in sel if r[field] is not None], dtype=np.float64)
        nd = len({r['vehicle_day'] for r in sel if r[field] is not None})
        nr = len({(r['vehicle_day'], r['recording_id']) for r in sel if r[field] is not None})
        for name, q in QUANTS:
            self.put(table, item, name, float(np.quantile(vals, q)) if len(vals) else None, direction, stratum,
                     len(vals), nr, nd, 'window distribution, numpy.quantile linear (type 7), window-equal')


def build(rows, D152, ES, SI, city):
    B = Builder(rows, D152, ES, SI, city)
    sup = [r for r in rows if r['L_w'] >= 2]
    cs = [r for r in sup if r['common_support']]
    ex = [r for r in sup if not r['common_support']]
    days = lambda rr: len({r['vehicle_day'] for r in rr})                         # noqa: E731
    recs = lambda rr: len({(r['vehicle_day'], r['recording_id']) for r in rr})    # noqa: E731
    B.put(1, 'windows with L_w >= 2', 'count', len(sup), nw=len(sup), nr=recs(sup), nd=days(sup))
    B.put(1, 'common support (all four vectors non-constant)', 'count', len(cs), nw=len(cs), nr=recs(cs), nd=days(cs))
    B.put(1, 'excluded windows (some vector constant; counted, not 0)', 'count', len(ex), nw=len(ex), nr=recs(ex), nd=days(ex))
    for kk, lab in (('const_alpha_2', 'alpha seed 2 constant'), ('const_alpha_3', 'alpha seed 3 constant'),
                    ('const_beta_2', 'beta seed 2 constant'), ('const_beta_3', 'beta seed 3 constant')):
        rr = [r for r in sup if r[kk]]
        B.put(1, 'excluded by reason (a window can have several): ' + lab, 'count', len(rr), nw=len(rr), nr=recs(rr), nd=days(rr))
    for f, lab in (('r_out', 'r_out = Spearman(alpha_2, alpha_3) over the 14 slots'),
                   ('r_in', 'r_in = Spearman(beta_2, beta_3) over the L_w candidates'), ('d', 'd = r_out - r_in')):
        B.mean(1, lab, f, cs)
        B.dist(1, lab, f, cs)
        for sname, lo, hi in STRATA:
            rr = [r for r in cs if lo <= r['L_w'] <= hi]
            B.mean(1, lab, f, rr, stratum=sname, with_band=False)
    l2 = [r for r in cs if r['L_w'] == 2]
    B.put(1, 'common-support windows with L_w = 2 (r_in can only be +1 or -1)', 'count', len(l2), nw=len(l2), nr=recs(l2), nd=days(l2))
    # part 2
    for dn, src, dst in DIRS:
        lab = '%s -> %s' % (SEED[src], SEED[dst])
        means = []
        for t, tname in TERMS:
            a = B.mean(2, tname, '%s_%s' % (t, dn), rows, direction=lab,
                       note='all 2,915 windows; 0 when L_w = 0 or a*_src abstains; split only on L_w >= 2')
            means.append(a['total'])
        s5 = math.fsum(means)
        B.put(2, 'sum of the five day-equal means', 'value', s5, direction=lab, nw=len(rows))
        a = B.mean(2, 'day-equal mean of D_dst(a*_src) (per-window total)', 'total_' + dn, rows, direction=lab, with_band=False)
        B.put(2, 'windows where a*_src is not abstain, L_w >= 2 (split)', 'count',
              sum(1 for r in rows if r['L_w'] >= 2 and r['a_' + src] is not None), direction=lab)
        B.put(2, 'windows where a*_src is not abstain, L_w = 1 (fifth term)', 'count',
              sum(1 for r in rows if r['L_w'] == 1 and r['a_' + src] is not None), direction=lab)
    rep = [r for r in rows if r['L_w'] >= 1]
    B.put(3, 'replaceable windows whose oracle swaps are the same action (both non-abstain)', 'count',
          sum(r['same_a'] for r in rep), nw=len(rep))
    B.put(3, 'replaceable windows where both seeds abstain', 'count', sum(r['both_abstain'] for r in rep), nw=len(rep))
    return B


def reconcile(rows, B, chk, t3_targets, targets=TARGET, same_target=SAME_A_TARGET):
    out = {}
    for dn, src, dst in DIRS:
        lab = '%s -> %s' % (SEED[src], SEED[dst])
        s5 = [r for r in B.out if r['table'] == 2 and r['item'] == 'sum of the five day-equal means' and r['direction'] == lab][0]['value']
        out['five_term_sum_' + dn] = {'script': s5, 'target_dispatch': targets[dn], 'target_cl168_file': t3_targets.get(dn),
                                      'abs_diff': abs(s5 - targets[dn]),
                                      'abs_diff_file': abs(s5 - t3_targets[dn]) if t3_targets.get(dn) is not None else None}
    same = sum(r['same_a'] for r in rows if r['L_w'] >= 1)
    out['same_oracle_windows'] = {'script': same, 'target': same_target}
    out['H_top1_per_window_max_abs_diff_mm'] = chk['max_abs_dH_vs_window_table_mm']
    out['R2_per_window_max_abs_diff_vs_cl172'] = chk['max_abs_dR2_vs_cl172']
    out['split_identity_max_abs_mm'] = chk['max_abs_split_identity_mm']
    ok = all(v['abs_diff'] <= TOL and (v['abs_diff_file'] is None or v['abs_diff_file'] <= TOL)
             for k, v in out.items() if k.startswith('five_term_sum_'))
    ok = ok and same == same_target and chk['max_abs_dH_vs_window_table_mm'] <= TOL and \
        chk['max_abs_dR2_vs_cl172'] <= TOL and chk['max_abs_split_identity_mm'] <= TOL and chk['windows_tied_max'] == 0
    out['ok'] = bool(ok)
    return out


def read_t3(path):
    """CL168 table 3: transfer means (2->3, 3->2) and destination H-bar (self targets)."""
    t = {}
    for r in read_csv(path):
        if r['stat'] != 'day-equal mean':
            continue
        key = {'20261007 -> 20261008': '23', '20261008 -> 20261007': '32'}.get(r['direction'])
        if key is None:
            continue
        if r['item'].startswith('oracle-action transfer'):
            t[key] = float(r['value'])
        elif r['item'] == 'H-bar of the destination seed':
            t[{'23': '33', '32': '22'}[key]] = float(r['value'])
    return t


def read_b7(path):
    return {r['window_id']: r['R2'] for r in read_csv(path) if r['metric'] == 'top1'}


def fmt(v):
    if v is None:
        return 'NA'
    if isinstance(v, bool):
        return str(int(v))
    if isinstance(v, (float, np.floating)):
        return repr(float(v))
    if isinstance(v, (int, np.integer)):
        return str(int(v))
    return str(v)


def write_csv(path, rows, cols):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(cols)
        for r in rows:
            w.writerow([fmt(r.get(c)) for c in cols])


WINDOW_COLUMNS = (['window_id', 'vehicle_day', 'recording_id', 'L_w', 'H_2', 'H_3', 'a_2', 'a_3', 'same_a', 'both_abstain',
                   'R2_2', 'R2_3', 'const_alpha_2', 'const_alpha_3', 'const_beta_2', 'const_beta_3', 'common_support',
                   'r_out', 'r_in', 'd', 'r_out_means', 'r_in_means'] + ['%s_%s' % (t, dn) for dn, _, _ in DIRS for t in [x for x, _ in TERMS] + ['total']])


def run(args, registered=REGISTERED, log=None, targets=TARGET, same_target=SAME_A_TARGET):
    shas = {}
    A = load_module(args.cl172_analysis, 'cl172_analysis', registered['cl172_analysis'], 'cl172_analysis.py')
    shas['cl172_sampler'] = check_sha(A.SM.__file__, registered['cl172_sampler'], 'cl172_sampler.py')
    D152 = load_module(args.cl152, 'cl152_desc_072fa085', registered['cl152_desc'], 'cl152_desc.py')
    SI, city = None, None
    if args.stat_inference:
        SI = D152.load_stat_inference(args.stat_inference, registered['stat_inference'])
    if args.city_csv:
        city = D152.load_city_map(args.city_csv, registered['city_csv'])
    if args.city_json:                                   # synthetic tests only
        city = json.load(open(args.city_json, encoding='utf-8'))
    from cl131 import scoring as SC
    ES = SC.load_ego_scorer(args.scorer_dir)
    for key, path in (('store_2', args.store_2), ('store_3', args.store_3), ('windows_2', args.windows_2),
                      ('windows_3', args.windows_3), ('b7_2', args.b7_2), ('b7_3', args.b7_3), ('cl168_t3', args.cl168_t3)):
        shas[key] = check_sha(path, registered[key], key)
    wid2, st2 = load_store(args.store_2)
    wid3, st3 = load_store(args.store_3)
    wt2, wt3 = read_csv(args.windows_2), read_csv(args.windows_3)
    if wid2 != wid3 or wid2 != [r['window_id'] for r in wt2]:
        raise Stop('store / window table window ids differ')
    b7 = {'2': read_b7(args.b7_2), '3': read_b7(args.b7_3)}
    rows, chk = process(A, st2, st3, wt2, wt3, b7, log=log)
    if city is not None:
        for r in rows:
            city[r['vehicle_day']]
    B = build(rows, D152, ES, SI, city)
    rec = reconcile(rows, B, chk, read_t3(args.cl168_t3), targets, same_target)
    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, 'RUN_CHECKS.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump({'checks': chk, 'reconcile': rec, 'input_sha256': shas, 'truth_read': False,
                   'numpy_version': np.__version__}, f, indent=1, sort_keys=True)
    if not rec['ok']:
        return 3, rows, B, rec
    write_csv(os.path.join(args.out, 'PER_WINDOW_CL176.csv'), rows, WINDOW_COLUMNS)
    write_csv(os.path.join(args.out, 'T1_effect_agreement.csv'), [r for r in B.out if r['table'] == 1], COLUMNS)
    write_csv(os.path.join(args.out, 'T2_transfer_split.csv'), [r for r in B.out if r['table'] == 2], COLUMNS)
    write_csv(os.path.join(args.out, 'T3_checks.csv'), [r for r in B.out if r['table'] == 3], COLUMNS)
    with open(os.path.join(args.out, 'BANDS.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(B.bands, f, indent=1, sort_keys=True, ensure_ascii=False)
    return 0, rows, B, rec


def parser():
    ap = argparse.ArgumentParser(description='CL176 cross-seed additivity (addendum 05)')
    for k in ('cl172-analysis', 'cl152', 'scorer-dir', 'store-2', 'store-3', 'windows-2', 'windows-3', 'b7-2', 'b7-3',
              'cl168-t3', 'out'):
        ap.add_argument('--' + k, required=True)
    ap.add_argument('--stat-inference')
    ap.add_argument('--city-csv')
    ap.add_argument('--city-json')
    return ap


def main(argv=None, registered=REGISTERED, targets=TARGET, same_target=SAME_A_TARGET):
    a = parser().parse_args(argv)
    try:
        rc, _, _, rec = run(a, registered, log=lambda s: print(s, file=sys.stderr), targets=targets, same_target=same_target)
    except Stop as e:
        print('[cl176] STOP: %s' % e, file=sys.stderr)
        return 4
    print('[cl176] reconcile ok=%s' % rec['ok'], file=sys.stderr)
    return rc


if __name__ == '__main__':
    sys.exit(main())
