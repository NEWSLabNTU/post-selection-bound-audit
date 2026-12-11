"""Lays the four CL160 CSVs out as Markdown tables (no computation).  usage: python make_report_tables.py results/out"""
import csv
import os
import sys

D = sys.argv[1]


def rd(name):
    with open(os.path.join(D, name), newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def f(x, nd=3):
    if x in ('', 'NA', None):
        return 'NA'
    return '%.*f' % (nd, float(x))


def get(rows, **kw):
    h = [r for r in rows if all(r[k] == v for k, v in kw.items())]
    assert len(h) == 1, (kw, len(h))
    return h[0]


U = ['u1', 'u2', 'u3', 'u4', 'u5']
VAR = U + ['v0', 'L_w']
t1 = rd('T1_spearman.csv')
for item, suf in (('Spearman (reading A: stored probabilities)', ''), ('Spearman (reading B: probabilities renormalised to sum 1)', '')):
    print('\n**T1 %s**\n' % item)
    print('| 变量 | 与 J（2,915） | 与 J（2,455） | 与 H（2,455） | 与 W（2,455） |\n|---|---|---|---|---|')
    for v in VAR:
        c = [get(t1, item=item, variable=v, **{'with': 'J'}, domain='all evaluation windows')['value']]
        c += [get(t1, item=item, variable=v, **{'with': y}, domain='replaceable windows')['value'] for y in 'JHW']
        print('| %s | %s |' % (v, ' | '.join(f(x, 4) for x in c)))
ref = [r for r in t1 if r['variable'] == 'J']
print('\n参照 J：' + '；'.join('与 %s %s' % (r['with'], f(r['value'], 4)) for r in ref))

t2 = rd('T2_capture.csv')
for reading, keys in (('A', U), ('B', [u + '_B' for u in U])):
    names = keys + ['v0', 'L_w', 'J', 'c_w (H contribution) itself', 'c_w^W (W contribution) itself'] if reading == 'A' else keys
    print('\n**T2 reading %s**\n' % reading)
    print('| 排序量 | q | k | H 份额 | W 份额 | 份量份额 |\n|---|---|---|---|---|---|')
    for n in names:
        for r in [r for r in t2 if r['variable'] == n and r['stat'] == 'H share']:
            st = r['stratum']
            w = get(t2, variable=n, stratum=st, stat='W share')['value']
            o = get(t2, variable=n, stratum=st, stat='weight share (random-order expectation)')['value']
            q = st.split()[1]
            print('| %s | %s | %s | %s | %s | %s |' % (n, q, r['n_windows'], f(r['value'], 4), f(w, 4), f(o, 4)))
for r in t2:
    if r['item'] == 'totals':
        print('%s = %s' % (r['stat'], r['value']))

t3 = rd('T3_strata_spearman.csv')
strata = [r['stratum'] for r in t3 if r['stat'] == 'windows']
print('\n**T3**\n')
print('| 变量 | ' + ' | '.join('%s 与 H | %s 与 J' % (s, s) for s in strata) + ' |')
print('|---|' + '---|---|' * len(strata))
print('| 窗口数（天数） | ' + ' | '.join('%s（%s） | ' % (get(t3, stat='windows', stratum=s)['value'], get(t3, stat='windows', stratum=s)['n_days']) for s in strata) + ' |')
for v in U + ['L_w'] + [u + '_B' for u in U]:
    c = []
    for s in strata:
        for y in 'HJ':
            c.append(f(get(t3, stat='spearman', variable=v, stratum=s, **{'with': y})['value'], 4))
    print('| %s | %s |' % (v, ' | '.join(c)))

t4 = rd('T4_conditional_means.csv')
for key in ('u4', 'u1', 'u4_B', 'u1_B'):
    cut = get(t4, variable=key, stat='cuts (q = 0.2, 0.4, 0.6, 0.8)')
    print('\n**T4 %s**  切点 %s；%s\n' % (key, cut['value'], cut['note']))
    print('| 组 | 窗口数 | 天数 | J | H | W | H_w > m 占比 |\n|---|---|---|---|---|---|---|')
    for r in [r for r in t4 if r['variable'] == key and r['stat'] == 'windows']:
        st = r['stratum']
        g = lambda s: get(t4, variable=key, stratum=st, stat=s)['value']
        print('| %s | %s | %s | %s | %s | %s | %s |' % (st, r['value'], g('days'), f(g('J')), f(g('H')), f(g('W')),
                                                     f(g('share of windows with H_w > m'), 4)))
