"""CL183 report helper (presentation; the only arithmetic is the registered "arithmetic mean of the three pairs / seeds",
point values).  usage: python -B make_tables_cl183.py OUTDIR"""
import csv
import hashlib
import importlib.util
import io
import json
import os
import sys

T5 = r'D:\Codex\2026-10-23\task-5'
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, 'results', 'r241')
PAIRS = (('p12', '(1, 2)', os.path.join(R, 'cl168', 'out', 'p12'), os.path.join(R, 'cl176', 'out', 'p12')),
         ('p13', '(1, 3)', os.path.join(R, 'cl168', 'out', 'p13'), os.path.join(R, 'cl176', 'out', 'p13')),
         ('p23', '(2, 3)', os.path.join(T5, 'cl168_cross_seed_s2_s3', 'results', 'out'),
          os.path.join(T5, 'cl176_cross_seed_additivity', 'results', 'r1')))


def h(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def rows(p):
    with open(p, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def esc(s):
    return str(s).replace('|', '\\|')


def md(header, body):
    return '\n'.join(['| ' + ' | '.join(esc(x) for x in header) + ' |', '|' + '---|' * len(header)] +
                     ['| ' + ' | '.join(esc(x) for x in r) + ' |' for r in body])


def fnum(v):
    try:
        x = float(v)
        return x if x == x else None
    except (TypeError, ValueError):
        return None


def side_by_side(fname, which, keycols, dircol):
    """Pairs side by side by row position; three-pair mean of the numeric value (point)."""
    tabs, srcs = [], {}
    for tag, lab, d168, d176 in PAIRS:
        p = os.path.join(d168 if which == 168 else d176, fname)
        tabs.append(rows(p))
        srcs[tag] = [os.path.relpath(p, T5), h(p)]
    n = len(tabs[0])
    same = all(len(t) == n for t in tabs) and all(
        [tuple(r[c] for c in keycols) for r in t] == [tuple(r[c] for c in keycols) for r in tabs[0]] for t in tabs)
    out, csvrows = [], []
    for i in range(n):
        vals = [t[i]['value'] for t in tabs]
        nums = [fnum(v) for v in vals]
        mean = repr(sum(nums) / 3.0) if all(x is not None for x in nums) else 'NA'
        dirs = [t[i].get(dircol, '') for t in tabs] if dircol else ['', '', '']
        nwd = ['%s/%s' % (t[i].get('n_windows', ''), t[i].get('n_days', '')) for t in tabs]
        out.append([tabs[0][i][c] for c in keycols] + [dirs[0], vals[0], dirs[1], vals[1], dirs[2], vals[2], mean] + nwd)
        csvrows.append(out[-1])
    return out, same, srcs


def section1(od):
    L, allsrc = [], {}
    for fn in ('T1_H_consistency.csv', 'T2_D_within.csv', 'T3_oracle_transfer.csv', 'T4_supplement_posthoc.csv'):
        body, same, srcs = side_by_side(fn, 168, ('item', 'stat'), 'direction')
        allsrc[fn] = srcs
        hdr = ['项', '统计量', '(1,2) 方向', '(1,2) 值', '(1,3) 方向', '(1,3) 值', '(2,3) 方向', '(2,3) 值', '三对算术平均', '(1,2) 窗/日', '(1,3) 窗/日', '(2,3) 窗/日']
        with open(os.path.join(od, 'THREE_PAIR_CL168_' + fn), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n'); w.writerow(hdr); w.writerows(body)
        L.append('#### `%s`（三对行结构一致：%s；%d 行；平均按行位置）\n\n' % (fn, '是' if same else '否', len(body)) + md(hdr, body))
    return '\n\n'.join(L), allsrc


def section4(od):
    L, allsrc = [], {}
    for fn in ('T1_effect_agreement.csv', 'T2_transfer_split.csv', 'T3_checks.csv'):
        t0 = rows(os.path.join(PAIRS[0][3], fn))
        keyc = [c for c in t0[0].keys() if c in ('table', 'part', 'item', 'stat', 'metric', 'stratum', 'direction', 'term', 'check')]
        keyc = [c for c in keyc if c != 'direction']
        body, same, srcs = side_by_side(fn, 176, keyc, 'direction' if 'direction' in t0[0] else None)
        allsrc[fn] = srcs
        hdr = keyc + ['(1,2) 方向', '(1,2) 值', '(1,3) 方向', '(1,3) 值', '(2,3) 方向', '(2,3) 值', '三对算术平均', '(1,2) 窗/日', '(1,3) 窗/日', '(2,3) 窗/日']
        with open(os.path.join(od, 'THREE_PAIR_CL176_' + fn), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n'); w.writerow(hdr); w.writerows(body)
        L.append('#### `%s`（三对行结构一致：%s；%d 行；平均按行位置）\n\n' % (fn, '是' if same else '否', len(body)) + md(hdr, body))
    roles = {}
    for tag, lab, d168, d176 in PAIRS[:2]:
        roles[lab] = json.load(open(os.path.join(d176, 'WRAPPER_VALUES.json'), encoding='utf-8'))['role_map']
    return '\n\n'.join(L), allsrc, roles


def section3(od):
    spec = importlib.util.spec_from_file_location('mr172', os.path.join(T5, 'cl172_additivity_and_cheap_estimators', 'make_report_cl172.py'))
    M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
    s = M.S(os.path.join(R, 'cl172', 's1_r1', 'SUMMARY_s1.csv'))
    rc = json.load(open(os.path.join(R, 'cl172', 's1_r1', 'RUN_CHECKS_s1.json'), encoding='utf-8'))
    L = []
    M.seed_tables(s, rc, 's1', L.append)
    L.append('')
    L.append('**第二种读法的取值（种子 1）**')
    L.append('')
    M.alt_table(s, 's1', L.append)
    seed1_md = '\n'.join(L)
    # three-seed side by side over all SUMMARY rows
    paths = {'s1': os.path.join(R, 'cl172', 's1_r1', 'SUMMARY_s1.csv'),
             's2': os.path.join(T5, 'cl172_additivity_and_cheap_estimators', 'results', 'tables', 'SUMMARY_s2.csv'),
             's3': os.path.join(T5, 'cl172_additivity_and_cheap_estimators', 'results', 'tables', 'SUMMARY_s3.csv')}
    K = ('section', 'item', 'metric', 'reading', 'stratum', 'stat')
    tabs = {k: rows(p) for k, p in paths.items()}
    idx = {k: {} for k in tabs}
    for k, t in tabs.items():
        for r in t:
            idx[k].setdefault(tuple(r[c] for c in K), []).append(r)
    keys = [tuple(r[c] for c in K) for r in tabs['s1']]
    dup = sum(1 for k in tabs for v in idx[k].values() if len(v) != 1)
    same_keys = keys == [tuple(r[c] for c in K) for r in tabs['s2']] == [tuple(r[c] for c in K) for r in tabs['s3']]
    out = []
    for kk in keys:
        v = [idx[s][kk][0]['value'] if kk in idx[s] else '' for s in ('s1', 's2', 's3')]
        nums = [fnum(x) for x in v]
        mean = repr(sum(nums) / 3.0) if all(x is not None for x in nums) else 'NA'
        out.append(list(kk) + v + [mean])
    with open(os.path.join(od, 'THREE_SEED_CL172_SUMMARY.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(list(K) + ['value_s1', 'value_s2', 'value_s3', 'mean_of_three']); w.writerows(out)
    prim = [r for r in out if r[3] == '' and r[4] in ('all', 'cross; n=10', 'cross')]
    md3 = md(['section', 'item', 'metric', 'stratum', 'stat', '种子 1', '种子 2', '种子 3', '三种子算术平均'],
             [[r[0], r[1], r[2], r[4], r[5], r[6], r[7], r[8], r[9]] for r in prim])
    info = {'rows': len(out), 'same_keys_all_three': same_keys, 'duplicate_keys': dup,
            'sources': {k: [os.path.relpath(p, T5), h(p)] for k, p in paths.items()}}
    return seed1_md, md3, info


if __name__ == '__main__':
    od = sys.argv[1]
    os.makedirs(od, exist_ok=True)
    s1, src1 = section1(od)
    s4, src4, roles = section4(od)
    s3a, s3b, info3 = section3(od)
    open(os.path.join(od, 't_sec1.md'), 'w', encoding='utf-8').write(s1 + '\n')
    open(os.path.join(od, 't_sec4.md'), 'w', encoding='utf-8').write(s4 + '\n')
    open(os.path.join(od, 't_sec3_seed1.md'), 'w', encoding='utf-8').write(s3a + '\n')
    open(os.path.join(od, 't_sec3_three.md'), 'w', encoding='utf-8').write(s3b + '\n')
    json.dump({'sec1_sources': src1, 'sec4_sources': src4, 'cl176_role_map': roles, 'sec3': info3},
              open(os.path.join(od, 'TABLE_SOURCES.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(json.dumps({'cl176_role_map': roles, 'sec3': {k: v for k, v in info3.items() if k != 'sources'}}, indent=1, ensure_ascii=False))
