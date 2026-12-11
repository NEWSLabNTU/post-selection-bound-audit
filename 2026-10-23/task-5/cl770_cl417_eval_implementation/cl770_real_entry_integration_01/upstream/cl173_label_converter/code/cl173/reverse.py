"""CL173 test 1 only: write a scoring output (actions.csv, windows.csv in cl131.scoring's format) and a CL169-format
store from one system of a CL162 synthetic label table, so that the converter can be run on it and the assembled table
compared with the original.  Never used on real data.

Values: J(S0) = JS0[s, metric]; replacement / deletion rows get D_mm (= G_del_mm on deletions) = the table value
verbatim and J(a) = J(S0) - D for every metric.  The forward converter takes Top-1 gains verbatim from D_mm / G_del_mm,
so the Top-1 rows, JS0 and switch round-trip bit for bit; for pw and min6 the converter recomputes J(S0) - J(a), which
equals the table value only up to the rounding of the reverse step (|error| <= one ulp of J(S0)).
Action order inside a window is deliberately not the feature order: S0, deletions o = 14 .. 1, replacements i-major,
so the converter's id-based mapping is exercised.  best_swap = first maximal D_mm among the replacements in this
order; its mode_switch / top1_mode carry the table's switch value (m0 = 0; the other actions have top1_mode 0).

Usage: python -B -m cl173.reverse --table T --system-index s --features F --cache C --out O
"""
import argparse
import csv
import json
import os
import sys

import numpy as np

from .common import A_DEL, A_REP, A_S0, K, STORE_FORMAT, ConvertError, sha256_file
from .convert import read_csv_dicts, read_jsonl

ACTION_COLS = ['D_mm', 'G_del_mm', 'G_fill_mm', 'J_at_m0_mm', 'J_top1_mm', 'R_geom_mm', 'R_switch_mm', 'T6_residual_mm',
               'a_type', 'i_id', 'minADE_mm', 'mode_switch', 'o_id', 'o_slot', 'recording_id', 'top1_mode',
               'vehicle_day', 'window_id']
WINDOW_COLS = ['H_w_mm', 'J_S0_mm', 'L_w', 'N_w', 'T6_max_abs_mm', 'best_swap', 'ego_speed_t0_mps', 'm0',
               'max_G_del_mm', 'minADE_S0_mm', 'n_occ', 'recording_id', 'scorable', 'switch_share_of_swaps',
               'vehicle_day', 'window_id', 'zero_extension']


def reverse(table, s, feat_dir, cache_dir, out):
    hdr = json.load(open(os.path.join(table, 'HEADER.json'), encoding='utf-8'))
    if hdr.get('synthetic') is not True:
        raise ConvertError('reverse writer is for synthetic tables only')
    D = np.load(os.path.join(table, 'D.npy'))[s]
    G = np.load(os.path.join(table, 'Gdel.npy'))[s]
    J = np.load(os.path.join(table, 'JS0.npy'))[s]
    S = np.load(os.path.join(table, 'switch.npy'))[s]
    ev = read_csv_dicts(os.path.join(feat_dir, 'eval_windows.csv'))
    wi = read_csv_dicts(os.path.join(feat_dir, 'windows_index.csv'))
    crow = {r['window_id']: r for r in read_jsonl(os.path.join(cache_dir, 'WINDOWS.jsonl'))}
    os.makedirs(out, exist_ok=False)
    offs, t1s, mns, pws, tms = [0], [], [], [], []
    fa = open(os.path.join(out, 'actions.csv'), 'w', newline='', encoding='utf-8')
    fw = open(os.path.join(out, 'windows.csv'), 'w', newline='', encoding='utf-8')
    wa = csv.DictWriter(fa, fieldnames=ACTION_COLS)
    ww = csv.DictWriter(fw, fieldnames=WINDOW_COLS)
    wa.writeheader()
    ww.writeheader()
    for e, r in enumerate(ev):
        wid = r['window_id']
        meta = json.load(open(os.path.join(cache_dir, crow[wid]['meta_file']), encoding='utf-8'))
        slot_ids, cand_ids = meta['slot_ids'], meta['cand_ids']
        J0, P0, M0 = float(J[0, e]), float(J[1, e]), float(J[2, e])
        base = {'recording_id': r['recording_id'], 'vehicle_day': r['vehicle_day'], 'window_id': wid, 'top1_mode': 0,
                'J_at_m0_mm': '', 'R_geom_mm': '', 'R_switch_mm': '', 'G_fill_mm': '', 'T6_residual_mm': ''}
        acts = [dict(base, a_type=A_S0, o_slot=-1, o_id='', i_id='', D_mm=0.0, G_del_mm='', J_top1_mm=J0,
                     minADE_mm=M0, mode_switch=False, _pw=P0)]
        widx = int(r['widx'])
        L = int(r['L_w'])
        if widx >= 0:
            off = int(wi[widx]['row_offset'])
            for o in range(K, 0, -1):
                g = widx * K + o - 1
                acts.append(dict(base, a_type=A_DEL, o_slot=o, o_id=slot_ids[o], i_id='', D_mm=float(G[0, g]),
                                 G_del_mm=float(G[0, g]), J_top1_mm=J0 - float(G[0, g]), minADE_mm=M0 - float(G[2, g]),
                                 mode_switch=False, _pw=P0 - float(G[1, g])))
            for i in range(L):
                for o in range(1, K + 1):
                    row = off + (o - 1) * L + i
                    d = float(D[0, row])
                    acts.append(dict(base, a_type=A_REP, o_slot=o, o_id=slot_ids[o], i_id=cand_ids[i], D_mm=d,
                                     G_del_mm=float(G[0, widx * K + o - 1]), J_top1_mm=J0 - d,
                                     minADE_mm=M0 - float(D[2, row]), mode_switch=False, _pw=P0 - float(D[1, row])))
        else:
            n_del = min(K, max(0, int(r['N_w']) - 1))
            for o in range(1, n_del + 1):
                acts.append(dict(base, a_type=A_DEL, o_slot=o, o_id=slot_ids[o] if o < len(slot_ids) else '', i_id='',
                                 D_mm=0.0, G_del_mm=0.0, J_top1_mm=J0, minADE_mm=M0, mode_switch=False, _pw=P0))
        rep = [j for j, a in enumerate(acts) if a['a_type'] == A_REP]
        dels = [a['D_mm'] for a in acts if a['a_type'] == A_DEL]
        H = max(0.0, max(acts[j]['D_mm'] for j in rep)) if rep else 0.0
        bs = -1
        if rep:
            vals = [acts[j]['D_mm'] for j in rep]
            bs = rep[int(np.argmax(vals))]
        if H > 0.0:
            if int(S[e]) not in (0, 1):
                raise ConvertError('%s: synthetic switch %d with H > 0' % (wid, int(S[e])))
            acts[bs]['mode_switch'] = bool(S[e] == 1)
            acts[bs]['top1_mode'] = 1 if S[e] == 1 else 0       # scorer: mode_switch = (top1_mode != m0), m0 = 0
        elif int(S[e]) != -1:
            raise ConvertError('%s: synthetic switch %d with H = 0' % (wid, int(S[e])))
        for a in acts:
            tms.append(a['top1_mode'])
            pws.append(a.pop('_pw'))
            t1s.append(a['J_top1_mm'])
            mns.append(a['minADE_mm'])
            wa.writerow(a)
        offs.append(offs[-1] + len(acts))
        ww.writerow({'H_w_mm': H, 'J_S0_mm': J0, 'L_w': L, 'N_w': int(r['N_w']), 'T6_max_abs_mm': 0.0, 'best_swap': bs,
                     'ego_speed_t0_mps': r['ego_speed_t0_mps'], 'm0': 0, 'max_G_del_mm': max(dels) if dels else 0.0,
                     'minADE_S0_mm': M0, 'n_occ': len(dels), 'recording_id': r['recording_id'], 'scorable': True,
                     'switch_share_of_swaps': 0.0, 'vehicle_day': r['vehicle_day'], 'window_id': wid,
                     'zero_extension': not rep})
    fa.close()
    fw.close()
    n = offs[-1]
    hdr_s = {'format': STORE_FORMAT, 'n_windows': len(ev), 'n_actions': n, 'split': 'synthetic',
             'purpose': 'cl173 test 1 (reverse of a CL162 synthetic table)', 'source_table': table, 'system_index': s}
    np.savez(os.path.join(out, 'store.npz'),
             header_json=np.frombuffer(json.dumps(hdr_s, sort_keys=True).encode('utf-8'), dtype=np.uint8),
             window_ids_json=np.frombuffer(json.dumps([r['window_id'] for r in ev]).encode('utf-8'), dtype=np.uint8),
             offsets=np.array(offs, dtype=np.int64), mask30=np.ones((len(ev), 30), dtype=bool),
             top1_mode=np.array(tms, dtype=np.int64), top1_ade=np.array(t1s), min_ade=np.array(mns),
             per_mode_ade=np.zeros((n, 6)), pw_ade=np.array(pws), fp=np.zeros(n, dtype=np.uint64))
    return {'actions': n, 'windows': len(ev)}


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL173 test 1: synthetic table system -> scoring-format output + store')
    for k in ('table', 'features', 'cache', 'out'):
        ap.add_argument('--' + k, required=True)
    ap.add_argument('--system-index', type=int, required=True)
    a = ap.parse_args(argv)
    print(json.dumps(reverse(a.table, a.system_index, a.features, a.cache, a.out)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
