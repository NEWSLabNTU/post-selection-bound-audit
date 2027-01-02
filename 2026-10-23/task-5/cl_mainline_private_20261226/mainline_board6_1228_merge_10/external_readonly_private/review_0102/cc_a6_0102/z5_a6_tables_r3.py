"""Markdown of A6 from its json. Numbers only move from the file to the page. Usage: z5_a6_tables.py A6.json OUT.md"""
import json, os, sys
R = json.load(open(sys.argv[1])); E = R['envelope']; KS = list(E['violations']); P, V = (*KS, 'pooled'), (*KS, 'average'); CN = dict(same_pair='同一对', same_slot_only='只槽位相同', same_candidate_only='只候选相同', neither='都不同'); L = []
n3 = lambda x: '—' if x is None else '0.000' if abs(x) < 5e-4 else ('%+.3f' % x).replace('-', '−'); u3 = lambda x: n3(x).replace('+', ''); pc = lambda x: '—' if x is None else '%.1f%%' % (100 * x)
def band(b): return '[%s, %s]' % (u3(b['low']), u3(b['high'])) if b['usable'] else '不可算'
def zero(t):
    a, b = t['day'], t['cluster']
    if not (a['usable'] and b['usable']): return '—'
    x, y = (q['low'] > 0 or q['high'] < 0 for q in (a, b)); return '两带' if x and y else '仅日带' if x else '仅聚类带' if y else '无'
name = lambda k: {'pooled': '合并', 'average': '三颗'}.get(k, k[-2:]); order = lambda ks: (ks[-1], *ks[:-1])
def head(title, cols, note=None): L.extend(['', '### ' + title, ''] + ([note, ''] if note else []) + ['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)])
def row(*c): L.append('| ' + ' | '.join(str(x) for x in c) + ' |')
Z = {'两带': '两', '仅日带': '日', '仅聚类带': '聚', '无': '无', '—': '—'}
def bands(title, rows, full=False):
    """full: every system with its bands; otherwise one line, the systems as points with a mark for which band leaves out 0"""
    if full:
        head(title, ('行', '颗', '点值', '日带', '聚类带', '不含 0'))
        for t, r in rows:
            for k in order(V): row(t, name(k), n3(r[k]['point']), band(r[k]['day']), band(r[k]['cluster']), zero(r[k]))
        return
    head(title, ('行', '三颗', '日带', '聚类带', '不含 0', '06 / 07 / 08', '逐颗不含 0'))
    for t, r in rows: a = r['average']; row(t, n3(a['point']), band(a['day']), band(a['cluster']), zero(a), ' / '.join(n3(r[k]['point']) for k in KS), ' / '.join(Z[zero(r[k])] for k in KS))
D = R['distribution']; lab = lambda s: s.split(' | ')[0].replace('-', ' 减 ', 1) + ('' if ' | ' not in s else '：' + CN[s.split(' | ')[1]])
head('A6-1 正、零、负', ('差值', '颗', '窗数 正 / 零 / 负', '登记权重占比 正 / 零 / 负', '不为 0 的窗：下四分位 / 中位 / 上四分位', '均值', '去掉最大 1% 后的均值（去掉几窗）'), '按类别的四行，均值和权重占比的分母不同：占比对全部窗，均值在类别内归一。')
for d, r in D.items():
    for k in (order(P) if ' | ' not in d else P[-1:]): x = r[k]; w, g, q = x['windows'], x['weight'], x['nonzero']; row(lab(d), name(k), ' / '.join(str(w[a]) for a in ('positive', 'zero', 'negative')), ' / '.join(pc(g[a]) for a in ('positive', 'zero', 'negative')), ' / '.join(n3(q[a]) for a in ('q25', 'median', 'q75')) if q else '—', n3(x['mean']), f"{n3(x['mean_without_largest_1pct'])}（{x['removed']}）")
head('A6-1 集中度', ('差值', '颗', '正的一头：最大 1%', '最大 10%', '负的一头：最大 1%', '最大 10%'), '最大的那些窗占这一头总和的比例，括号里是窗数。')
for d, r in D.items():
    for k in (order(P) if ' | ' not in d else P[-1:]): row(lab(d), name(k), *(f"{pc(t['share'])}（{t['windows']}）" if t else '—' for e in ('positive_end', 'negative_end') for t in (r[k][e]['1%'], r[k][e]['10%'])))
MN = {'calibrated': '校准', 'native': '原生', '只删不换 native': '原生，只删不换'}; M = R['R_minus_C']
bands('A6-2 R 减 C', [(MN[m], v['row']) for m, v in M.items()], True); head('A6-2 S 出手的窗里', ('菜单', '量', *(name(k) for k in P)))
for m, v in M.items(): row(MN[m], 'R 大于 C 的占比', *(pc(v['R_above_C'][k]) for k in P)); row(MN[m], '恰好相等的窗数', *(v['equal'][k] for k in P)); row(MN[m], 'R 减 C 的中位数', *(n3(v['median'][k]) for k in P))
ZN = dict(zip(E['zones'], ('不超过 1', '1 到 2', '超过 2（必亏）')))
def parts(title, groups, arms, unit):
    head(title + '：窗', (unit, '窗数 06 / 07 / 08', '合并', '登记权重占比（三颗）', '组内 S 减 C-med 中位数 06 / 07 / 08', '合并', '正收益占比 06 / 07 / 08', '合并'))
    tri = lambda f: ' / '.join(f(k) for k in KS)
    for t, g in groups: row(t, tri(lambda k: str(g['windows'][k])), g['windows']['pooled'], pc(g['weight']['average']), tri(lambda k: n3(g['median'][k])), n3(g['median']['pooled']), tri(lambda k: pc(g['positive_share'][k])), pc(g['positive_share']['pooled']))
    bands(title + '：贡献', [(f"{t}，{a.replace('-', ' 减 ', 1)}", g['contribution'][a]) for a in arms for t, g in groups])
parts('A6-3 按 s 与 E0 的比分区', [(ZN[k], g) for k, g in E['zones'].items()], ('S-C-med',), 's / E0')
head('A6-3 必亏额', ('量', *(name(k) for k in V))); row('必亏额（登记权重合并，mm）', *(u3(E['certain_loss'][k]) for k in V)); row('S 全部亏损窗的亏损额（mm）', *(u3(E['loss_of_losing_windows'][k]) for k in V)); row('占比', *(pc(E['certain_share'][k]) for k in V)); row('包络违例', *(E['violations'][k] for k in KS), sum(E['violations'].values())); row('E0 换成相邻窗后的违例（不作通过条件）', *(E['real_shifted'][k] for k in KS), sum(E['real_shifted'].values()))
head('A6-3 三区 × S 的校准类别（窗数）', ('s / E0', '颗', *CN.values()))
for z, t in E['zones_by_class'].items():
    for k in order(P): row(ZN[z], name(k), *(t[c][k] for c in CN))
G = R['groups']; A3 = ('S-C-med', 'S-N6', 'S-CG(F0)'); parts('A6-4 分级（1 最小，5 最大）', [('没出手' if k == 'not acted' else '第 %s 组' % k[-1], g) for k, g in G['five'].items()], A3, '组'); head('A6-4 五组的比值范围', ('颗', *('第 %d 组' % i for i in range(1, 6))))
for k in KS: row(name(k), *('%.2f–%.2f' % tuple(x) for x in G['ratio_edges_of_five'][k]))
for f in ('1.5', '1.25', '2'): parts(f'A6-4 严格，{f} 倍', [(dict(zip(('above', 'not above', 'not acted'), ('超过', '没超过', '没出手')))[k], g) for k, g in G['strict ' + f].items()], A3, '组')
if G['windows_that_change_group_with_deletions']:
    head('A6-4 把 31 个删除也算进整份菜单，会换组的窗数', ('分法', *(name(k) for k in P)))
    for t, r in G['windows_that_change_group_with_deletions'].items(): row({'five': '分级'}.get(t, t.replace('strict', '严格') + ' 倍'), *(r[k] for k in P))
head('A6-5 S 出手的窗里，同赚同亏（窗数）', ('对谁', '颗', 'S 赚：对方赚 / 零 / 亏', 'S 亏：对方赚 / 零 / 亏', 'S 恰为 0：对方赚 / 零 / 亏', '两者都不为 0 的窗', '秩相关'))
for a, r in R['S_against'].items():
    for k in order(P): x = r[k]; row(a, name(k), *(' / '.join(str(x['table'][s][b]) for b in ('positive', 'zero', 'negative')) for s in ('positive', 'negative', 'zero')), x['windows_both_nonzero'], n3(x['rank_correlation']))
parts('A6-5 加：S 出手而该臂没有动的窗', [(k + ' 没动', g) for k, g in R['S_where_arm_is_still'].items()], ('S-C-med',), '窗')
X = R['rank_exchange']; HN = (('by_weight', '按登记权重（主读数）'), ('by_count', '按窗数'))
bands('A6-6 名次对调', [(f'{MN[m]}：{t}', v[q]) for m, v in X.items() for q, t in (('R', 'R'), ('A', 'A（全均匀）'))] + [(f'{MN[m]}：{t}，{hn}', v[h][q]) for m, v in X.items() for h, hn in HN for q, t in (('exchanged', 'R 调'), ('R_minus_exchanged', 'R 减 R 调（配对优势）'), ('exchanged_minus_A', 'R 调 减 A（名次偏好）'))] + [(f'{MN[m]}：R 调，按权重 减 按窗数', v['weighted_minus_counted']) for m, v in X.items()])
head('A6-6 其余', ('菜单', '量', *(name(k) for k in KS), '三颗 / 合并'))
for m, v in X.items():
    row(MN[m], '始终换出同一名次，最好的值（第几名）', *(f"{n3(v['best_single_rank'][k]['value'])}（{v['best_single_rank'][k]['rank']}）" for k in V))
    for h, hn in HN:
        u = v[h]; row(MN[m], hn + '：自己选的高于对调期望的窗占比', *(pc(u['own_above'][k]) for k in P)); row(MN[m], hn + '：差值中位数', *(n3(u['median'][k]) for k in P)); row(MN[m], hn + '：2,000 次重抽，2.5% 到 97.5%', *(f"[{u3(u['resampled'][k]['low'])}, {u3(u['resampled'][k]['high'])}]" for k in V)); row(MN[m], hn + '：重抽不低于 R 的比例', *('%.2f%%' % (100 * u['resampled'][k]['at_least_R']) for k in V))
S0 = R['strata']; head('A6-6 分层', ('颗', '层', '分层', 'S 出手的窗', '车日'), f"换入候选个数：{S0['size']}，切点 {S0['size_cuts'][0]}、{S0['size_cuts'][1]}，等于切点的归低档。速度：{S0['speed']}。合并规则：S 出手的窗少于 {S0['least_windows']} 个或车日少于 {S0['least_days']} 个就并给相邻较小的一档。")
sz, vn = ('少', '中', '多'), ('低速', '中速', '高速')
for k in KS:
    q = S0['systems'][k]
    for l, n in (('var1', '第 1 个变量'), ('var12', '第 1、2 个变量')):
        for g in q[l]: row(name(k), n, '候选' + '、'.join(sz[i] for i in g['size']) + ('；' + '、'.join(vn[i] for i in g['speed']) if 'speed' in g else ''), g['windows'], g['days'])
    row(name(k), '合并了几次', len(q['joins']), '—', '—')
LN = dict(A='A：合法名次上均匀', R='R：S 自己选的', **{'global': '全局名次规则（不留一）', 'global_loo': '全局名次规则，留一车日', 'var1': '加第 1 个变量', 'var12': '加第 1、2 两个变量'}); LN.update({'R-' + k: 'R 减 ' + LN[k] for k in ('A', 'global', 'global_loo', 'var1', 'var12')}, **{'var1-global_loo': '加第 1 个变量 减 全局留一', 'var12-var1': '加第 2 个变量 减 只用第 1 个', 'global-A': '全局名次规则 减 A'}); f2 = lambda b: '[%s, %s]' % (u3(b[0]), u3(b[1]))
zl = lambda c: (lambda x, y: '两带' if x and y else '仅窗级' if x else '仅车日整群' if y else '无')(*(c[b]['98.75%'][0] > 0 or c[b]['98.75%'][1] < 0 for b in ('窗级', '车日整群')))
for m, v in R['ladder'].items():
    head(f'A6-6 阶梯，{MN[m]}', ('级', '三颗（按权重，主读数）', '窗级带', '车日整群带', '不含 0', '06 / 07 / 08', '三颗（按窗数）'), '带是 1 万次重抽的分位区间，双侧 98.75%，每次重抽重新估频率。')
    for l in ('A', 'global', 'global_loo', 'var1', 'var12', 'R', 'global-A', 'R-A', 'R-global', 'R-global_loo', 'R-var1', 'R-var12', 'var1-global_loo', 'var12-var1'): c = v['by_weight']['rows']; a = c['average'][l]; row(LN[l], n3(a['point']), f2(a['窗级']['98.75%']), f2(a['车日整群']['98.75%']), zl(a), ' / '.join(n3(c[k][l]['point']) for k in KS), n3(v['by_count']['rows']['average'][l]['point']))
    fell = {h: {b: max(q.values()) for b, q in v[h]['windows_that_fell_back'].items()} for h in v}; L.append(''); L.append('重抽里退回上一级的窗次（1 万次、三颗合计，各级里最多的一级）：' + '；'.join(f'{dict(HN)[h]} {b} {n}' for h, q in fell.items() for b, n in q.items()) + '。')
f = X[next(iter(X))]; head('A6-6 S 选各名次的频率', ('名次（1 最近）', *('按权重 ' + name(k) for k in KS), *('按窗数 ' + name(k) for k in KS)))
for r in f['by_weight']['frequency'][KS[0]]: row(r, *(pc(f[h]['frequency'][k][r]) for h, _ in HN for k in KS))
t = '\n'.join(L) + '\n'; fd = os.open(sys.argv[2], os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600); os.write(fd, t.encode()); os.close(fd); print(t if '-p' in sys.argv else 'lines %d' % len(L))
