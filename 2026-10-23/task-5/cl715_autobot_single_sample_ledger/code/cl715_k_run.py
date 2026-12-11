"""CL715 supplement 01, K1-K5 for one seed (READING_RULE_CL716 a0d1b29a sections 1-3; formulas in cl715_cert.py).

Reads only: the formal dev ledger and the batch-1 ledger (shards via the deployed ledger.load_shard, SHA-verified), and the stored,
label-derived results named by the supplement: the seed's scoring actions.csv and windows.csv, the policy-stage per-window action
tables (G_direct, H_cv, P_del), report_P7.json (stored points and bands) and the seed's T1_B1.csv (stored headroom band). Calls no
scoring function and opens no truth or label file. Gains and tie rules are read from the stored tables (D_mm, best_swap), never
recomputed from truth.

Checks before any bound is used (stop on failure, exit 4):
  BIND  every stored actions.csv row equals the formal shard in (window, a_type, o_slot) order and its top1_mode equals the formal
        ledger's stored Top-1 (the stored scores belong to this ledger), and both ledgers have identical action identities;
  REPRO the stored reading points (P7 per-system U of R_swap, H_cv, G_direct, P_del; theta1-4; headroom) are reproduced from the
        stored per-action gains and the stored policy actions by cl715_cert.agg3 within 1e-9 relative (aggregation and action
        mapping are the registered ones); every window is scorable.
Outputs (new out dir): K_SUMMARY.json; e_mm.npy (per action, formal LEDGER order sorted by window) with e_index.jsonl;
per_window.npz (bounds and readings per window, for the three-system and cross-seed steps).
usage: python -B cl715_k_run.py --seed S --formal DIR --new DIR --actions CSV --windows CSV --policy-dir DIR --p7 JSON
                                --t1b1 CSV --out-dir NEW_DIR
"""
import argparse
import csv
import json
import os
import sys
import time

import numpy as np

from cl131 import ledger as L

import cl715_cert as C
import cl715_lib as X

READINGS = ('H', 'U_R_swap', 'U_H_cv', 'U_G_direct', 'U_P_del', 'theta1', 'theta2', 'theta3', 'theta4')


def stored_points(p7, t1b1_rows, seed):
    ps = p7['policies']
    def pv(pol, key):
        d = ps[pol]['per_system'][seed][key]
        b = d.get('band') or {}
        return d['value'], b.get('low'), b.get('high')
    h = [r for r in t1b1_rows if r['item'] == 'H (oracle headroom)' and r['stratum'] == 'all']
    assert len(h) == 1, h
    hv = (float(h[0]['value']), float(h[0]['band_low']), float(h[0]['band_high']))
    return {'H': hv, 'U_R_swap': pv('R_swap', '1_U'), 'U_H_cv': pv('H_cv', '1_U'), 'U_G_direct': pv('G_direct', '1_U'),
            'U_P_del': pv('P_del', '1_U'), 'theta1': pv('P_del', '4_theta1'), 'theta2': pv('P_del', '4_theta2'),
            'theta3': pv('G_direct', '4_F_excess'), 'theta4': pv('G_direct', '4_F')}


def read_policy(path):
    out = {}
    with open(path, encoding='utf-8', newline='') as fh:
        for r in csv.DictReader(fh):
            if r['act'] not in ('0', '1'):
                raise ValueError('act value %r in %s' % (r['act'], path))
            out[r['window_id']] = (r['act'] == '1', int(r['o']) if r['o'] else None, int(r['i']) if r['i'] else None)
    return out


def main():
    ap = argparse.ArgumentParser()
    for k in ('--seed', '--formal', '--new', '--actions', '--windows', '--policy-dir', '--p7', '--t1b1', '--out-dir'):
        ap.add_argument(k, required=True)
    a = ap.parse_args()
    t0 = time.time()
    os.makedirs(a.out_dir)
    p7 = json.load(open(a.p7, encoding='utf-8'))
    delta = float(p7['delta_mm'])
    t1b1 = list(csv.DictReader(open(a.t1b1, encoding='utf-8', newline='')))
    stored = stored_points(p7, t1b1, a.seed)
    pol = {p: read_policy(os.path.join(a.policy_dir, '%s_s%s.csv' % (p, a.seed))) for p in ('G_direct', 'H_cv', 'P_del')}
    wins = {r['window_id']: r for r in csv.DictReader(open(a.windows, encoding='utf-8', newline=''))}
    frows, nrows = L._ledger_rows(a.formal), L._ledger_rows(a.new)
    order = sorted(frows)
    stop = []
    if set(order) != set(nrows) or set(order) != set(wins):
        stop.append('window sets differ: formal %d new %d windows.csv %d' % (len(order), len(nrows), len(wins)))
    fh = open(a.actions, encoding='utf-8', newline='')
    reader = csv.DictReader(fh)
    pending = next(reader, None)
    rec, day = [], []
    pw = {k: [] for k in ('b_' + r for r in READINGS)}
    pw.update({k: [] for k in ('v_' + r for r in READINGS)})
    pw.update({'cert': [], 'cert_kind': [], 'competitors': [], 'e_s0': [], 'max_e_swap': [], 'pairs_within': [], 'pairs_total': [],
               'best_index': []})
    e_all, index, top1_diff, n_bind_bad, n_ident_bad = [], [], 0, 0, 0
    groups = {'full_batch': [], 'partial_last_batch': [], 'last_row_of_full_batch': [], 'other_rows': [],
              'type_S0': [], 'type_D': [], 'type_R': []}
    offset = 0
    for wid in order:
        w = wins.get(wid)
        if w is None or w['scorable'] not in ('True', 'true', '1'):
            stop.append('window not scorable or missing: %s' % wid); break
        fa, _ = L.load_shard(a.formal, frows[wid])
        na, _ = L.load_shard(a.new, nrows[wid])
        if not all(np.array_equal(fa[k], na[k]) for k in ('a_type', 'o_slot', 'i_index')):
            n_ident_bad += 1; stop.append('identity differs between ledgers: %s' % wid); break
        n = len(fa['a_type'])
        D = np.empty(n)
        for j in range(n):
            r = pending
            if (r is None or r['window_id'] != wid or int(r['a_type']) != int(fa['a_type'][j]) or int(r['o_slot']) != int(fa['o_slot'][j])
                    or int(r['top1_mode']) != int(fa['top1'][j])):
                n_bind_bad += 1; break
            D[j] = float(r['D_mm'])
            pending = next(reader, None)
        if n_bind_bad:
            stop.append('stored actions.csv does not match the formal ledger at %s' % wid); break
        e = C.e_per_action(fa['traj'], fa['top1'], na['traj'], na['top1'])
        top1_diff += int(np.sum(fa['top1'] != na['top1']))
        e_all.append(e); index.append({'window_id': wid, 'offset': offset, 'n': n}); offset += n
        kt, os_, ii = fa['a_type'], fa['o_slot'], fa['i_index']
        full, lastrow = C.batch_groups(n)
        groups['full_batch'].append(e[full]); groups['partial_last_batch'].append(e[~full])
        groups['last_row_of_full_batch'].append(e[lastrow]); groups['other_rows'].append(e[~lastrow])
        for t, name in ((0, 'type_S0'), (1, 'type_D'), (2, 'type_R')):
            groups[name].append(e[kt == t])
        s0 = int(np.flatnonzero(kt == 0)[0]); e0 = float(e[s0])
        sw, de = kt == 2, kt == 1
        Dsw, esw = D[sw], e[sw]
        dels = {int(os_[j]): j for j in np.flatnonzero(de)}
        swap_at = {(int(os_[j]), int(ii[j])): j for j in np.flatnonzero(sw)}
        v, b = {}, {}
        v['H'] = max(0.0, float(Dsw.max())) if Dsw.size else 0.0
        b['H'] = e0 + float(esw.max()) if Dsw.size else 0.0
        v['U_R_swap'] = float(Dsw.mean()) if Dsw.size else 0.0
        b['U_R_swap'] = e0 + float(esw.mean()) if Dsw.size else 0.0
        for p in ('H_cv', 'G_direct'):
            act, o, i = pol[p][wid]
            if act:
                j = swap_at[(o, i)]
                v['U_' + p], b['U_' + p] = float(D[j]), e0 + float(e[j])
            else:
                v['U_' + p], b['U_' + p] = 0.0, 0.0
        act, o, _ = pol['P_del'][wid]
        if act:
            j = dels[o]
            dj = np.array(sorted(dels.values()))
            v['U_P_del'], b['U_P_del'] = float(D[j]), e0 + float(e[j])
            v['theta2'], b['theta2'] = float(D[j] - D[dj].mean()), float(e[j] + e[dj].mean())
        else:
            v['U_P_del'] = b['U_P_del'] = v['theta2'] = b['theta2'] = 0.0
        v['theta1'], b['theta1'] = v['U_P_del'], b['U_P_del']
        act, o, i = pol['G_direct'][wid]
        if act:
            j = swap_at[(o, i)]
            row = np.array([swap_at[(o, x)] for x in range(len(np.unique(ii[sw])))])
            v['theta3'], b['theta3'] = float(D[j] - D[row].mean()), float(e[j] + e[row].mean())
            v['theta4'], b['theta4'] = float(D[j] - D[dels[o]]), float(e[dels[o]] + e[j])
        else:
            v['theta3'] = b['theta3'] = v['theta4'] = b['theta4'] = 0.0
        for r in READINGS:
            pw['v_' + r].append(v[r]); pw['b_' + r].append(b[r])
        best = int(w['best_swap'])
        if Dsw.size:
            pos = int(np.flatnonzero(np.flatnonzero(sw) == best)[0])
        else:
            pos = -1
        c = C.certificate(Dsw, esw, pos, e0)
        pw['cert'].append(c['certified']); pw['cert_kind'].append(c['kind']); pw['competitors'].append(c['competitors'])
        pw['e_s0'].append(e0); pw['max_e_swap'].append(float(esw.max()) if esw.size else 0.0); pw['best_index'].append(best)
        within, total = C.pairs_within(Dsw, 2.0 * (float(esw.max()) if esw.size else 0.0))
        pw['pairs_within'].append(within); pw['pairs_total'].append(total)
        rec.append(w['recording_id']); day.append(w['vehicle_day'])
    fh.close()
    leftover = pending is not None
    if leftover:
        stop.append('actions.csv has rows beyond the ledger windows')
    summary = {'seed': a.seed, 'delta_mm': delta, 'windows': len(rec), 'stop': stop, 'bind_bad': n_bind_bad, 'ident_bad': n_ident_bad}
    if stop:
        X.write_new(os.path.join(a.out_dir, 'K_SUMMARY.json'), X.canonical(summary) + '\n')
        print('STOP', json.dumps(summary)); return 4
    repro = {}
    for r in READINGS:
        mine = C.agg3(pw['v_' + r], rec, day)
        st = float(stored[r][0])
        repro[r] = {'mine': mine, 'stored': st, 'ok': abs(mine - st) <= 1e-9 * max(1.0, abs(st))}
    summary['REPRO'] = repro
    if not all(x['ok'] for x in repro.values()):
        X.write_new(os.path.join(a.out_dir, 'K_SUMMARY.json'), X.canonical(summary) + '\n')
        print('STOP: stored points not reproduced', json.dumps(repro)); return 4
    e_cat = np.concatenate(e_all)
    np.save(os.path.join(a.out_dir, 'e_mm.npy'), e_cat)
    with open(os.path.join(a.out_dir, 'e_index.jsonl'), 'x', encoding='utf-8') as fo:
        for r in index:
            fo.write(X.canonical(r) + '\n')
    np.savez(os.path.join(a.out_dir, 'per_window.npz'), window_id=np.array(order), recording=np.array(rec), day=np.array(day),
             **{k: np.array(v) for k, v in pw.items()})
    summary['K1'] = {'e_all_actions': C.quantiles(e_cat), 'top1_index_different': top1_diff}
    kinds = np.array(pw['cert_kind']); cert = np.array(pw['cert'])
    repl = kinds != 'no_swaps'
    summary['K2'] = {
        'windows_by_kind': {k: int(np.sum(kinds == k)) for k in ('best_swap', 'best_abstain', 'no_swaps')},
        'certified_by_kind': {k: int(np.sum(cert & (kinds == k))) for k in ('best_swap', 'best_abstain', 'no_swaps')},
        'certified_replaceable': int(np.sum(cert & repl)), 'replaceable': int(np.sum(repl)),
        'day_equal_share_certified_all_scorable': C.agg3(cert.astype(float), rec, day),
        'day_equal_share_certified_replaceable': C.agg3(cert[repl].astype(float), np.array(rec)[repl], np.array(day)[repl]),
        'competitors_in_uncertified': C.quantiles(np.array(pw['competitors'])[~cert])}
    summary['K3'] = {r: C.reading_check(stored[r][0], stored[r][1], stored[r][2], C.agg3(pw['b_' + r], rec, day), delta)
                     for r in READINGS}
    pt, pa = np.array(pw['pairs_total']), np.array(pw['pairs_within'])
    share = np.where(pt > 0, pa / np.maximum(pt, 1), np.nan)
    summary['K4'] = {'pairs_total': int(pt.sum()), 'pairs_within_conservative': int(pa.sum()),
                     'pooled_share': float(pa.sum() / pt.sum()) if pt.sum() else None,
                     'day_equal_share_replaceable': C.agg3(share[repl], np.array(rec)[repl], np.array(day)[repl])}
    summary['K5'] = {g: C.quantiles(np.concatenate(v) if v else np.zeros(0)) for g, v in groups.items()}
    summary['wall_s'] = round(time.time() - t0, 1)
    X.write_new(os.path.join(a.out_dir, 'K_SUMMARY.json'), X.canonical(summary) + '\n')
    print(json.dumps({k: summary[k] for k in ('seed', 'windows', 'REPRO', 'K1', 'K2', 'K4', 'wall_s')}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
