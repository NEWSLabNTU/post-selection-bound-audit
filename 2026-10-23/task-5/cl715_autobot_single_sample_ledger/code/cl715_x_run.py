"""CL715 supplement 01, cross-seed part (plan addendum 03; ruling CL742 section 3 item 1): K3 three-system bounds and the K4 best-action
migration bound, from the three seeds' K outputs. Label-free inputs plus the stored label-derived results the K runs already read.

Reads only (all through explicit paths given on the command line):
  per seed: this task's K dir (K_SUMMARY.json, per_window.npz, e_mm.npy, e_index.jsonl) and B_COMPARE.json; the seed's stored
            scoring actions.csv (D_mm per action) and windows.csv (best_swap); report_P7.json (stored three-system points and bands).
Calls no scoring function and opens no truth or label file.

Checks before any bound is used (stop on failure, exit 4):
  BIND-X  per seed: window order of per_window.npz = e_index.jsonl; actions.csv rows follow it; from actions.csv D_mm the per-window
          H = max(0, max swap D) and R_swap mean equal per_window.npz v_H and v_U_R_swap exactly; windows.csv best_swap = best_index;
          e at S0 = per_window e_s0 exactly (the stored scores and e are the ones the K run used).
  ID-X    across seeds: same windows in the same order, same action count, same a_type and o_slot sequence per window.
  REPRO3  per three-system reading: the stored P7 mean_of_systems value equals the mean of the three stored per_system values (1e-9
          relative); for theta1-4 the top-level P7 theta value equals that mean_of_systems value (1e-12 relative) and their bands agree.
K3 three-system (reading rule section 3 item 3; cl715_cert docstring): b3 = mean of the three per-system b (equal weights). Stored
  point and band: P7 mean_of_systems (U of R_swap, H_cv, G_direct, P_del) and the top-level P7 theta (theta1-4). H has no stored
  three-system band in the files read: its point is the mean of the three per-system points, band None.
K4 migration (reading rule section 3 item 4), per ordered pair src -> dst, per window, with a* = src's stored best swap when its best
  gain > 0, else abstain (value 0; "zero extension"):
    value v_w = D_dst(a*) (0 when a* abstains or the window has no swaps);
    rule bound (src best certified): e_dst(S0) + e_dst(a*)  (0 when a* abstains or no swaps: v is 0 under both packings);
    own addition, src best not certified (the rule states no bound there): the largest change over the actions src could pick under
    the other packing: swaps c with D_src(a*) - D_src(c) <= e_src(a*) + e_src(c) give |D_dst(c) - D_dst(a*)| + e_dst(S0) + e_dst(c);
    abstain, possible when D_src(a*) <= e_src(S0) + e_src(a*), gives |D_dst(a*)|. For a best-abstain window that is not certified:
    swaps c with D_src(c) >= -(e_src(S0) + e_src(c)) give |D_dst(c)| + e_dst(S0) + e_dst(c).
  The reading's bound is agg3 (window -> recording -> vehicle-day) of the per-window bound; reported split into the rule part
  (certified windows) and the own-addition part (uncertified windows); agg3 is linear, so b_full = rule part + own part.
Also reported: each seed's two-level line inputs from B_COMPARE (Top-1 changes, six-mode max); pairs that involve a seed whose line
  did not pass are flagged; the overlap of the uncertified windows across seeds.
usage: python -B cl715_x_run.py --seeds S1,S2,S3 --k-dirs D1,D2,D3 --b-compare F1,F2,F3 --actions A1,A2,A3 --windows W1,W2,W3
                                --p7 JSON --out NEW.json
       python -B cl715_x_run.py --selftest NEW.json
"""
import argparse
import csv
import json
import os
import sys
import time

import numpy as np

import cl715_cert as C
import cl715_lib as X

MOS = {'U_R_swap': ('R_swap', '1_U'), 'U_H_cv': ('H_cv', '1_U'), 'U_G_direct': ('G_direct', '1_U'), 'U_P_del': ('P_del', '1_U'),
       'theta1': ('P_del', '4_theta1'), 'theta2': ('P_del', '4_theta2'), 'theta3': ('G_direct', '4_F_excess'),
       'theta4': ('G_direct', '4_F')}
READINGS = ('H',) + tuple(MOS)


class Stop(Exception):
    pass


def rel_ok(a, b, tol):
    return abs(float(a) - float(b)) <= tol * max(1.0, abs(float(b)))


def window_transfer(a_type, Ds, Dd, es, ed, kind, cert, best):
    """One window, src -> dst. Returns (v, rule_bound, own_bound, abstain_possible)."""
    a_type = np.asarray(a_type)
    s0 = int(np.flatnonzero(a_type == 0)[0])
    sw = np.flatnonzero(a_type == 2)
    e0s, e0d = float(es[s0]), float(ed[s0])
    if kind == 'no_swaps':
        return 0.0, 0.0, 0.0, False
    if kind == 'best_swap':
        b = int(best)
        v = float(Dd[b])
        if cert:
            return v, e0d + float(ed[b]), 0.0, False
        cand = sw[(float(Ds[b]) - Ds[sw]) <= (float(es[b]) + es[sw])]
        if b not in set(int(c) for c in cand):
            cand = np.append(cand, b)
        own = float(np.max(np.abs(Dd[cand] - Dd[b]) + e0d + ed[cand]))
        abst = bool(float(Ds[b]) <= e0s + float(es[b]))
        if abst:
            own = max(own, abs(float(Dd[b])))
        return v, 0.0, own, abst
    if kind == 'best_abstain':
        if cert:
            return 0.0, 0.0, 0.0, False
        cand = sw[~(Ds[sw] < -(e0s + es[sw]))]
        own = float(np.max(np.abs(Dd[cand]) + e0d + ed[cand])) if cand.size else 0.0
        return 0.0, 0.0, own, False
    raise ValueError('unknown kind %r' % kind)


def load_seed(kdir, actions_csv, windows_csv):
    idx = X.read_jsonl(os.path.join(kdir, 'e_index.jsonl'))
    e = np.load(os.path.join(kdir, 'e_mm.npy'))
    pw = np.load(os.path.join(kdir, 'per_window.npz'), allow_pickle=False)
    pw = {k: pw[k] for k in pw.files}
    summ = json.load(open(os.path.join(kdir, 'K_SUMMARY.json'), encoding='utf-8'))
    wids = [r['window_id'] for r in idx]
    n_tot = int(sum(int(r['n']) for r in idx))
    if e.size != n_tot:
        raise Stop('e_mm.npy size %d != e_index total %d' % (e.size, n_tot))
    if list(pw['window_id']) != wids:
        raise Stop('per_window.npz window order differs from e_index.jsonl')
    D = np.empty(n_tot)
    at = np.empty(n_tot, dtype=np.int8)
    osl = np.empty(n_tot, dtype=np.int32)
    with open(actions_csv, encoding='utf-8', newline='') as fh:
        rd = csv.DictReader(fh)
        for r in idx:
            off, n, wid = int(r['offset']), int(r['n']), r['window_id']
            for j in range(off, off + n):
                row = next(rd, None)
                if row is None or row['window_id'] != wid:
                    raise Stop('actions.csv does not follow the K run window order at %s' % wid)
                D[j] = float(row['D_mm']); at[j] = int(row['a_type']); osl[j] = int(row['o_slot'])
        if next(rd, None) is not None:
            raise Stop('actions.csv has rows beyond the K run windows')
    wins = {r['window_id']: r for r in csv.DictReader(open(windows_csv, encoding='utf-8', newline=''))}
    bad = 0
    for w, r in enumerate(idx):
        off, n = int(r['offset']), int(r['n'])
        sl = slice(off, off + n)
        sw = at[sl] == 2
        Dsw = D[sl][sw]
        H = max(0.0, float(Dsw.max())) if Dsw.size else 0.0
        U = float(Dsw.mean()) if Dsw.size else 0.0
        s0 = int(np.flatnonzero(at[sl] == 0)[0])
        if (H != float(pw['v_H'][w]) or U != float(pw['v_U_R_swap'][w]) or int(wins[r['window_id']]['best_swap']) != int(pw['best_index'][w])
                or float(e[off + s0]) != float(pw['e_s0'][w])):
            bad += 1
    return {'idx': idx, 'e': e, 'pw': pw, 'summ': summ, 'D': D, 'at': at, 'osl': osl, 'bindx_bad_windows': bad}


def identity_equal(a, b):
    """ID-X: same windows, order, counts, a_type and o_slot sequences."""
    if [r['window_id'] for r in a['idx']] != [r['window_id'] for r in b['idx']]:
        return False
    if [int(r['n']) for r in a['idx']] != [int(r['n']) for r in b['idx']]:
        return False
    return bool(np.array_equal(a['at'], b['at']) and np.array_equal(a['osl'], b['osl']))


def pair_transfer(src, dst):
    pw = src['pw']
    rec, day = list(pw['recording']), list(pw['day'])
    v, rule, own = [], [], []
    n_unc, n_abst = 0, 0
    kinds = {}
    for w, r in enumerate(src['idx']):
        off, n = int(r['offset']), int(r['n'])
        sl = slice(off, off + n)
        kind, cert, best = str(pw['cert_kind'][w]), bool(pw['cert'][w]), int(pw['best_index'][w])
        kinds[kind] = kinds.get(kind, 0) + 1
        vw, rw, ow, ab = window_transfer(src['at'][sl], src['D'][sl], dst['D'][sl], src['e'][sl], dst['e'][sl], kind, cert, best)
        v.append(vw); rule.append(rw); own.append(ow)
        if kind != 'no_swaps' and not cert:
            n_unc += 1
            n_abst += int(ab)
    rule_part, own_part = C.agg3(rule, rec, day), C.agg3(own, rec, day)
    full = np.array(rule) + np.array(own)
    return {'v_agg3': C.agg3(v, rec, day), 'b_rule_part': rule_part, 'b_own_part': own_part, 'b_full': C.agg3(full, rec, day),
            'windows': len(v), 'src_kinds': kinds, 'src_uncertified': n_unc, 'src_uncertified_abstain_possible': n_abst,
            'own_bound_max_window': float(np.max(own)) if own else 0.0, 'per_window_full_bound': C.quantiles(full)}


def two_level(bc):
    t = bc['totals']
    top1 = int(t['top1_different'])
    xy_mm = float(t['max_abs_xy30_all_modes']) * 1000.0
    return {'top1_different': top1, 'max_abs_xy30_all_modes_mm': xy_mm, 'max_top1_mean_dist_mm': float(t['max_top1_mean_dist_mm']),
            'line_passed': bool(top1 == 0 and xy_mm <= 1.0), 'investigate_level_gt_0p1mm': bool(xy_mm > 0.1)}


def three_system(p7, seeds, summ):
    delta = float(p7['delta_mm'])
    out, ok = {}, True
    for r in READINGS:
        bs = [float(summ[s]['K3'][r]['b']) for s in seeds]
        b3 = float(np.mean(bs))
        if r == 'H':
            pts = [float(summ[s]['K3'][r]['point']) for s in seeds]
            row = {'source': 'mean of the three per-system points (no stored three-system band in the files read)',
                   'repro3_ok': None}
            chk = C.reading_check(float(np.mean(pts)), None, None, b3, delta)
        else:
            pol, key = MOS[r]
            mos = p7['policies'][pol]['mean_of_systems'][key]
            per = [float(p7['policies'][pol]['per_system'][s][key]['value']) for s in seeds]
            repro = rel_ok(mos['value'], np.mean(per), 1e-9)
            row = {'source': 'P7 policies.%s.mean_of_systems.%s' % (pol, key), 'mos_value': mos['value'],
                   'mean_of_per_system': float(np.mean(per)), 'repro3_ok': repro}
            point, low, high = mos['value'], mos['band']['low'], mos['band']['high']
            if r.startswith('theta'):
                th = p7['theta'][r]
                same = (rel_ok(th['value'], mos['value'], 1e-12) and th['band']['low'] == mos['band']['low']
                        and th['band']['high'] == mos['band']['high'])
                row['theta_top_level_equals_mos'] = bool(same)
                row['source'] = 'P7 theta.%s (checked equal to policies.%s.mean_of_systems.%s)' % (r, pol, key)
                repro = repro and same
                point, low, high = th['value'], th['band']['low'], th['band']['high']
                row['repro3_ok'] = repro
            ok = ok and repro
            chk = C.reading_check(float(point), float(low), float(high), b3, delta)
        row.update({'b_per_seed': dict(zip(seeds, bs)), 'b3': b3, 'check': chk})
        out[r] = row
    return out, ok, delta


def run(a):
    if os.path.exists(a.out):
        print('STOP: output exists'); return 2
    t0 = time.time()
    seeds = a.seeds.split(',')
    kd, bcf, act, win = (x.split(',') for x in (a.k_dirs, a.b_compare, a.actions, a.windows))
    if not (len(seeds) == len(kd) == len(bcf) == len(act) == len(win) == 3):
        print('STOP: need three seeds and three of each input'); return 3
    try:
        data = {s: load_seed(kd[i], act[i], win[i]) for i, s in enumerate(seeds)}
    except Stop as exc:
        print('STOP:', exc); return 4
    bindx = {s: data[s]['bindx_bad_windows'] for s in seeds}
    idx_ok = {'%s=%s' % (seeds[0], s): identity_equal(data[seeds[0]], data[s]) for s in seeds[1:]}
    p7 = json.load(open(a.p7, encoding='utf-8'))
    summ = {s: data[s]['summ'] for s in seeds}
    k3, repro3_ok, delta = three_system(p7, seeds, summ)
    res = {'seeds': seeds, 'delta_mm': delta, 'BIND_X_bad_windows': bindx, 'ID_X': idx_ok, 'REPRO3_all_ok': repro3_ok}
    if any(bindx.values()) or not all(idx_ok.values()) or not repro3_ok:
        res['K3_three_system'] = k3
        X.write_new(a.out, X.canonical(res) + '\n')
        print('STOP: BIND-X, ID-X or REPRO3 failed', X.canonical(res)); return 4
    lines = {s: two_level(json.load(open(bcf[i], encoding='utf-8'))) for i, s in enumerate(seeds)}
    res['two_level_line'] = lines
    res['K3_three_system'] = k3
    res['K3_per_system'] = {s: summ[s]['K3'] for s in seeds}
    res['K2_per_seed'] = {s: summ[s]['K2'] for s in seeds}
    res['K4_pairs_per_seed'] = {s: summ[s]['K4'] for s in seeds}
    res['K1_top1_index_different'] = {s: summ[s]['K1']['top1_index_different'] for s in seeds}
    pairs = {}
    for s in seeds:
        for t in seeds:
            if s != t:
                pr = pair_transfer(data[s], data[t])
                pr['involves_seed_line_not_passed'] = bool(not lines[s]['line_passed'] or not lines[t]['line_passed'])
                pairs['%s -> %s' % (s, t)] = pr
    res['K4_migration'] = pairs
    unc = {}
    for s in seeds:
        pw = data[s]['pw']
        unc[s] = set(str(w) for w, c, k in zip(pw['window_id'], pw['cert'], pw['cert_kind']) if (not c) and str(k) != 'no_swaps')
    ov = {'per_seed': {s: len(unc[s]) for s in seeds}, 'all_three': len(unc[seeds[0]] & unc[seeds[1]] & unc[seeds[2]]),
          'union': len(unc[seeds[0]] | unc[seeds[1]] | unc[seeds[2]])}
    for i in range(3):
        for j in range(i + 1, 3):
            ov['%s&%s' % (seeds[i], seeds[j])] = len(unc[seeds[i]] & unc[seeds[j]])
    res['uncertified_overlap'] = ov
    res['inputs'] = {'k_dirs': kd, 'b_compare': bcf, 'actions': act, 'windows': win, 'p7': a.p7}
    res['wall_s'] = round(time.time() - t0, 1)
    X.write_new(a.out, X.canonical(res) + '\n')
    print(X.canonical({k: res[k] for k in ('seeds', 'BIND_X_bad_windows', 'ID_X', 'REPRO3_all_ok', 'uncertified_overlap', 'wall_s')}))
    return 0


def selftest(out):
    if os.path.exists(out):
        print('STOP: output exists'); return 2
    checks = {}
    # window B: certified best swap. a_type: S0, D, R, R, R.
    at = np.array([0, 1, 2, 2, 2])
    Ds = np.array([0.0, 1.0, 5.0, 1.0, -2.0]); es = np.full(5, 0.1)
    Dd = np.array([0.0, 0.5, 3.0, 4.0, -1.0]); ed = np.array([0.05, 0.1, 0.2, 0.3, 0.1])
    c = C.certificate(Ds[2:], es[2:], 0, es[0])
    vB = window_transfer(at, Ds, Dd, es, ed, c['kind'], c['certified'], 2)
    checks['T1_certified_rule_bound'] = bool(c['kind'] == 'best_swap' and c['certified'] and abs(vB[0] - 3.0) < 1e-12
                                             and abs(vB[1] - 0.25) < 1e-12 and vB[2] == 0.0)
    # window C: uncertified (competitor within bound, abstain possible): S0 e 1.0; swaps D 1.0, 0.95, -3.0, e 0.1 each.
    at3 = np.array([0, 2, 2, 2])
    Ds3 = np.array([0.0, 1.0, 0.95, -3.0]); es3 = np.array([1.0, 0.1, 0.1, 0.1])
    Dd3 = np.array([0.0, 2.0, -1.0, 0.0]); ed3 = np.array([0.3, 0.2, 0.4, 0.1])
    c3 = C.certificate(Ds3[1:], es3[1:], 0, es3[0])
    vC = window_transfer(at3, Ds3, Dd3, es3, ed3, c3['kind'], c3['certified'], 1)
    checks['T2_uncertified_own_bound'] = bool(c3['kind'] == 'best_swap' and not c3['certified'] and abs(vC[0] - 2.0) < 1e-12
                                              and vC[1] == 0.0 and abs(vC[2] - 3.7) < 1e-12 and vC[3])
    # same window with the abstain impossible (S0 e small): own bound from the competitor only.
    es3b = es3.copy(); es3b[0] = 0.1
    vC2 = window_transfer(at3, Ds3, Dd3, es3b, ed3, 'best_swap', False, 1)
    checks['T3_competitor_only'] = bool(abs(vC2[2] - 3.7) < 1e-12 and not vC2[3])
    # abstain the only alternative: competitor separated, abstain possible -> own = |D_dst(a*)| = 2.0 vs a* own term 0.5.
    Ds4 = np.array([0.0, 1.0, -5.0]); es4 = np.array([1.0, 0.1, 0.1]); at4 = np.array([0, 2, 2])
    Dd4 = np.array([0.0, 2.0, 0.0]); ed4 = np.array([0.3, 0.2, 0.1])
    vD = window_transfer(at4, Ds4, Dd4, es4, ed4, 'best_swap', False, 1)
    checks['T4_abstain_term'] = bool(abs(vD[2] - 2.0) < 1e-12 and vD[3])
    # best-abstain uncertified: swaps D -0.05 (can turn positive), -2.0 (cannot); dst D 1.5, 9.0.
    Ds5 = np.array([0.0, -0.05, -2.0]); es5 = np.full(3, 0.1); at5 = np.array([0, 2, 2])
    Dd5 = np.array([0.0, 1.5, 9.0]); ed5 = np.array([0.2, 0.3, 0.1])
    c5 = C.certificate(Ds5[1:], es5[1:], 0, es5[0])
    vE = window_transfer(at5, Ds5, Dd5, es5, ed5, c5['kind'], c5['certified'], 1)
    checks['T5_abstain_window'] = bool(c5['kind'] == 'best_abstain' and not c5['certified'] and vE[0] == 0.0
                                       and abs(vE[2] - 2.0) < 1e-12)
    # no swaps
    vA = window_transfer(np.array([0, 1, 1]), np.zeros(3), np.ones(3), np.full(3, 9.0), np.full(3, 9.0), 'no_swaps', True, -1)
    checks['T6_no_swaps_zero'] = bool(vA == (0.0, 0.0, 0.0, False))
    # agg3: windows A, B in recording r1 (day d1), C in r2 (day d2).
    rec, day = ['r1', 'r1', 'r2'], ['d1', 'd1', 'd2']
    checks['T7_agg3'] = bool(abs(C.agg3([vA[0], vB[0], vC[0]], rec, day) - 1.75) < 1e-12
                             and abs(C.agg3([vA[1], vB[1], vC[1]], rec, day) - 0.0625) < 1e-12
                             and abs(C.agg3([vA[2], vB[2], vC[2]], rec, day) - 1.85) < 1e-12)
    # ID-X must fail on one changed a_type; must pass on equal.
    base = {'idx': [{'window_id': 'w', 'n': 3}], 'at': np.array([0, 1, 2], dtype=np.int8), 'osl': np.array([0, 1, 1])}
    other = dict(base, at=np.array([0, 2, 2], dtype=np.int8))
    checks['T8_idx_equal_and_differs'] = bool(identity_equal(base, dict(base)) and not identity_equal(base, other))
    # REPRO3 must fail on a stored mean_of_systems shifted by 1e-6 relative; must pass on the exact mean.
    p7 = {'delta_mm': 3.0, 'theta': {}, 'policies': {}}
    for r, (pol, key) in MOS.items():
        ps = p7['policies'].setdefault(pol, {'mean_of_systems': {}, 'per_system': {'a': {}, 'b': {}, 'c': {}}})
        vals = [1.0, 2.0, 4.5]
        for s, v in zip('abc', vals):
            ps['per_system'][s][key] = {'value': v}
        ps['mean_of_systems'][key] = {'value': float(np.mean(vals)), 'band': {'low': 1.0, 'high': 3.0}}
        if r.startswith('theta'):
            p7['theta'][r] = {'value': float(np.mean(vals)), 'band': {'low': 1.0, 'high': 3.0}}
    summ = {s: {'K3': {r: {'b': 0.1, 'point': 50.0} for r in READINGS}} for s in 'abc'}
    _, ok_good, _ = three_system(p7, list('abc'), summ)
    p7['policies']['H_cv']['mean_of_systems']['1_U']['value'] *= (1 + 1e-6)
    _, ok_bad, _ = three_system(p7, list('abc'), summ)
    k3, _, _ = three_system(dict(p7, policies=dict(p7['policies'])), list('abc'), summ)
    checks['T9_repro3_pass_and_fail'] = bool(ok_good and not ok_bad)
    # K3 three-system widening: band [1, 3] with b3 = 0.1 crosses Delta = 3.0 -> band reading changes.
    checks['T10_band_cross_detected'] = bool(k3['U_R_swap']['check']['band_reading_unchanged'] is False
                                             and abs(k3['U_R_swap']['b3'] - 0.1) < 1e-12)
    checks['ALL_PASS'] = all(checks.values())
    X.write_new(out, X.canonical(checks) + '\n')
    print(X.canonical(checks))
    return 0 if checks['ALL_PASS'] else 1


def main():
    ap = argparse.ArgumentParser()
    for k in ('--seeds', '--k-dirs', '--b-compare', '--actions', '--windows', '--p7', '--out', '--selftest'):
        ap.add_argument(k)
    a = ap.parse_args()
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8', 'utf8'):
        sys.stdout.reconfigure(errors='backslashreplace')
    if a.selftest:
        return selftest(a.selftest)
    return run(a)


if __name__ == '__main__':
    sys.exit(main())
