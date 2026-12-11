"""B8: full 241 counts vs the 997 windows done on 243 (window by window), plus the summary with the 783 gap row.
usage: python b8_compare.py PROGRESS_241 PROGRESS_243 R1_H5_IDENTITY_BY_SCENE.csv OUT_JSON"""
import csv
import json
import sys

import numpy as np

K = 14


def load(p):
    return {r['window_id']: r for r in (json.loads(l) for l in open(p, encoding='utf-8') if l.strip())}


def summ(rows):
    L = np.array([r['L_w'] for r in rows], dtype=np.int64)
    N = np.array([r['N_w'] for r in rows], dtype=np.int64)
    q = [0, 0.1, 0.25, 0.5, 0.75, 0.9, 0.99, 1.0]
    return {'windows': len(rows), 'vehicle_days': len({r['vehicle_day'] for r in rows}),
            'recordings': len({r['recording_id'] for r in rows}), 'share_L0': float(np.mean(L == 0)),
            'L_w_quantiles': dict(zip(map(str, q), np.quantile(L, q).tolist())),
            'N_w_quantiles': dict(zip(map(str, q), np.quantile(N, q).tolist())),
            'mean_L': float(L.mean()), 'sum_actions_KL': int(K * L.sum()), 'sum_forwards_1_K_KL': int(np.sum(1 + K + K * L)),
            'pool_cur_invalid_total': int(sum(r['pool_cur_invalid'] for r in rows))}


def main(p241, p243, h5csv, out):
    a, b = load(p241), load(p243)
    H = {'%s|%s|ego' % (x['recording_id'], x['actual_anchor_timestamp_us'])
         for x in csv.DictReader(open(h5csv, encoding='utf-8')) if x['H_in'] == 'True'}
    rows = list(a.values())
    cmp_fields = ('N_w', 'L_w', 'pool_cur_invalid', 'vehicle_day', 'recording_id')
    missing = sorted(set(b) - set(a))
    diffs = [(w, f, b[w][f], a[w][f]) for w in sorted(set(a) & set(b)) for f in cmp_fields if a[w][f] != b[w][f]]
    per_day = []
    days = {}
    for r in rows:
        days.setdefault(r['vehicle_day'], []).append(r)
    for d, rs in sorted(days.items()):
        L = np.array([r['L_w'] for r in rs])
        per_day.append({'vehicle_day': d, 'windows': len(rs), 'gap_windows': sum(r['window_id'] not in H for r in rs),
                        'share_L0': float(np.mean(L == 0)), 'mean_L': float(L.mean()), 'max_L': int(L.max()),
                        'sum_forwards_1_K_KL': int(np.sum(1 + K + K * L))})
    rep = {'windows_241': len(a), 'unique_241': len(set(a)), 'windows_243': len(b),
           'compare': {'overlap': len(set(a) & set(b)), 'missing_in_241': missing, 'field_diffs': diffs,
                       'fields': cmp_fields, 'all_equal': not missing and not diffs},
           'summary': {'all': summ(rows), 'h5_present': summ([r for r in rows if r['window_id'] in H]),
                       'gap_783': summ([r for r in rows if r['window_id'] not in H])},
           'per_day': per_day}
    json.dump(rep, open(out, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print(json.dumps({k: v for k, v in rep.items() if k != 'per_day'}, indent=1)[:3500])


if __name__ == '__main__':
    main(*sys.argv[1:5])
