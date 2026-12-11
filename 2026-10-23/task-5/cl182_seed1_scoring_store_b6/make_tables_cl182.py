"""CL182 report helper (no computation of new quantities): renders delivered CSV tables as markdown and writes the
three-seed side-by-side tables (values copied as delivered; no differences computed).

  python -B make_tables_cl182.py OUTDIR
writes OUTDIR/tables_desc.md, OUTDIR/tables_posthoc_s1.md, OUTDIR/THREE_SEED_<table>.csv, OUTDIR/tables_three_seed.md,
OUTDIR/b6_three_seed.json
"""
import csv
import hashlib
import json
import os
import sys

T5 = r'D:\Codex\2026-10-23\task-5'
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, 'results')
DESC = os.path.join(R, 'desc_fetch', 'desc', 'out')
S1 = os.path.join(R, 'r241', 'posthoc', 's1')
S2_155 = os.path.join(T5, 'cl155_seed2_posthoc_analyses', 'results', 'out')
S2_158 = os.path.join(T5, 'cl158_seed2_posthoc_round2', 'results', 'out')
S3 = os.path.join(T5, 'cl169_seed3_posthoc_replication', 'results', 's3')
T155 = ['T1_A1_good_action_width.csv', 'T2_A2_candidate_count.csv', 'T3_A3_optimal_action.csv', 'T4_A4_cross_metric.csv',
        'T5_A5_concentration.csv']
T158 = ['T1_A_swap_vs_deletion.csv', 'T2_B_worst_swap.csv', 'T3_C_constrained_headroom.csv']
KEY = ['table', 'item', 'metric', 'caliber', 'stratum', 'stat']


def h(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def rows(p):
    with open(p, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def esc(s):
    return str(s).replace('|', '\\|')


def md_table(header, body):
    out = ['| ' + ' | '.join(esc(x) for x in header) + ' |', '|' + '---|' * len(header)]
    out += ['| ' + ' | '.join(esc(x) for x in r) + ' |' for r in body]
    return '\n'.join(out)


def desc_tables():
    out = []
    for f in ['T1_B1.csv', 'T2_B2.csv', 'T3_B4.csv', 'T4_B5.csv', 'T5_B9.csv']:
        p = os.path.join(DESC, f)
        rr = rows(p)
        body = [[r['item'], r['metric'], r['stratum'], r['stat'], r['value'],
                 ('[%s, %s]' % (r['band_low'], r['band_high'])) if r['band_low'] else '—',
                 '%s / %s' % (r['n_windows'], r['n_days']), '%s / %s' % (r['n_na_windows'], r['n_na_days']), r['note']] for r in rr]
        out.append('#### `%s`（`%s`，%d 行）\n\n' % (f, h(p)[:16], len(rr)) +
                   md_table(['项', '指标', '层', '统计量', '值', '名义带', '窗口 / 日', 'NA 窗 / NA 日', '注'], body))
    return '\n\n'.join(out)


def posthoc_tables():
    out = []
    for M in 'AB':
        out.append('### 读法%s（m = %s）\n' % ('甲' if M == 'A' else '乙', 'A' if M == 'A' else 'B'))
        for d, files in (('cl155_' + M, T155 + ['T6_extreme_cases.csv']), ('cl158_' + M, T158)):
            for f in files:
                p = os.path.join(S1, d, 'out', f)
                rr = rows(p)
                if f == 'T6_extreme_cases.csv':
                    cols = list(rr[0].keys())
                    out.append('#### `%s/%s`（`%s`，%d 行，全部列）\n\n' % (d, f, h(p)[:16], len(rr)) +
                               md_table(cols, [[r[c] for c in cols] for r in rr]))
                else:
                    body = [[r['item'], r['metric'], r['caliber'], r['stratum'], r['stat'], r['value'],
                             '%s / %s' % (r['n_windows'], r['n_days']), r['note']] for r in rr]
                    out.append('#### `%s/%s`（`%s`，%d 行）\n\n' % (d, f, h(p)[:16], len(rr)) +
                               md_table(['项', '指标', '口径', '层', '统计量', '值', '窗口 / 日', '注'], body))
    return '\n\n'.join(out)


def three_seed(outdir):
    md, srcs = [], {}
    for f in T155 + T158:
        is155 = f in T155
        p1a = os.path.join(S1, ('cl155_A' if is155 else 'cl158_A'), 'out', f)
        p1b = os.path.join(S1, ('cl155_B' if is155 else 'cl158_B'), 'out', f)
        p2 = os.path.join(S2_155 if is155 else S2_158, f)
        p3a = os.path.join(S3, ('cl155_A' if is155 else 'cl158_A'), 'out', f)
        p3b = os.path.join(S3, ('cl155_B' if is155 else 'cl158_B'), 'out', f)
        src = {'seed1_A': p1a, 'seed1_B': p1b, 'seed2': p2, 'seed3_A': p3a, 'seed3_B': p3b}
        srcs[f] = {k: [os.path.relpath(v, T5), h(v)] for k, v in src.items()}
        tabs = {k: rows(v) for k, v in src.items()}
        keys = [tuple(r[c] for c in KEY) for r in tabs['seed2']]
        same_keys = all([tuple(r[c] for c in KEY) for r in tabs[k]] == keys for k in tabs)
        idx = {k: {tuple(r[c] for c in KEY): r for r in v} for k, v in tabs.items()}
        cols = ['seed1_A', 'seed2', 'seed3_A', 'seed1_B', 'seed3_B']
        allkeys = list(keys)
        for k in cols:
            for r in tabs[k]:
                kk = tuple(r[c] for c in KEY)
                if kk not in allkeys:
                    allkeys.append(kk)
        out_rows = []
        for kk in allkeys:
            vals = [idx[c].get(kk, {}).get('value', '') for c in cols]
            nwd = [('%s/%s' % (idx[c][kk]['n_windows'], idx[c][kk]['n_days'])) if kk in idx[c] else '' for c in cols]
            out_rows.append(list(kk) + vals + nwd)
        hdr = KEY + ['value_' + c for c in cols] + ['n_windows/n_days_' + c for c in cols]
        name = 'THREE_SEED_' + ('CL155_' if is155 else 'CL158_') + f
        with open(os.path.join(outdir, name), 'w', newline='', encoding='utf-8') as fo:
            w = csv.writer(fo, lineterminator='\n')
            w.writerow(hdr)
            w.writerows(out_rows)
        md.append('#### `%s`（行键一致：%s；%d 行）\n\n' % (name, '是' if same_keys else '否', len(out_rows)) +
                  md_table(['项', '指标', '口径', '层', '统计量', '种子 1 甲', '种子 2', '种子 3 甲', '种子 1 乙', '种子 3 乙'],
                           [r[1:6] + r[6:11] for r in out_rows]))
    json.dump(srcs, open(os.path.join(outdir, 'THREE_SEED_SOURCES.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    return '\n\n'.join(md)


def b6(outdir):
    res = {}
    for s, p in (('seed1', os.path.join(R, 'r241', 'b6', 'run1', 'SUMMARY.json')),
                 ('seed2', os.path.join(T5, 'cl178_b6_ego_vs_nonego', 'results', 's2', 'run1', 'SUMMARY.json')),
                 ('seed3', os.path.join(T5, 'cl178_b6_ego_vs_nonego', 'results', 's3', 'run1', 'SUMMARY.json'))):
        b = json.load(open(p, encoding='utf-8'))['b6']
        res[s] = {'source': os.path.relpath(p, T5), 'sha256': h(p),
                  'ego_top1': b['ego|top1_ade_mm']['total'], 'ego_min': b['ego|min_ade_mm']['total'],
                  'nonego_top1': b['nonego|top1_ade_mm']['total'], 'nonego_min': b['nonego|min_ade_mm']['total'],
                  'diff_top1': b['nonego_minus_ego|top1_ade_mm'], 'diff_min': b['nonego_minus_ego|min_ade_mm'],
                  'ego_top1_band': [b['ego|top1_ade_mm']['band']['ci_low'], b['ego|top1_ade_mm']['band']['ci_high']],
                  'ego_min_band': [b['ego|min_ade_mm']['band']['ci_low'], b['ego|min_ade_mm']['band']['ci_high']]}
    res['mean_of_three'] = {k: sum(res[s][k] for s in ('seed1', 'seed2', 'seed3')) / 3.0
                            for k in ('ego_top1', 'ego_min', 'nonego_top1', 'nonego_min', 'diff_top1', 'diff_min')}
    json.dump(res, open(os.path.join(outdir, 'b6_three_seed.json'), 'w', encoding='utf-8'), indent=1)
    return res


if __name__ == '__main__':
    od = sys.argv[1]
    os.makedirs(od, exist_ok=True)
    open(os.path.join(od, 'tables_desc.md'), 'w', encoding='utf-8').write(desc_tables() + '\n')
    open(os.path.join(od, 'tables_posthoc_s1.md'), 'w', encoding='utf-8').write(posthoc_tables() + '\n')
    open(os.path.join(od, 'tables_three_seed.md'), 'w', encoding='utf-8').write(three_seed(od) + '\n')
    print(json.dumps(b6(od), indent=1))
