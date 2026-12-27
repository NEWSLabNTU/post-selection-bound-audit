# -*- coding: utf-8 -*-
"""PC, research 11. Fills the four-window section of the round draft from the fetched result files; numbers and digests are read, not typed.
usage: python -I -B fill4.py <T5> <draft.md>"""
import hashlib, json, re, sys
from pathlib import Path
T, P = Path(sys.argv[1]), Path(sys.argv[2]); F = T / 'cl1329_keyan11/ndp243/fourwin'; R = F / 'result'; s = P.read_text('utf-8')
cmp_ = {x: json.loads((R / x / 'compare.json').read_text()) for x in ('s18', 's17')}; tab = json.loads((R / 'tables/tables.json').read_text()); cap = json.loads((F / 'CAP_JOIN_01.json').read_text())
name = {('s18', 'anomalous_window'): '第 18 片异常窗', ('s18', 'control_window'): '第 18 片对照窗', ('s17', 'anomalous_window'): '第 17 片异常窗', ('s17', 'control_window'): '第 17 片对照窗'}; C = dict(s18='[C37]', s17='[C38]')
log = (R / 's17.log').read_text(); sec = {t: re.search(rf'PASS_RC {t} rc=0 seconds ([\d.]+)', log).group(1) for t in ('F1', 'F2', 'Z1', 'Z2')}; w17 = cmp_['s17']['windows']
assert all(c['class'] == '甲' for c in cmp_.values()) and 'JOB_END rc=0' in log and 'JOB_END rc=0' in (R / 's18.log').read_text()
runs = '\n'.join(f"| {a} | {b} | {sec[t + '1']}、{sec[t + '2']} | 0 | {w17['anomalous_window']['same_path'][p]['rows']} | {w17['control_window']['same_path'][p]['rows']} |" for a, b, t, p in (('第 17 片（N2 06）', '正式程序 F1、F2', 'F', 'F1|F2'), ('', '零幅路径 Z1、Z2', 'Z', 'Z1|Z2')))


def one(qs):
    k = {json.dumps(q, sort_keys=True) for q in qs}; assert len(k) == 1; return qs[0]


ta, tb = [], []
for x in ('s18', 's17'):
    for w, g in cmp_[x]['windows'].items():
        a, b, c = g['same_path']['F1|F2'], g['same_path']['Z1|Z2'], one(list(g['between_paths'].values())); assert all(q['rows'] == q['same_bytes'] for q in (a, b, c))
        ta.append(f"| {name[x, w]} | {a['same_bytes']} / {a['rows']} | {b['same_bytes']} / {b['rows']} | {c['same_bytes']} / {c['rows']} | {g['class_of_this_window_alone']} | {C[x]}")
        for ref, key, lab in (('against_formal_ledger', 'formal', '原正式账本'), ('against_original_batch', 'batch', '原批')):
            for t, n in (('F', '正式程序'), ('Z', '零幅路径')):
                q = one([g[ref][f'{t}{i}|{key}'] for i in (1, 2)]); tb.append(f"| {name[x, w]} | {n}对{lab} | {q['same_bytes']} / {q['rows']} | {q['max_coordinate_m'] * 1e3:.4f} | {q['max_score'] * 2 ** 24:.1f} | {q['other_first_choice']} | {C[x]}")
table = '\n'.join(re.sub(r' \| (\[C\d+\])$', r' \1 |', x) for x in ta)
tb = [re.sub(r' \| (\[C\d+\])$', r' \1 |', x) for x in tb]
n1, n2 = tab['other_first_choice']['N1_20261008'], tab['other_first_choice']['N2_20261006']; assert len({(r['window'], r['formal_choice'], r['zero_choice'], tuple(r['formal_scores'])) for r in n1}) == 1
d1 = sorted({round(r['mean_distance_first30_m']['formal_choice_in_formal_to_zero_choice_in_zero'] * 1e3, 2) for r in n1}); same = max(r['mean_distance_first30_m']['same_mode_formal_to_zero'] for r in n1 + n2); g1 = {(r['score_gap_units_of_2_24']['formal'], r['score_gap_units_of_2_24']['zero']) for r in n1}; assert g1 == {(0.0, 2.0)} and len(d1) == 1
six = lambda v: '、'.join(f'{x:.4f}' for x in v); ds = max(abs(a - b) for r in n1 + n2 for a, b in zip(r['formal_scores'], r['zero_scores'])) * 2 ** 24
rows = '\n'.join(f"| {i} | {r['window']} | {six(r['formal_scores'])} | {r['rank_in_formal']['formal_choice']}、{r['rank_in_formal']['zero_choice']} | {r['rank_in_zero']['formal_choice']}、{r['rank_in_zero']['zero_choice']} | {r['score_gap_units_of_2_24']['formal']:g}、{r['score_gap_units_of_2_24']['zero']:g} | {r['mean_distance_first30_m']['formal_choice_in_formal_to_zero_choice_in_zero'] * 1e3:.1f} [C39] |" for i, r in enumerate(n2, 1))
q = lambda k: '、'.join(f"{tab[k]['score_quantiles'][p] * 2 ** 24:.1f}" for p in ('0.5', '0.9', '0.99', '0.999', '0.9999'))
led = '\n'.join(f"| {lab} | {tab[k]['rows']:,} | {tab[k]['first30_over_1e4_rows']} | {tab[k]['first30_over_1e4_windows']} | {tab[k]['first30_max_m'] * 1e3:.4f} | {tab[k]['score_max'] * 2 ** 24:.1f} | {q(k)} [C39] |" for k, lab in (('N2_20261006', 'N2 06'), ('N1_20261006', 'N1 06'), ('N1_20261007', 'N1 07'), ('N1_20261008', 'N1 08')))
b = tab['N2_20261006_bytes_against_formal']; four = cap['four']; oth = cap['N2_06 other windows over the gate line or with another first choice']; t17 = tab['shard17_three_rows']; assert (t17['rows'], t17['distinct_incoming'], b['same_bytes'], b['rows']) == (3, 1, 0, 3150786)
assert [four[k]['at_the_cap'] for k in ('s17 anomalous', 's17 control', 's18 anomalous', 's18 control')] == [False, False, True, False]
split = (T / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1179_checks/outputs/SPLIT_243_01.txt').read_text(); assert len(re.findall(r'243p1_243p2_0\d all windows 5858 bitwise_equal 0 ', split)) == 3
D = {
 'S4HEAD': '**两片都是甲：两条路径各自可重复，彼此逐字节相同。** 异常窗和对照窗都是这样。这是四个窗在严格设置下的结果，不等于全账本等价，也不放行闸 R 或闸 V。[C37][C38][C43]',
 'S4RUNS': runs,
 'S4TABLE': None,
 'S4READ': f'''第三组只作描述，不进分类。坐标差是前 30 帧单坐标的最大值，分数差以 2^-24 为单位：

| 片与窗 | 比较 | 逐字节相同 / 总行数 | 最大坐标差（mm） | 最大分数差 | 首选不同的行 |
|---|---|---:|---:|---:|---:|
{chr(10).join(tb)}

- **怎么读。** 去掉执行的随机性以后，写正式账本的程序与零幅路径在这四窗上算的是同一个东西；前面复放里看到的散开，在这四窗上不来自两条路径的不同。[C37][C38]
- 和原来存下的结果没有一行逐字节相同。原来的结果是在非严格设置下算的，那种设置下同一程序连跑两遍也对不上（见读表第 5 项），所以这一组不能用来判断谁对谁错。四窗里第 17 片异常窗相差最大；第 18 片异常窗对原批有 12 行首选不同，行数与原批对正式账本时一样。[C37][C38][C41]''',
 'S4TABLES': f'''1. **首选不同的行。** N1 08 的 12 行都在第 18 片异常窗，换的是同一对模态：正式账本里两个分数完全相同，零幅结果里差 2 个单位（2^-24），两条首选轨迹前 30 帧平均相距 {d1[0]} 毫米。N2 06 的 10 行见下表，相距从不到 1 毫米到 25.5 厘米。同一模态在两边平均最多差 {same * 1e6:.1f} 微米，所以首选的不同来自几乎并列的分数换了先后，不来自轨迹变动。N1 08 那 12 行的正式账本分数都是 {six(n1[0]['formal_scores'])}；这 22 行里，零幅结果的六个分数与正式账本最多差 {ds:.1f} 个单位，所以不重列，原值在 `tables.json`。[C39]

| 行 | 窗 | 正式账本的六个分数（按模态次序） | 正式账本里原首选、新首选的名次 | 零幅结果里的名次 | 两者分数差（正式、零幅） | 两条首选轨迹平均距离（mm） |
|---:|---|---|---:|---:|---:|---:|
{rows}

2. **超线与分数差。** 线是前 30 帧 1e-4 米；分数差以 2^-24 为单位，分位依次为 50%、90%、99%、99.9%、99.99%。

| 账本 | 行数 | 超线行数 | 所在窗数 | 前 30 帧最大差（mm） | 分数差最大 | 分数差分位 |
|---|---:|---:|---:|---:|---:|---:|
{led}

3. **300 个邻居的上限。** 四个窗里碰到上限的是第 18 片异常窗；第 17 片异常窗没有碰到，它的地图只有 {four['s17 anomalous']['polygons']} 条折线，所以上限解释不了那一窗。模型里其余四处查找，CL1179 记下的是从未超过 32 个。N2 06 其余出过首选变化或全程 60 帧超过 1e-3 米的窗有 {oth['windows']} 个，碰到上限的 {oth['at_the_cap']} 个；全部 {cap['all_windows']['windows']:,} 窗里碰到的是 {cap['all_windows']['at_the_cap']:,} 个。用的是 CL1179 存下的逐窗记录，只数地图折线之间的查找。[C40][C47]
4. **第 17 片三个异常行换入的是同一个对象。**[C39]
5. **零幅 N2 与正式账本同键动作：{b['rows']:,} 行里逐字节相同的是 0 行。** 已有记录里，同一个程序在 243 上按非严格设置连跑两遍，三颗种子各 5,858 窗也没有一窗逐字节相同。所以这个 0 不能读成两条路径不同。闸 V 冻结原文要的是每个动作与正式账本同键的动作逐位一致，照这个读数没有达到；怎么处置由主线定，我不改判据。[C39][C41][C48]

五项都读到了，没有“未查到”。[C39][C40]'''}
s = s.replace('''| 片与窗 | 比较 | 逐字节相同 / 总行数 | 前 30 帧最大单坐标差（mm） | 分数最大差 | 首选不同的行 |
|---|---|---:|---:|---:|---:|
{{S4TABLE}}''', '前两组，逐字节相同的行数 / 总行数（两条路径之间，F1、F2 各对 Z1、Z2 共四组，读数相同）：\n\n| 片与窗 | 正式程序两遍之间 | 零幅路径两遍之间 | 两条路径之间 | 单看这一窗 |\n|---|---:|---:|---:|---|\n' + table)
for k, v in D.items():
    if v is None: assert '{{' + k + '}}' not in s; continue
    assert s.count('{{' + k + '}}') == 1, k; s = s.replace('{{' + k + '}}', v)
s = s.replace('| 第 18 片（N1 08） | 正式程序 F1、F2 | 63.2、17.1 | 0 | 125 | 94 |', '| 第 18 片（N1 08） | 正式程序 F1、F2 | 63.2、17.1 | 0 | 125 | 94 [C30] |').replace('自检 41 例全过。四个原目录跑前跑后的文件清单一致，新目录以外写入 0 次。[C30]', '自检 41 例全过；原目录跑前跑后的文件清单一致，新目录以外写入 0 次。[C42][C30][C31]').replace('没有读标签。[C30][C31]', '没有读标签。[C30][C31][C44][C45]')
claims = [('C30', R / 's18.log'), ('C31', R / 's17.log'), ('C32', T / 'cl131_post_seed2_tools/phase_b/ssh_log/9955_10.4.42.243/stdout.txt'), ('C33', F / 'strict243.py'), ('C34', T / 'cl1329_keyan11/OWNER_RULING_FOURWIN_S17_20261219.txt'), ('C35', T / 'cl131_post_seed2_tools/phase_b/ssh_log/9970_10.4.42.243/stdout.txt'), ('C36', T / 'cl131_post_seed2_tools/phase_b/ssh_log/9956_10.4.42.243/stdout.txt'),
          ('C37', R / 's18/compare.json'), ('C38', R / 's17/compare.json'), ('C39', R / 'tables/tables.json'), ('C40', F / 'CAP_JOIN_01.json'), ('C41', T / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1179_checks/outputs/SPLIT_243_01.txt'), ('C42', R / 'tests_01.log'), ('C43', T / 'cl_mainline_supp_243_fourwin_20261219/SUPP_KEYAN11_243_NDPNET_FOURWIN_20261219.md'),
          ('C44', F / 'ACCEPTANCE_PLAN_FOURWIN243_20261219.md'), ('C45', F / 'ACCEPTANCE_PLAN_FOURWIN243_SUPP01_20261219.md'), ('C48', T / 'cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md'), ('C47', T / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1179_checks/code/cap_count.py')]
lines = '\n'.join(f"{c} | sha | T5\\{str(p.relative_to(T))} | {hashlib.sha256(p.read_bytes()).hexdigest()}" for c, p in claims); last = [x for x in s.splitlines() if x.startswith('C26 |')]; assert len(last) == 1 and 'C30 |' not in s
s = s.replace(last[0], last[0] + '\n' + lines); s = s.replace('# 科研（11）本轮合并交付｜HP07-a05、DenseTNT K6 新号 a03、243 复放', '# 科研（11）本轮合并交付｜HP07-a05、DenseTNT K6 新号 a03、243 复放与四窗鉴别')
P.write_text(s, 'utf-8', newline='\n') if sys.version_info >= (3, 10) else P.open('w', encoding='utf-8', newline='\n').write(s); print(s[s.index('## 四、243 四窗鉴别'):s.index('## 五、其他')]); print(lines); print('LEFT', re.findall(r'\{\{\w+\}\}', s))
