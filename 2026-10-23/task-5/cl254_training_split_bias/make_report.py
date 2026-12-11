"""make_report.py [--dry]: renders the tables of REPORT_CL254.md from the aggregate JSON files (no data access, no model).

Reads results/train/{SUMMARY_TRAIN,TR_TABLES,INVENTORY,REVERSE}.json, results/dev/{SUMMARY_DEV,RUN_CHECKS,DEV_TABLE}.json and
results/pack/PATHCHECK.json; replaces the @@NAME@@ markers of report_template.md; writes REPORT_CL254.md (LF).
The only arithmetic done here is on reported aggregates: ratios (spec 3 ratio table, 6.2 A, 6.3 item 2), differences
(6.3 item 1), s = HSM - median and s / m (6.3 item 3), and the threshold comparisons of spec section 6.
"""
import json
import math
import os
import sys

H = os.path.dirname(os.path.abspath(__file__))
DRY = '--dry' in sys.argv
SYS = ('20261006', '20261007', '20261008')
SYSAVG = ('average',) + SYS
P3 = ('static', 'mid', 'high')
P3CN = {'static': '静止', 'mid': '中速', 'high': '高速'}
A0 = ('dec', 'flat', 'acc')
CELLS = ['P3=%s' % l for l in P3] + ['P3=%s|a0=%s' % (l, a) for l in P3 for a in A0]
TN = ('t10', 't20', 't30')
DEVP = ('DEV-pass', 'DEV-exempt', 'DEV-all')


def J(*p):
    return json.load(open(os.path.join(H, *p), encoding='utf-8'))


TR = J('results', 'train', 'SUMMARY_TRAIN.json')
TB = J('results', 'train', 'TR_TABLES.json')
INV = J('results', 'train', 'INVENTORY.json')
PCK = J('results', 'pack', 'PATHCHECK.json')
if DRY:
    DVF = J('results', 'dry', 'SUMMARY_DEV_dry.json'); CK = J('results', 'dry', 'RUN_CHECKS_dry.json')
    DT = J('results', 'dry', 'DEV_TABLE_dry.json'); RV = None
else:
    DVF = J('results', 'dev', 'SUMMARY_DEV.json'); CK = J('results', 'dev', 'RUN_CHECKS.json')
    DT = J('results', 'dev', 'DEV_TABLE.json'); RV = J('results', 'train', 'REVERSE.json')
DV = DVF['results']


def num(x, nd):
    if x is None or isinstance(x, str) or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))):
        return '—'
    return ('%.' + str(nd) + 'f') % x


def m4(x):
    return num(x, 4)


def mm(x):
    return num(x, 2)


def n_(x):
    return '—' if x is None else '{:,}'.format(int(round(x)))


def band(q, f=mm):
    b = q.get('band') or {}
    if not b.get('usable'):
        return '%s（带不可用）' % f(q['value'])
    return '%s [%s, %s]' % (f(q['value']), f(b['low']), f(b['high']))


def tab(head, rows):
    out = ['| ' + ' | '.join(head) + ' |', '|' + '|'.join(['---'] * len(head)) + '|']
    out += ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in rows]
    return '\n'.join(out)


def cellname(c):
    p = c.split('|')
    l = P3CN[p[0][3:]]
    return l if len(p) == 1 else '%s × %s' % (l, {'dec': '减速', 'flat': '平稳', 'acc': '加速'}[p[1][3:]])


def sysname(s):
    return '三系统平均' if s == 'average' else s


OUT = {}

# ------------------------------------------------------------------ T1
blk = []
for tn in TN:
    rows = []
    for pop in ('TR',) + DEVP:
        for c in CELLS:
            w = (TR['T1'][c] if pop == 'TR' else DV['T1'][pop][c])[tn]['window']
            if pop != 'TR' and 0 < w.get('n', 0) <= 4:      # tiny dev cell: the quantiles would pin down every single window
                rows.append([pop, cellname(c), n_(w.get('n')), m4(w.get('mean')), m4(w.get('median'))] + ['未列'] * 4 +
                            [num(w.get('near'), 4), '未列'])
                continue
            rows.append([pop, cellname(c), n_(w.get('n')), m4(w.get('mean')), m4(w.get('median')), m4(w.get('q10')), m4(w.get('q25')),
                         m4(w.get('q75')), m4(w.get('q90')), num(w.get('near'), 4), m4(w.get('hsm'))])
    blk.append('**u_x，t = %s 帧（m；窗口等权）**\n\n' % tn[1:] +
               tab(['总体', '层', '窗口数', '均值', '中位数', 'q10', 'q25', 'q75', 'q90', 'u_x 绝对值 < 0.1 m 的比例', 'HSM'], rows))
rows = []
for pop in ('DEV-pass', 'DEV-all'):
    for c in CELLS:
        e = DV['T1'][pop][c]['t30']
        if 'mean3' not in e:
            rows.append([pop, cellname(c), n_(e['window'].get('n')), '—', '—', '—', '—']); continue
        q = e['mean3']; b = q.get('band') or {}
        rows.append([pop, cellname(c), n_(q.get('n_windows')), m4(q['value']), m4(b.get('low')) if b.get('usable') else '带不可用',
                     m4(b.get('high')) if b.get('usable') else '带不可用', n_(q.get('n_days'))])
blk.append('**u_x(t = 30) 的三级加权均值与名义 98.75% 日级带（m）**\n\n' +
           tab(['总体', '层', '窗口数', '三级均值', '带下端', '带上端', '天数'], rows))
OUT['T1'] = '\n\n'.join(blk)


# ------------------------------------------------------------------ T2
def t2src(pop, s, src):
    if pop == 'TR':
        return TR['T2']['cv'] if src == 'cv' else TR['T2'][s][src]
    return DV['T2'][s][pop][src]


def t2table(s, src):
    rows = []
    for pop in ('TR',) + DEVP:
        d = t2src(pop, s, src)
        for c in CELLS:
            r = [pop, cellname(c), n_(d[c]['x|t10']['window'].get('n'))]
            for st in ('mean', 'median'):
                for cn in ('x', 'y'):
                    for tn in TN:
                        r.append(m4(d[c]['%s|%s' % (cn, tn)]['window'].get(st)))
            rows.append(r)
    head = ['总体', '层', '窗口数'] + ['%s %s(%s)' % (st, cn, tn[1:]) for st in ('均值', '中位数') for cn in ('x', 'y') for tn in TN]
    return tab(head, rows)


def t2mean3(s, src):
    rows = []
    for pop in DEVP:
        d = t2src(pop, s, src)
        for c in CELLS:
            rows.append([pop, cellname(c), n_(d[c]['x|t10']['window'].get('n'))] +
                        [m4(d[c]['%s|%s' % (cn, tn)]['window'].get('mean3')) for cn in ('x', 'y') for tn in TN])
    return tab(['总体', '层', '窗口数'] + ['三级均值 %s(%s)' % (cn, tn[1:]) for cn in ('x', 'y') for tn in TN], rows)


SRCN = {'top1': 'Top-1 的 e', 'mix': '混合均值的 e_mix', 'cv': '常速度外推的 −u'}
blk = []
for src in ('top1', 'mix'):
    blk.append('**%s，三系统平均（m；窗口等权）**\n\n%s' % (SRCN[src], t2table('average', src)))
    blk.append('**%s，三系统平均，dev 的三级加权均值（m）**\n\n%s' % (SRCN[src], t2mean3('average', src)))
blk.append('**%s（m；窗口等权；与系统无关）**\n\n%s' % (SRCN['cv'], t2table('average', 'cv')))
blk.append('**%s，dev 的三级加权均值（m）**\n\n%s' % (SRCN['cv'], t2mean3('average', 'cv')))
OUT['T2_AVG'] = '\n\n'.join(blk)
blk = []
for s in SYS:
    for src in ('top1', 'mix'):
        blk.append('**%s，系统 %s（m；窗口等权）**\n\n%s' % (SRCN[src], s, t2table(s, src)))
        blk.append('**%s，系统 %s，dev 的三级加权均值（m）**\n\n%s' % (SRCN[src], s, t2mean3(s, src)))
OUT['T2_SYS'] = '\n\n'.join(blk)

rows = []
for s in SYSAVG:
    r = [sysname(s), 'TR'] + [mm(TR['T2'][s]['ade']['P3=%s' % l]['window']['mean']) for l in P3] + ['—'] * 3
    rows.append(r)
    for pop in DEVP:
        a = DV['T2'][s][pop]['ade']
        rows.append([sysname(s), pop] + [mm(a['P3=%s' % l]['window'].get('mean')) for l in P3] + [mm(a['P3=%s' % l]['window'].get('mean3')) for l in P3])
OUT['ADE'] = tab(['系统', '总体'] + ['%s层 窗口等权均值' % P3CN[l] for l in P3] + ['%s层 三级均值' % P3CN[l] for l in P3], rows)


def ratio(a, b):
    if a is None or b is None or b == 0 or (isinstance(b, float) and math.isnan(b)) or (isinstance(a, float) and math.isnan(a)):
        return None
    return a / b


rows = []
RAT = {}
for s in SYSAVG:
    for l in P3:
        t = TR['T2'][s]['top1']['P3=%s' % l]['x|t30']['window']
        d = DV['T2'][s]['DEV-pass']['top1']['P3=%s' % l]['x|t30']['window']
        RAT[(s, l)] = (ratio(t['mean'], d['mean']), ratio(t['median'], d['median']))
        rows.append([sysname(s), P3CN[l], m4(t['mean']), m4(d['mean']), num(RAT[(s, l)][0], 3), m4(t['median']), m4(d['median']), num(RAT[(s, l)][1], 3)])
OUT['RATIO'] = tab(['系统', '层', 'TR 均值（m）', 'DEV-pass 均值（m）', '均值之比 TR ÷ DEV-pass', 'TR 中位数（m）', 'DEV-pass 中位数（m）',
                    '中位数之比 TR ÷ DEV-pass'], rows)

# ------------------------------------------------------------------ T3
GS = ('G_T10', 'G_T3', 'G_dev10')


def t3(s):
    return DV['T3']['average'] if s == 'average' else DV['T3']['systems'][s]


OUT['T3_U'] = tab(['系统', 'U(G_T10)', 'U(G_T3)', 'U(G_dev10)'],
                  [[sysname(s)] + [band(t3(s)['U']['U|' + g]) for g in GS] for s in SYSAVG])
OUT['T3_PAIRS'] = tab(['系统', 'G_T10 − G_dev10', 'G_T3 − G_dev10'],
                      [[sysname(s), band(t3(s)['pairs']['G_T10 - G_dev10']), band(t3(s)['pairs']['G_T3 - G_dev10'])] for s in SYSAVG])
CELL6 = ['P3=%s|%s' % (l, c) for l in P3 for c in ('DEV-pass', 'DEV-exempt')]
blk = []
for g in GS:
    rows = []
    for s in SYSAVG:
        vals = [t3(s)['cells']['%s|%s' % (g, c)]['value'] for c in CELL6]
        rows.append([sysname(s)] + [mm(v) for v in vals] + [num(math.fsum(vals), 4), num(t3(s)['U']['U|' + g]['value'], 4)])
    blk.append('**%s 的 6 格零扩展贡献（mm）**\n\n' % g +
               tab(['系统'] + ['%s × %s' % (P3CN[c.split('|')[0][3:]], c.split('|')[1]) for c in CELL6] + ['6 格之和', '总量 U'], rows))
rows = []
for g in GS:
    for c in CELL6:
        q = t3('average')['cells']['%s|%s' % (g, c)]
        rows.append([g, '%s × %s' % (P3CN[c.split('|')[0][3:]], c.split('|')[1]), band(q)])
blk.append('**三系统平均的 6 格贡献与带（mm）**\n\n' + tab(['量', '格', '贡献 [带]'], rows))
OUT['T3_CELLS'] = '\n\n'.join(blk)

blk = []
for s in SYS:
    t10 = TB['systems'][s]['T10']; d10 = DT['systems'][s]['DEV10_all_replaceable']
    per = CK['systems'][s]['dev_windows_per_T10_layer']
    rows = []
    for k in range(10):
        lo = '−∞' if k == 0 else num(t10['cuts'][k - 1], 4)
        hi = '+∞' if k == 9 else num(t10['cuts'][k], 4)
        dlo = '−∞' if k == 0 else num(d10['cuts'][k - 1], 4)
        dhi = '+∞' if k == 9 else num(d10['cuts'][k], 4)
        tt = t10['table'].get(str(k)); dd = d10['table'].get(str(k))
        rows.append([k, '%s – %s' % (lo, hi), n_(t10['count'].get(str(k))), m4(tt[29][0]) if tt else '—', m4(tt[29][1]) if tt else '—', n_(per[k]),
                     '%s – %s' % (dlo, dhi), n_(d10['count'].get(str(k))), m4(dd[29][0]) if dd else '—', m4(dd[29][1]) if dd else '—'])
    blk.append('**系统 %s：表 T10 与 dev 一次拟合的 P10 表，t = 30（m）**\n\n' % s +
               tab(['层', 'T10 的 v0 区间（m/s）', 'TR 条数', 'T10 x(30)', 'T10 y(30)', '落入该层的 dev 窗口数', 'dev 表的 v0 区间（m/s）',
                    'dev 可替换窗口数', 'dev 表 x(30)', 'dev 表 y(30)'], rows))
rows = []
for s in SYS:
    t3t = TB['systems'][s]['T3']
    rows.append([s] + [n_(t3t['count'][str(k)]) for k in range(3)] + [m4(t3t['table'][str(k)][29][0]) for k in range(3)] +
                [m4(t3t['table'][str(k)][29][1]) for k in range(3)])
blk.append('**表 T3（TR，P3 层），t = 30（m）**\n\n' +
           tab(['系统'] + ['%s层 TR 条数' % P3CN[l] for l in P3] + ['%s层 x(30)' % P3CN[l] for l in P3] + ['%s层 y(30)' % P3CN[l] for l in P3], rows))
OUT['T3_TABLES'] = '\n\n'.join(blk)

own = TR['T3_TR']['T10_on_TR']
rows = []
for s in SYSAVG:
    o = own[s]
    r = [sysname(s), mm(o['all']['window']['mean'])] + [mm(o['P3=%s' % l]['window']['mean']) for l in P3]
    if RV and RV.get('status') == 'ok':
        v = RV['average'] if s == 'average' else RV['systems'][s]
        r += [mm(v['all']['window']['mean'])] + [mm(v['P3=%s' % l]['window']['mean']) for l in P3] + [n_(v['missing_layer_records'])]
    else:
        r += ['—'] * 5
    rows.append(r)
OUT['REVERSE'] = tab(['系统', 'TR 自己的表 T10 用回 TR：全部'] + ['同左：%s层' % P3CN[l] for l in P3] + ['dev 一次拟合的 P10 表用到 TR：全部'] +
                     ['同左：%s层' % P3CN[l] for l in P3] + ['找不到层的记录数'], rows)

# ------------------------------------------------------------------ summary (spec section 6)
ET = DV['E_T']
CASE = {'jia': '甲', 'yi': '乙', 'bing': '丙', 'band not usable': '带不可用'}[ET['case_6_1']]
avg = t3('average')
rows = [['E_T = U(G_T10)，三系统平均（mm）', '%s [%s, %s]' % (mm(ET['value']), mm(ET['band_low']), mm(ET['band_high']))],
        ['T_half（mm）', '6.83'],
        ['6.1 的情形', CASE],
        ['U(G_T3)，三系统平均（mm）', band(avg['U']['U|G_T3'])],
        ['U(G_dev10)，三系统平均（mm）', band(avg['U']['U|G_dev10'])],
        ['G_T10 − G_dev10（mm）', band(avg['pairs']['G_T10 - G_dev10'])],
        ['G_T3 − G_dev10（mm）', band(avg['pairs']['G_T3 - G_dev10'])]]
OUT['SUM_MAIN'] = tab(['量', '数值 [名义 98.75% 日级带]'], rows)
rows = []
for c in CELL6:
    rows.append(['%s × %s' % (P3CN[c.split('|')[0][3:]], c.split('|')[1])] + [mm(avg['cells']['%s|%s' % (g, c)]['value']) for g in GS])
rows.append(['6 格之和'] + [mm(math.fsum(avg['cells']['%s|%s' % (g, c)]['value'] for c in CELL6)) for g in GS])
rows.append(['总量 U'] + [mm(avg['U']['U|' + g]['value']) for g in GS])
OUT['SUM_CELLS'] = tab(['格（三系统平均，mm）', 'G_T10', 'G_T3', 'G_dev10'], rows)
EX = ['P3=%s|DEV-exempt' % l for l in P3]; PS = ['P3=%s|DEV-pass' % l for l in P3]
cv_ = lambda g, cs: math.fsum(avg['cells']['%s|%s' % (g, c)]['value'] for c in cs)  # noqa: E731
OUT['SUM_EXEMPT'] = tab(['量（三系统平均，mm）', 'G_T10', 'G_T3', 'G_dev10'],
                        [['DEV-pass 三格之和'] + [mm(cv_(g, PS)) for g in GS], ['DEV-exempt 三格之和'] + [mm(cv_(g, EX)) for g in GS],
                         ['其中 静止 × DEV-exempt'] + [mm(avg['cells']['%s|P3=static|DEV-exempt' % g]['value']) for g in GS]])

# 6.2
tr_a = TR['T2']['average']['ade']['P3=high']['window']['mean']; dv_a = DV['T2']['average']['DEV-pass']['ade']['P3=high']['window']['mean']
A = tr_a / dv_a
As = [TR['T2'][s]['ade']['P3=high']['window']['mean'] / DV['T2'][s]['DEV-pass']['ade']['P3=high']['window']['mean'] for s in SYS]
OUT['SUM_A'] = tab(['量', '数值'],
                   [['TR 高速层 Top-1 ADE 均值，三系统平均（mm）', mm(tr_a)], ['DEV-pass 高速层 Top-1 ADE 均值，三系统平均（mm，窗口等权）', mm(dv_a)],
                    ['A = 两个三系统平均之比', num(A, 4)], ['各系统的比值（%s）' % ' / '.join(SYS), ' / '.join(num(a, 4) for a in As)],
                    ['三个比值的平均', num(sum(As) / 3, 4)],
                    ['A < 0.7？', '是 → 记为"训练内误差明显更小"' if A < 0.7 else '否 → 不记"训练内误差明显更小"']])
# 6.3 item 1
rows = []
for l in ('mid', 'high'):
    t = TR['T1']['P3=%s' % l]['t30']['window']['mean']
    q = DV['T1']['DEV-pass']['P3=%s' % l]['t30']['mean3']; b = q['band']
    dw = DV['T1']['DEV-pass']['P3=%s' % l]['t30']['window']['mean']
    if not b.get('usable'):
        verdict = '带不可用'
    else:
        verdict = '未见偏移' if b['low'] <= t <= b['high'] else '有偏移'
    rows.append([P3CN[l], m4(t), m4(q['value']), '[%s, %s]' % (m4(b.get('low')), m4(b.get('high'))), m4(t - q['value']), m4(dw), m4(t - dw), verdict])
OUT['SUM_SHIFT'] = tab(['层', 'TR 的 u_x(30) 均值（m，窗口等权）', 'DEV-pass 三级均值（m）', 'DEV-pass 的带（m）', 'TR − DEV-pass 三级均值（m）',
                        'DEV-pass 窗口等权均值（m）', 'TR − DEV-pass 窗口等权均值（m）', '判定'], rows)
st =[[p] + [x(((TR['T1'] if p == 'TR' else DV['T1'][p])['P3=static']['t30']['window']).get(k)) for k, x in
             (('n', n_), ('mean', m4), ('median', m4), ('hsm', m4))] for p in ('TR', 'DEV-pass', 'DEV-exempt', 'DEV-all')]
OUT['SUM_STATIC'] = tab(['总体（静止层，u_x(30)，m）', '窗口数', '均值', '中位数', 'HSM'], st)
# 6.3 item 2
rows = []
for l in P3:
    t = TR['T2']['average']['top1']['P3=%s' % l]['x|t30']['window']; d = DV['T2']['average']['DEV-pass']['top1']['P3=%s' % l]['x|t30']['window']
    r_ = RAT[('average', l)][0]
    if l == 'high':
        v = '≥ 0.5 → "偏差在训练集上存在，达到 dev 的一半以上"' if (r_ is not None and r_ >= 0.5) else '< 0.5 → "训练集上不到一半"'
    else:
        v = '只作描述'
    rows.append([P3CN[l], m4(t['mean']), m4(d['mean']), num(r_, 4), ' / '.join(num(RAT[(s, l)][0], 4) for s in SYS), v])
OUT['SUM_BIAS'] = tab(['层', 'TR 的 e_x(30) 均值（m，三系统平均）', 'DEV-pass 的 e_x(30) 均值（m，三系统平均，窗口等权）', '比值 TR ÷ DEV-pass',
                       '各系统的比值', '读法'], rows)
# 6.3 item 3
w = TR['T1']['P3=high']['t30']['window']
s_ = w['hsm'] - w['median']
m_ = TR['T2']['average']['top1']['P3=high']['x|t30']['window']['median']
sm = s_ / m_ if m_ != 0 else None
same = (s_ > 0) == (m_ > 0) and s_ != 0 and m_ != 0
ok9 = bool(same and sm is not None and 0.5 <= sm <= 2)
OUT['SUM_H9'] = tab(['量（TR，高速层）', '数值'],
                    [['HSM(u_x(30))（m）', m4(w['hsm'])], ['中位数(u_x(30))（m）', m4(w['median'])], ['s = HSM − 中位数（m）', m4(s_)],
                     ['m = Top-1 的 e_x(30) 的中位数，三系统平均（m）', m4(m_)],
                     ['各系统的 m（%s）' % ' / '.join(SYS), ' / '.join(m4(TR['T2'][s]['top1']['P3=high']['x|t30']['window']['median']) for s in SYS)],
                     ['s 与 m 同号？', '是' if same else '否'], ['s ÷ m', num(sm, 4)],
                     ['判定', '"高速层与 H9 相容"' if ok9 else '"高速层的中位数偏差不能由位移分布的偏斜解释，H9 在高速层不成立"']])
ws = DV['T1']['DEV-all']['P3=static']['t30']['window']
oks = bool(abs(ws['median']) < 0.05 and abs(ws['hsm']) < 0.05 and ws['mean'] > 0)
OUT['SUM_H9S'] = tab(['量（DEV-all，静止层，u_x(30)，窗口等权）', '数值'],
                     [['窗口数', n_(ws['n'])], ['中位数（m）', num(ws['median'], 6)], ['HSM（m）', num(ws['hsm'], 6)], ['均值（m）', num(ws['mean'], 6)],
                      ['中位数与 HSM 的绝对值都 < 0.05 m 且均值 > 0？', '是 → "静止层与 H9 相容"' if oks else '否 → "静止层与 H9 不相容"']])

# ------------------------------------------------------------------ inventory, checks
rows = [[r['root_id'].replace('train-s02-', ''), n_(r['records']), '是' if r['records_equal_h_count'] else '否', n_(r['ego_records']),
         n_(r['ego_hist_19_20_invalid']), n_(r['ego_track_index_nonzero'])] for r in INV['roots']]
rows.append(['合计', n_(INV['total']['records']), '', n_(INV['total']['ego']), n_(INV['total']['hist_fail']), n_(INV['total']['ti_nonzero'])])
OUT['INV'] = tab(['根目录', '记录数', '等于 h_count', 'ego 记录', '第 19、20 帧无效', 'track_index ≠ 0'], rows)
cr = {c['root_id']: c for c in TR['counts']['roots']}
rows = [[r['root_id'].replace('train-s02-', ''), n_(cr[r['root_id']]['ego']), n_(cr[r['root_id']]['fail_future30']), n_(cr[r['root_id']]['fail_hist1920']),
         n_(cr[r['root_id']]['fail_both']), n_(cr[r['root_id']]['included']), num(cr[r['root_id']]['seconds'], 0)] for r in INV['roots']]
t = TR['counts']['total']
rows.append(['合计', n_(t['ego']), n_(t['fail_future30']), n_(t['fail_hist1920']), n_(t['fail_both']), n_(t['included']), ''])
OUT['TRCOUNT'] = tab(['根目录', 'ego 记录', '未来 30 帧不全有效', '第 19、20 帧无效', '两条都不满足', '入选（TR）', '用时（s）'], rows)
c = TR['counts']; dc = DV['counts']
rows = []
for pop in ('TR',) + DEVP:
    src = c if pop == 'TR' else dc[pop]
    rows.append([pop, n_(src['TR'] if pop == 'TR' else src['n'])] + [n_(src['P3'][l]) for l in P3] +
                [n_(src['P3xA0']['P3=%s|a0=%s' % (l, a)]) for l in P3 for a in A0] + [n_(sum(src['P3_a0_not_estimable'].values()))])
OUT['COUNTS'] = tab(['总体', '窗口数'] + [P3CN[l] for l in P3] + ['%s×%s' % (P3CN[l], {'dec': '减', 'flat': '平', 'acc': '加'}[a]) for l in P3 for a in A0] +
                    ['a0 不可估'], rows)
rows = []
for s in SYS:
    k = CK['systems'][s]; g = k['truth_gate']
    rows.append([s, '是' if k['G_dev10_vs_CL244_bitwise'] else '否', repr(k['G_dev10_vs_CL244_max_abs_diff']), n_(k['etilde_empty_layer_fallbacks']),
                 n_(k['missing_layer_windows']['T10']), n_(k['missing_layer_windows']['T3']),
                 ' / '.join('%.1e' % k['six_cells_sum_minus_total_abs_mm'][g_] for g_ in GS), '是' if k['truth_identical_to_first'] else '否',
                 num(k['read_seconds'], 0), '`%s`' % json.dumps(g, ensure_ascii=False)])
OUT['DEVCHECK'] = tab(['系统', 'G_dev10 与 CL244 逐位相同', '最大绝对差（mm）', '空层回退次数', 'T10 找不到层的窗口', 'T3 找不到层的窗口',
                       '6 格之和 − 总量（mm；G_T10 / G_T3 / G_dev10）', '真值与第一颗相同', '读取用时（s）', '`check_split` 返回'], rows)
OUT['LABELFREE'] = '`' + json.dumps(CK['label_free'], ensure_ascii=False) + '`'
rows = []
for s in SYS:
    p = PCK['systems'][s]; i = TR['meta']['gpu']['identity'][s]
    rows.append([s, '%d / %d' % (p['top1_identical'], p['records']), repr(p['max_abs_xy_all_modes_60_frames_m']), repr(p['max_abs_xy_top1_30_frames_m']),
                 '%.2e' % p['max_abs_probability'], '不过' if p['max_abs_xy_all_modes_60_frames_m'] > 1e-5 else '过',
                 '过' if (p['max_abs_xy_all_modes_60_frames_m'] <= 1e-3 and p['top1_identical'] == p['records']) else '不过'])
OUT['PATH'] = tab(['种子', 'Top-1 相同', '最大绝对差：6 个模态 × 60 帧的 x、y（m）', '最大绝对差：账本 Top-1 模态前 30 帧的 x、y（m）', '概率最大绝对差',
                   '原判据 1e-5 m（规格 v1.1）', '新判据 1e-3 m（补充 02）'], rows)
rows = [[s, '`%s`' % TR['meta']['gpu']['identity'][s]['checkpoint_path'], '`%s`' % TR['meta']['gpu']['identity'][s]['checkpoint_sha256'],
         n_(TR['meta']['forward_calls'][s]['calls']), n_(TR['meta']['forward_calls'][s]['items'])] for s in SYS]
OUT['CKPT'] = tab(['种子', 'checkpoint 路径（243）', 'SHA-256（等于账本头部记录的值）', '前向调用次数', '前向记录数'], rows)
OUT['META'] = 'TR 部分：开始 %s，表写出 %s；dev 部分：开始 %s，结束 %s；Δ = %r mm。' % (
    TR['meta']['started'], TR['meta']['tables_done'], DVF['meta']['started'], DVF['meta']['finished'], DVF['meta']['delta_mm'])
OUT['REVMETA'] = ('反向：状态 %s，完成 %s，所用 dev 表 SHA `%s`。' % (RV['status'], RV.get('finished'), RV.get('dev_table_sha256'))) if RV else '（空跑：无反向结果）'

xp = os.path.join(H, 'results', 'report_extra.json')
if os.path.exists(xp):
    OUT.update(json.load(open(xp, encoding='utf-8')))
tpl = open(os.path.join(H, 'report_template.md'), 'rb').read().replace(b'\r\n', b'\n').decode('utf-8')
for k_, v in OUT.items():
    tpl = tpl.replace('@@%s@@' % k_, v)
left = [x for x in tpl.split('@@')[1::2] if x.isupper() or '_' in x]
out = os.path.join(H, 'REPORT_CL254_dry.md' if DRY else 'REPORT_CL254.md')
open(out, 'wb').write(tpl.encode('utf-8'))
print(out, len(tpl), 'unreplaced:', sorted(set(left))[:20])
print('case', ET['case_6_1'], 'E_T', ET, 'A', A, 's', s_, 'm', m_, 's/m', sm)
