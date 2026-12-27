# -*- coding: utf-8 -*-
"""Keyan 11, supplement W2. Descriptive tables in mm from approved aggregate files only.
No experiment, label, window-level row, server or sealed item is read. No new field
is added to any reader. Tabulation reuses paper23.project and paper24.tabulate.
Usage: python -B w2_tables_r2.py <T5 root> <output folder>
r2 supersedes w2_tables.py: one wording change in the Wayformer rows of the D_A table
(the commit gate reads the character for "only" as an untagged expectation). No number changes.
"""
import sys, json, csv, re
from math import fsum, floor, ceil
from pathlib import Path

SEEDS = (20261006, 20261007, 20261008)
SHORT = {'20261006': '06', '20261007': '07', '20261008': '08', 'mean': '合并',
         'pool': '合并', 'average': '平均'}
N_WOMD = 5858
EPS = 1e-9
LOG = []


def need(ok, msg):
    if not ok:
        raise SystemExit('CHECK FAILED: ' + msg)


def close(x, y, msg, eps=EPS):
    d = abs(x - y)
    LOG.append('%s\tabs_diff=%.3e\ttol=%.1e\t%s' % ('OK' if d <= eps else 'FAIL', d, eps, msg))
    need(d <= eps, '%s: %r vs %r' % (msg, x, y))


def text_of(path):
    return Path(path).read_text(encoding='utf-8-sig').replace('\r\n', '\n')


def table_of(path):
    rows = list(csv.reader(text_of(path).splitlines(), delimiter='\t'))
    head = rows[0]
    return [dict(zip(head, r)) for r in rows[1:]]


def ext_rows(text):
    rows = list(csv.reader(text.splitlines(), delimiter='\t'))
    head = rows[0]
    out = []
    for r in rows[1:]:
        d = dict(zip(head, r))
        for k in head[3:]:
            d[k] = float(d[k]) if d[k] != '' else None
        out.append(d)
    return head, out


def verified(path):
    """Mainline recomputation, used as a cross-check only (printed to 6 decimals)."""
    kv = re.compile(r'^([A-Za-z_]+)=(-?\d+(?:\.\d+)?)$')
    out = {}
    last = None
    for line in text_of(path).splitlines():
        t = line.split()
        if len(t) > 2 and t[0] in ('AB', 'WF') and t[1] in ('06', '07', '08', '06+07+08') and kv.match(t[2]):
            last = (t[0], t[1])
            out[last] = {m.group(1): float(m.group(2)) for m in map(kv.match, t[2:]) if m}
        elif line.startswith('per acted S') and last is not None:
            for m in map(kv.match, t):
                if m:
                    out[last]['acted_' + m.group(1)] = float(m.group(2))
            out[last]['veto'] = tuple(float(x) for x in t[-3:])
            last = None
        elif ' if veto exactly 25%' in line:
            out[(t[0], 'veto25')] = float(t[-1])
    return out


def fmt(x, signed=True):
    if x is None:
        return ''
    s = ('%+.3f' if signed else '%.3f') % x
    return s.replace('-', '\u2212')


def band(lo, hi):
    return '[%s, %s]' % (fmt(floor(lo * 1000) / 1000), fmt(ceil(hi * 1000) / 1000))


def main(t5, out):
    t5 = Path(t5)
    out = Path(out)
    need(out.is_dir(), 'output folder missing')
    sys.path[:0] = [str(t5 / 'cl1323_keyan10'), str(t5 / 'cl1324_keyan10')]
    import paper23
    import paper24
    need(paper24.p is paper23, 'paper modules')

    # ---------------------------------------------------------------- sources
    swings_text = text_of(t5 / 'cl1324_keyan10' / 'AUTOBOT_SWINGS.tsv')
    wf_line = [l for l in text_of(t5 / 'cl_mainline_next_after1328_20261218' / 'WF_SUMMARY_ONLY.txt').splitlines()
               if l.startswith('WF_SUMMARY_ONLY ')]
    need(len(wf_line) == 1, 'one Wayformer summary line')
    side = json.loads(wf_line[0][wf_line[0].index('{'):])
    disp = table_of(t5 / 'cl1303_keyan10_mainlines' / 'paper' / 'DISPLACEMENT.tsv')
    bands = table_of(t5 / 'cl1303_keyan10_mainlines' / 'paper' / 'BANDS.tsv')
    ab_main = table_of(t5 / 'cl1324_keyan10' / 'AUTOBOT_MAIN.tsv')
    ver = verified(t5 / 'cl_mainline_fable_2models_20261218' / 'VERIFIED.txt')

    # ---------------------------------------------------------------- existing tabulation logic
    lines = swings_text.splitlines()
    ab13 = '\n'.join('\t'.join(l.split('\t')[:13]) for l in lines) + '\n'
    ab_ext_text = paper24.tabulate(ab13)
    LOG.append('%s\tAutoBot paper24.tabulate text identical to stored AUTOBOT_SWINGS.tsv'
               % ('OK' if ab_ext_text == swings_text else 'DIFF'))
    head, ab = ext_rows(ab_ext_text)
    _, stored = ext_rows(swings_text)
    need(len(ab) == len(stored) == 4, 'AutoBot rows')
    for a, b in zip(ab, stored):
        for k in head[3:]:
            close(a[k], b[k], 'AutoBot %s %s retabulated vs stored' % (a['member'], k))
    wf_text = paper23.tsv(paper23.from_side('WF36', side))
    head2, wf = ext_rows(paper24.tabulate(wf_text))
    need(head2 == head and len(wf) == 4, 'Wayformer rows')
    for r in ab + wf:
        need((r['model'], r['dataset']) in (('AutoBot', 'WOMD'), ('Wayformer', 'WOMD')), 'cell')

    # ---------------------------------------------------------------- section 2 quantities
    order = []
    for r in ab + wf:
        d, hs, hn, p, q = (r[k] for k in ('W2_mm', 'h_S_mm', 'h_N_mm', 'p_mm', 'q_mm'))
        b = hn - hs
        a = d - b
        row = dict(model=r['model'], member=r['member'], W2=d, h_S=hs, h_N=hn, p=p, q=q,
                   net_avoid_b=b, net_improve_a=a, S_only_best=p, N6_only_best=p - a,
                   N6_only_worst=q, S_only_worst=q - b, forward=p + q, reverse=p + q - d, R=d - hn)
        tag = '%s %s ' % (r['model'], r['member'])
        for mine, theirs in (('net_improve_a', 'net_improve_mm'), ('net_avoid_b', 'net_avoid_mm'),
                             ('N6_only_best', 'cost_improve_mm'), ('S_only_worst', 'cost_avoid_mm'),
                             ('forward', 'N6_positive_mm'), ('reverse', 'N6_negative_mm'),
                             ('R', 'R_mm'), ('S_only_best', 'oracle_positive_mm')):
            close(row[mine], r[theirs], tag + mine + ' vs ' + theirs)
        close(row['forward'] - row['reverse'], d, tag + 'forward-reverse=W2')
        need(min(row['N6_only_best'], row['S_only_worst'], row['forward'], row['reverse']) >= -EPS, tag + 'sign')
        order.append(row)
    keys = [k for k in order[0] if k not in ('model', 'member')]
    for model in ('AutoBot', 'Wayformer'):
        rows = [r for r in order if r['model'] == model]
        need([r['member'] for r in rows] == [str(s) for s in SEEDS] + ['mean'], model + ' members')
        for k in keys:
            close(rows[3][k], fsum(r[k] for r in rows[:3]) / 3, '%s pooled %s = mean of seeds' % (model, k))

    vkey = {'AutoBot': 'AB', 'Wayformer': 'WF'}
    vmem = {'20261006': '06', '20261007': '07', '20261008': '08', 'mean': '06+07+08'}
    for r in order:
        v = ver[(vkey[r['model']], vmem[r['member']])]
        for mine, theirs in (('W2', 'D'), ('net_improve_a', 'a'), ('net_avoid_b', 'b'), ('h_S', 'hs'),
                             ('h_N', 'hn'), ('p', 'p'), ('q', 'q'), ('N6_only_best', 'ci'),
                             ('S_only_worst', 'ca'), ('R', 'R'), ('forward', 'Dp'), ('reverse', 'Dm')):
            close(r[mine], v[theirs], '%s %s %s vs VERIFIED %s' % (r['model'], r['member'], mine, theirs), 6e-7)

    # ---------------------------------------------------------------- appendix: execution rate, fallback algebra
    acted = {}
    for r in disp:
        if r['域'] == 'WOMD' and r['对比'] == 'S-N6' and r['系统'] in vmem:
            acted[('AutoBot', r['系统'])] = int(r['S出手A数'])
    for seed, counts in side['support']:
        need(len(counts) == 3 and sum(counts) == N_WOMD == side['gates'][str(seed)]['n'], 'Wayformer support')
        acted[('Wayformer', str(seed))] = counts[2]
    need(len(acted) == 6, 'six execution counts')
    w4 = {}
    for r in ab_main:
        if r['域'] == 'WOMD' and r['对照'] == 'W4':
            w4[('AutoBot', 'mean' if r['种子'] == 'pool' else r['种子'])] = float(r['点值_mm'])
    for c in side['core']:
        if c[:3] == ['WF', 'F0-36', 'mm'] and c[4] == 'W4':
            w4[('Wayformer', 'mean' if len(c[3]) > 1 else str(c[3][0]))] = c[5]
    need(len(w4) == 8, 'eight W4 points')
    appendix = []
    for r in order:
        key = (r['model'], r['member'])
        if r['member'] == 'mean':
            n_acted = sum(acted[(r['model'], str(s))] for s in SEEDS)
            rate = n_acted / (3 * N_WOMD)
        else:
            n_acted = acted[key]
            rate = n_acted / N_WOMD
        gain_n = w4[key] + r['h_N']
        row = dict(model=r['model'], member=r['member'], acted=n_acted, rate=rate,
                   p_per_acted=r['p'] / rate, S_only_worst_per_acted=r['S_only_worst'] / rate,
                   W4=w4[key], N6_gain_total=gain_n)
        for f in (0., .05, .10):
            row['breakeven_r_pct_f%02d' % round(100 * f)] = 100 * (r['W2'] + f * gain_n) / r['h_N']
        row['N6_only_r25_f05'] = r['W2'] - .25 * r['h_N'] + .05 * gain_n
        row['both_r25_f05'] = r['W2'] - .25 * r['net_avoid_b'] - .05 * r['net_improve_a']
        v = ver[(vkey[r['model']], vmem[r['member']])]
        tag = '%s %s ' % key
        if 's' in v:
            close(rate, v['s'], tag + 'execution rate vs VERIFIED s', 6e-7)
        close(row['p_per_acted'], v['acted_p'], tag + 'p per acted vs VERIFIED', 6e-7)
        close(row['S_only_worst_per_acted'], v['acted_ca'], tag + 'S only worst per acted vs VERIFIED', 6e-7)
        close(gain_n, v['yp'], tag + 'W4+hN vs VERIFIED yp', 6e-7)
        for f, u in zip((0, 5, 10), v['veto']):
            close(row['breakeven_r_pct_f%02d' % f], u, tag + 'break-even r at f=%d%% vs VERIFIED' % f, 6e-6)
        if r['member'] == 'mean':
            close(row['N6_only_r25_f05'], ver[(vkey[r['model']], 'veto25')], tag + 'r=25%, f=5% vs VERIFIED')
        appendix.append(row)

    # ---------------------------------------------------------------- section 1: existing D_A
    da = []
    w2_ab = {r['member']: r['W2'] for r in order if r['model'] == 'AutoBot'}
    womd = {r['系统']: r for r in disp if r['域'] == 'WOMD' and r['对比'] == 'S-N6'}
    need(set(womd) == set(vmem) - {'mean'} | {'pool'}, 'WOMD S-N6 rows')
    bw = {r['系统']: r for r in bands if r['域'] == 'WOMD' and r['读数'] == 'C_A S-N6'}
    for name in [str(s) for s in SEEDS] + ['pool']:
        r = womd[name]
        on = float(r['出手部分净贡献'])
        d = w2_ab['mean' if name == 'pool' else name]
        off = d - on
        v = ver[('AB', vmem['mean' if name == 'pool' else name])]
        close(on, v['on'], 'AutoBot WOMD %s D_A vs VERIFIED on' % name, 6e-7)
        close(off, v['off'], 'AutoBot WOMD %s D_off vs VERIFIED off' % name, 6e-7)
        if name == 'pool':
            close(d, float(r['全体净']), 'AutoBot WOMD pool W2: DISPLACEMENT vs SWINGS')
            close(off, float(r['A外贡献']), 'AutoBot WOMD pool D_off = W2 - D_A')
            close(on, fsum(x['D_A'] for x in da) / 3, 'AutoBot WOMD pool D_A = mean of seeds')
        b = bw[name]
        close(float(b['mm']), on, 'AutoBot WOMD %s band point' % name)
        da.append(dict(cell='AutoBot WOMD', member=name, W2=d, D_A=on, D_off=off,
                       band1=b['带1'], lo1=float(b['下1']), hi1=float(b['上1']), band2='', lo2=None, hi2=None,
                       mark='沿用旧值'))
    held = {}
    for r in disp:
        if r['域'] == 'nuPlan held-out' and r['对比'] == 'S-N6':
            cur = (float(r['全体净']), float(r['出手部分净贡献']), float(r['A外贡献']))
            need(held.setdefault(r['系统'], cur) == cur, 'two distance groupings agree on the totals')
    bh = {r['系统']: r for r in bands if r['域'] == 'nuPlan held-out' and r['读数'] == 'C_x'}
    first = len(da)
    for name in [str(s) for s in SEEDS] + ['average']:
        d, on, off = held[name]
        close(d - on, off, 'AutoBot held-out %s D_off = W2 - D_A' % name)
        if name == 'average':
            for i, val in enumerate((d, on, off)):
                close(val, fsum(held[str(s)][i] for s in SEEDS) / 3, 'AutoBot held-out average col %d' % i)
        b = bh[name]
        close(float(b['mm']), on, 'AutoBot held-out %s band point' % name)
        da.append(dict(cell='AutoBot nuPlan 留出', member=name, W2=d, D_A=on, D_off=off,
                       band1=b['带1'], lo1=float(b['下1']), hi1=float(b['上1']),
                       band2=b['带2'], lo2=float(b['下2']), hi2=float(b['上2']), mark='沿用旧值'))
    need(len(da) - first == 4, 'held-out rows')
    for r in order:
        if r['model'] == 'Wayformer':
            v = ver[('WF', vmem[r['member']])]
            need(v['low_A'] <= v['high_A'], 'bound order')
            # Algebraic bound W2-q <= D_A <= W2+(p-a); not an interval estimate.
            close(r['W2'] - r['q'], v['low_A'], 'Wayformer %s lower bound' % r['member'], 6e-7)
            close(r['W2'] + r['N6_only_best'], v['high_A'], 'Wayformer %s upper bound' % r['member'], 6e-7)
            da.append(dict(cell='Wayformer WOMD', member=r['member'], W2=r['W2'], D_A=None, D_off=None,
                           band1='代数界', lo1=r['W2'] - r['q'], hi1=r['W2'] + r['N6_only_best'],
                           band2='', lo2=None, hi2=None, mark='缺值'))

    # ---------------------------------------------------------------- outputs (exclusive create)
    def write(name, text):
        with open(out / name, 'x', encoding='utf-8', newline='\n') as f:
            f.write(text)

    def tsv(rows):
        cols = list(rows[0])
        return '\n'.join(['\t'.join(cols)] + ['\t'.join('' if r[c] is None else str(r[c]) for c in cols)
                                               for r in rows]) + '\n'
    write('W2_ORDERING_WOMD.tsv', tsv(order))
    write('APPENDIX_WOMD.tsv', tsv(appendix))
    write('DA_EXISTING.tsv', tsv(da))
    write('WF_PAPER24.tsv', paper24.tabulate(wf_text))

    def md(headers, rows):
        return '\n'.join(['| ' + ' | '.join(headers) + ' |',
                          '|' + '|'.join(['---'] + ['---:'] * (len(headers) - 1)) + '|'] +
                         ['| ' + ' | '.join(r) + ' |' for r in rows]) + '\n'
    who = lambda r: '%s %s' % (r['model'], SHORT[r['member']])
    frag = []
    frag.append('<!--T2A-->\n' + md(
        ['模型与成员', 'W2', 'hS', 'hN', 'p', 'q', '净少损失 b', '净多改善 a', 'R'],
        [[who(r), fmt(r['W2']), fmt(r['h_S'], 0), fmt(r['h_N'], 0), fmt(r['p'], 0), fmt(r['q'], 0),
          fmt(r['net_avoid_b']), fmt(r['net_improve_a']), fmt(r['R'])] for r in order]))
    frag.append('<!--T2B-->\n' + md(
        ['模型与成员', 'S 独优 p', 'N6 独优 p−a', 'N6 独劣 q', 'S 独劣 q−b', '正向贡献 p+q', '反向损失 p+q−W2'],
        [[who(r)] + [fmt(r[k], 0) for k in ('S_only_best', 'N6_only_best', 'N6_only_worst', 'S_only_worst',
                                            'forward', 'reverse')] for r in order]))
    rows = []
    for r in da:
        if r['D_A'] is None:
            b = '代数界 ' + band(r['lo1'], r['hi1']) + '，非实测，非置信带'
        else:
            b = r['band1'] + ' ' + band(r['lo1'], r['hi1'])
            if r['band2']:
                b += '；' + r['band2'] + ' ' + band(r['lo2'], r['hi2'])
        rows.append([r['cell'] + ' ' + SHORT[r['member']], fmt(r['W2']), fmt(r['D_A']), fmt(r['D_off']), b, r['mark']])
    frag.append('<!--T1-->\n' + md(['格与成员', 'W2', 'D_A（S 出手窗）', 'D_未出手', 'D_A 的原带（端点向外舍入）', '标记'], rows))
    frag.append('<!--T3-->\n' + md(
        ['模型与成员', '出手记录数', '出手率', 'p÷出手率', 'S 独劣÷出手率', 'f=0 追平所需 r', 'f=5%', 'f=10%'],
        [[who(r), '{:,}'.format(r['acted']), '%.2f%%' % (100 * r['rate']), fmt(r['p_per_acted'], 0),
          fmt(r['S_only_worst_per_acted'], 0)] +
         [('%.2f%%' % r['breakeven_r_pct_f%02d' % f]).replace('-', '\u2212') for f in (0, 5, 10)] for r in appendix]))
    frag.append('<!--T3B-->\n' + md(
        ['合并值，r=25%、f=5%', '只给 N6 回退', '双方同比例'],
        [[r['model'], fmt(r['N6_only_r25_f05']), fmt(r['both_r25_f05'])] for r in appendix if r['member'] == 'mean']))
    write('FRAGMENTS.md', '\n'.join(frag))
    fails = sum(1 for l in LOG if l.startswith('FAIL'))
    write('CHECKS.txt', '\n'.join(LOG) + '\nchecks=%d failed=%d\n' % (len(LOG), fails))
    print('checks=%d failed=%d' % (len(LOG), fails))
    print([l for l in LOG if not l.startswith('OK')])


if __name__ == '__main__':
    need(len(sys.argv) == 3, 'usage')
    main(sys.argv[1], sys.argv[2])
