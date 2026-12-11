"""CL240 AC (accounting check, spec section 5).  No truth H5: inputs are the real label table (through the frozen v1.2
entry cl162.labels.open_label_table with the existing CL231 unlock), the v1.2 feature table / Dev structure, CL231 runs/own
(actions CSV, E-sel scores, report_P7.json, report_P8.json, selection JSON) and, for item 5, the ledger indexes and window
tables (action counts only).

Item 1 stops the run (exit 3, no other output) if any |U_recomputed - U_P7| / |U_P7| > 1e-9.
"""
import argparse
import csv
import hashlib
import json
import math
import os
import sys

import numpy as np

TOL_U_REL = 1e-9
POLICIES = (('G_direct', 'swap'), ('H_cv', 'swap'), ('P_del', 'del'))


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def read_actions(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def fnum(x):
    return None if x is None or (isinstance(x, float) and not math.isfinite(x)) else x


def main(argv=None):
    ap = argparse.ArgumentParser()
    for k in ('code', 'features', 'table', 'unlock', 'runs', 'out', 'expect'):
        ap.add_argument('--' + k, required=True)
    a = ap.parse_args(argv)
    with open(a.expect, encoding='utf-8') as f:
        expect = json.load(f)
    sys.path.insert(0, a.code)
    from cl162 import core as C
    from cl162 import labels as LB
    from cl162 import report as RP
    checks = {'inputs': {}}
    for name, (path, want) in expect['files'].items():
        got = sha256_file(path)
        checks['inputs'][name] = got
        if got != want:
            raise SystemExit('STOP: %s SHA %s != %s' % (name, got, want))
    dev = C.Dev(a.features, verify=True, load_x=False)
    lab = LB.open_label_table(a.table, a.features, real_unlock=a.unlock)
    P7 = json.load(open(os.path.join(a.runs, 'report_P7.json'), encoding='utf-8'))
    P8 = json.load(open(os.path.join(a.runs, 'report_P8.json'), encoding='utf-8'))
    alpha = dev.alpha
    out = {'item1': {}, 'item2': {}, 'item3': {}, 'item4': {}, 'item5': {}}
    acts_by = {}
    stop = []
    for pol, kind in POLICIES:
        for s, sysv in enumerate(C.SYSTEMS):
            rows = read_actions(os.path.join(a.runs, 'actions', '%s_s%d.csv' % (pol, sysv)))
            if [r['window_id'] for r in rows] != dev.window_id:
                raise SystemExit('STOP: %s %s window order' % (pol, sysv))
            g = np.array([int(r['act']) for r in rows], dtype=bool)
            Dw = np.zeros(dev.n)
            for e in np.flatnonzero(g):
                o = int(rows[e]['o']); w = int(dev.widx[e])
                if kind == 'swap':
                    i = int(rows[e]['i']); L = int(dev.n_rows[w] // C.K)
                    row = int(dev.row_off[w]) + (o - 1) * L + i
                    if int(dev.row_o[row]) != o or int(dev.row_i[row]) != i:
                        raise SystemExit('STOP: row mapping')
                    Dw[e] = lab['D'][s, 0, row]
                else:
                    Dw[e] = lab['Gdel'][s, 0, w * C.K + o - 1]
            gf = g.astype(float)
            U_flat = math.fsum((alpha * gf * Dw).tolist())
            U_agg = C.agg3(dev, Dw)['mean']
            U_p7 = P7['policies'][pol]['per_system'][str(sysv)]['1_U']['value']
            rel = abs(U_flat - U_p7) / abs(U_p7) if U_p7 != 0 else abs(U_flat - U_p7)
            rel_agg = abs(U_agg - U_p7) / abs(U_p7) if U_p7 != 0 else abs(U_agg - U_p7)
            out['item1']['%s|%s' % (pol, sysv)] = {'U_sum_alpha_g_D': U_flat, 'U_agg3': U_agg, 'U_P7': U_p7,
                                                  'rel_diff_sum_form': rel, 'rel_diff_agg3': rel_agg, 'ok': rel <= TOL_U_REL}
            if rel > TOL_U_REL:
                stop.append('%s %s rel %.3g' % (pol, sysv, rel))
            acts_by[(pol, sysv)] = (rows, g, Dw)
        Us = [out['item1']['%s|%s' % (pol, v)]['U_sum_alpha_g_D'] for v in C.SYSTEMS]
        mean_p7 = P7['policies'][pol]['mean_of_systems']['1_U']['value']
        out['item1']['%s|mean' % pol] = {'U_sum_alpha_g_D': math.fsum(Us) / 3.0, 'U_P7': mean_p7,
                                         'rel_diff': abs(math.fsum(Us) / 3.0 - mean_p7) / abs(mean_p7)}
    if stop:
        print(json.dumps({'STOP_item1': stop, 'item1': out['item1']}, indent=1))
        return 3
    # ---- item 2, 3
    for pol, kind in POLICIES:
        for s, sysv in enumerate(C.SYSTEMS):
            rows, g, Dw = acts_by[(pol, sysv)]
            gf = g.astype(float)
            Pw = math.fsum((alpha * gf).tolist())
            num = math.fsum((alpha * gf * Dw).tolist())
            Cw = num / Pw if Pw > 0 else None
            ps = P7['policies'][pol]['per_system'][str(sysv)]
            out['item2']['%s|%s' % (pol, sysv)] = {
                'weighted_action_probability_sum_alpha_g': Pw, 'weighted_conditional_gain': Cw,
                'product': None if Cw is None else Pw * Cw, 'U': num,
                'product_minus_U': None if Cw is None else Pw * Cw - num,
                'P7_2_action_rate_count': ps['2_action_rate_count'], 'P7_2_action_rate_day_mean': ps['2_action_rate_day_mean']['value'],
                'P7_9_real_mean_acted': (ps.get('9_real_mean_acted') or {}).get('value'),
                'agg3_conditional_mean_acted (recomputed, keep = acted)': C.agg3(dev, Dw, g)['mean'] if g.any() else None,
                'acted_windows': int(g.sum()), 'acted_recordings': len({int(dev.rec[e]) for e in np.flatnonzero(g)}),
                'acted_days': len({int(dev.day[e]) for e in np.flatnonzero(g)})}
            # item 3: folds
            sel = json.load(open(os.path.join(a.runs, 'selection', '%s_s%d.json' % (pol, sysv)), encoding='utf-8'))
            byf = {int(x['outer_fold']): x['chosen'] for x in sel['nested']}
            folds = []
            for b in sorted(set(int(r['fold']) for r in rows)):
                idx = [e for e in range(dev.n) if int(rows[e]['fold']) == b]
                taus = sorted({rows[e]['tau'] for e in idx if dev.repl[e]})
                Ts = sorted({rows[e]['T'] for e in idx if dev.repl[e]})
                ch = byf.get(b, {})
                folds.append({'fold': b, 'windows': len(idx), 'replaceable': int(sum(dev.repl[e] for e in idx)),
                              'days': len({int(dev.day[e]) for e in idx}), 'acted': int(sum(g[e] for e in idx)),
                              'tau_in_actions_csv': taus, 'T_in_actions_csv': Ts,
                              'selection_tau': ch.get('tau'), 'selection_T': ch.get('T'), 'selection_grid': ch.get('grid'),
                              'selection_inner_U': ch.get('U'),
                              'contribution_to_U': math.fsum(float(alpha[e] * Dw[e]) for e in idx if g[e])})
            dayc = {}
            for e in np.flatnonzero(g):
                d = int(dev.day[e])
                c = dayc.setdefault(d, [0, 0.0, []])
                c[0] += 1; c[2].append(float(alpha[e] * Dw[e]))
            ranked = sorted(dayc.items(), key=lambda kv: (-kv[1][0], dev.day_names[kv[0]].encode('utf-8')))
            U = out['item1']['%s|%s' % (pol, sysv)]['U_sum_alpha_g_D']
            top = [{'vehicle_day': dev.day_names[d], 'fold': dev.day_fold[d], 'acted': c[0],
                    'contribution_to_U': math.fsum(c[2]), 'share_of_U': (math.fsum(c[2]) / U) if U else None,
                    'day_windows': int(np.sum(dev.day == d))} for d, c in ranked[:5]]
            out['item3']['%s|%s' % (pol, sysv)] = {'folds': folds, 'top5_days_by_acted': top,
                                                   'days_with_action': len(dayc)}
    # ---- item 4 (G_direct E-sel)
    rep = RP.Reporter(dev, lab, float(P7['delta_mm']), None, RP.Options())
    for s, sysv in enumerate(C.SYSTEMS):
        esel = np.load(os.path.join(a.runs, 'actions', 'Esel_scores_s%d.npy' % sysv))
        sp_s = np.full(dev.n, np.nan); sp_a = np.full(dev.n, np.nan)
        for e in np.flatnonzero(dev.repl):
            w = int(dev.widx[e]); a0, M = int(dev.row_off[w]), int(dev.n_rows[w])
            D = lab['D'][s, 0, a0:a0 + M]; sc = esel[a0:a0 + M]; fin = np.isfinite(sc)
            if dev.L[e] >= 2:
                sp_s[e] = RP.spearman(sc[fin].tolist(), D[fin].tolist()) if fin.sum() >= 2 else math.nan
                sp_a[e] = RP.spearman(sc[fin].tolist(), np.abs(D[fin]).tolist()) if fin.sum() >= 2 else math.nan
        res = {}
        for name, v in (('signed_D', sp_s), ('abs_D', sp_a)):
            q = rep._pt(v)
            fv = v[np.isfinite(v)]
            qs = np.quantile(fv, [0, 0.25, 0.5, 0.75, 1.0]).tolist() if len(fv) else None
            res[name] = {'day_equal_mean': q, 'window_equal_mean': float(fv.mean()) if len(fv) else None,
                         'quantiles_min_q25_med_q75_max': qs}
        res['P8_E_sel_top1_spearman'] = P8['E_sel'][str(sysv)]['top1']['spearman']
        res['signed_minus_P8'] = res['signed_D']['day_equal_mean']['value'] - res['P8_E_sel_top1_spearman']['value']
        out['item4'][str(sysv)] = res
    # ---- item 5
    tot = {}
    for sysv, ent in expect['ledgers'].items():
        rows = [json.loads(l) for l in open(os.path.join(ent['ledger'], 'LEDGER.jsonl'), encoding='utf-8')]
        n_act = sum(int(r['n_actions']) for r in rows)
        with open(ent['wq'], newline='', encoding='utf-8') as f:
            wq = {r['window_id']: r for r in csv.DictReader(f)}
        ident = sum(1 + int(r['n_occ']) + int(r['n_occ']) * int(r['L_w']) for r in wq.values())
        per = sum(1 for r in rows if int(r['n_actions']) != 1 + int(wq[r['window_id']]['n_occ']) * (1 + int(wq[r['window_id']]['L_w'])))
        tot[sysv] = {'ledger_index_sum_n_actions': n_act, 'sum_1_plus_nocc_plus_nocc_Lw': ident, 'windows': len(rows),
                     'windows_where_n_actions_differs': per, 'equals_1688922': n_act == 1688922 and ident == 1688922}
    nrep = int(dev.repl.sum())
    tot['label_table'] = {'D_rows_n_oi': int(lab['D'].shape[2]), 'sum_14_Lw_replaceable': int(sum(C.K * int(dev.L[e]) for e in np.flatnonzero(dev.repl))),
                          'Gdel_rows': int(lab['Gdel'].shape[2]), '14_x_replaceable': C.K * nrep, 'replaceable': nrep,
                          'eval_windows': dev.n}
    out['item5'] = tot
    os.makedirs(a.out)
    with open(os.path.join(a.out, 'AC.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1, sort_keys=True, default=lambda x: None if isinstance(x, float) and not math.isfinite(x) else str(x))
    with open(os.path.join(a.out, 'AC_CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump(checks, f, indent=1, sort_keys=True)
    print(json.dumps({'item1_ok': all(v.get('ok', True) for v in out['item1'].values())}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
