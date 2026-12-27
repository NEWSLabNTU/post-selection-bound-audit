# -*- coding: utf-8 -*-
"""PC, research 11. Writes the section file for the four table readings (6f176f41, section 2). Numbers in the text come from the result files; digests of the claims block are computed from the files themselves.
usage: python -I -B make_section_doc_01.py <T5> <time written, from the clock> <out.md, new>"""
import hashlib, json, sys
from pathlib import Path
T5, when, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); D = T5 / 'cl1329_keyan11/ndp243/tables2'; R = D / 'result'
L = {s: json.loads((R / f'out/ledger_202610{s}.json').read_text()) for s in ('06', '07', '08')}; x = json.loads((R / 'out/rows.json').read_text()); z = json.loads((R / 'DERIVED_02.json').read_text())
text = (R / 'TABLES_02.md').read_text(encoding='utf-8'); names = ('ONE_LEDGERS', 'ONE_ROWS', 'ONE_SPAN', 'ONE_S0_SPAN', 'TWO_N1', 'TWO_N2', 'THREE', 'FOUR_PAIRS', 'FOUR_MODES', 'FOUR_FRAMES', 'FOUR_OBJECT')


def block(n):  # the table after the block name
    t = text.split('\n' + n + '\n')[1] if not text.startswith(n + '\n') else text[len(n) + 1:]; return '\n'.join(l for l in t.split('\n\n')[0].splitlines() if l.startswith('|'))


B = {n: block(n) for n in names}; one = lambda k, f: '、'.join(f(L[s]['table_one'][k]) for s in L); C3 = '[C03][C04][C05]'; n1 = [L[s]['table_two_N1']['largest_distance_mm'] for s in L]; t2 = L['06']['table_two_N2']; tt = x['table_three']; q = x['table_four']['same_incoming_object']; fr = x['table_four']['rows']
secs = {s: L[s]['seconds'] for s in L}; S0 = lambda k: '、'.join(str(L[s]['table_one'][k]['by_kind']['S0']['rows']) for s in L)
CL = [('C01', 'cl_mainline_supp_243_tables2_20261220/SUPP_KEYAN11_243_NDPNET_TABLES2_20261220.md'), ('C02', 'cl1329_keyan11/OWNER_RULING_TABLES07_20261220.txt'), ('C03', 'cl1329_keyan11/ndp243/tables2/result/out/ledger_20261006.json'), ('C04', 'cl1329_keyan11/ndp243/tables2/result/out/ledger_20261007.json'), ('C05', 'cl1329_keyan11/ndp243/tables2/result/out/ledger_20261008.json'), ('C06', 'cl1329_keyan11/ndp243/tables2/result/out/rows.json'),
      ('C07', 'cl1329_keyan11/ndp243/tables2/result/DERIVED_02.json'), ('C08', 'cl1329_keyan11/ndp243/fourwin/result/tables/tables.json'), ('C09', 'cl1329_keyan11/ndp243/tables2/ACCEPTANCE_PLAN_TABLES243_20261220.md'), ('C10', 'cl1329_keyan11/ndp243/tables2/PLAN_DIGEST_TABLES243.txt'), ('C11', 'cl1329_keyan11/ndp243/tables2/result/tests_01.log'), ('C12', 'cl1329_keyan11/ndp243/tables2/result/chain.log'), ('C13', 'cl131_post_seed2_tools/phase_b/ssh_log/9991_10.4.42.243/stdout.txt'),
      ('C14', 'cl1329_keyan11/ndp243/tables2/tables5.py'), ('C15', 'cl1329_keyan11/ndp243/tables2/warm5_01.sh'), ('C16', 'net_tools/records/reconnect_20261220_035016_vpn_only.txt')]
doc = f'''# 科研（11）小节｜243 四项读表（读表指令第 2 节）
Tier 1 - 这里的读数写错，会让主线按错的数起草判据说明；恢复途径是照结果文件更正重发。没有起前向，没有读标签、真值、私表或封存件。
Action: none

科研（11），Claude Code。{when}，台北时间。CL635，v6。给负责人，由负责人转主线总表。对应指令 6f176f41 的第 2 节 [C01]；第 3 节另报。

**四项都读到了，没有“未查到”。** {C3}[C06]

## 主要读数

- **正式账本里的并列很少，但并列的两条轨迹可以相距很远。** 每颗账本 {L['06']['rows_all']:,} 行。与最大分数相差不超过 2 个单位的并列行，06、07、08 三颗是 {one('2 units of 2^-24', lambda v: str(v['rows']))} 行，档内轨迹最远相距 {one('2 units of 2^-24', lambda v: format(v['span_mm']['largest'], '.0f'))} mm。1 个单位是 2^-24。{C3}
- **原生 S0 行**（每颗 5,858 行，一窗一行）：不超过 2 个单位的并列行是 {S0('2 units of 2^-24')} 行；不超过 2e-6 的是 {S0('2e-6')} 行；不超过 1e-4 的是 {S0('1e-4')} 行，占 {'、'.join(f'{v:.1%}' for v in z['s0_share_within_1e-4'].values())}。{C3}[C07]
- **N2 06 的零幅变化集中在 {z['windows']} 个窗。** “S0 行的距离加替换行最大值”按 5,858 窗平均是 {t2['S0_plus_R_largest']['mean']:.3f} mm，中位数 {t2['S0_plus_R_largest']['median']:.4f} mm。替换行最大值的平均 {z['mean_over_all_windows_mm']:.3f} mm 里，{z['share_of_the_window_mean']:.1%} 来自首选换了的 {z['rows_with_other_first_choice']} 行所在的这 {z['windows']} 个窗，其余窗平均 {z['mean_of_the_remaining_windows_mm']:.4f} mm。[C03][C07][C08]
- **N1 三颗的窗平均**是 {'、'.join(format(v['over_all_windows']['mean'], '.4f') for v in n1)} mm；超过 1 mm 的窗，06 和 07 没有，08 有 {n1[2]['over']['1 mm']} 个，就是第 18 片的异常窗，{n1[2]['largest']:.2f} mm。{C3}[C08]

距离都是前 30 帧逐帧欧氏距离的平均；首选都取该行自己存的分数里第一个最大值。[C14]

## 表一 正式账本的并列普查

分数在三颗账本里都存成 float64，每个值都能用 float32 精确表示。存下的首选编号与“第一个最大值”逐行一致。“其余”是次序对照的行。{C3}[C09]

{B['ONE_LEDGERS']}

**并列行数。** 五档是嵌套的，下一档包含上一档；括号里是所在窗数：

{B['ONE_ROWS']}

**跨度**（档内各模态两两距离的最大值，mm）：

{B['ONE_SPAN']}

**其中原生 S0 行的跨度**（mm）：

{B['ONE_S0_SPAN']}

- 08 恰为 0 的 {L['08']['table_one']['0']['by_kind']['other']['rows']} 条“其余”行都在同一个窗里。次序对照不换内容，所以这一个窗把“恰为 0”的行数撑大了一半以上。[C05]
- 参照：四窗鉴别时读到，零幅重算里 N2 06 每行六个分数的最大差，99% 的行不超过 25 个单位。2e-6 约合 {z['2e-6_in_units']:.0f} 个单位，所以“≤2e-6”这一档比“≤2 单位”更接近重算时可能换首选的范围。这是我的读法，不是判据。[C08][C07]

## 表二 零幅变化的无标签上界

N1：每窗取正式 S0 首选轨迹与该窗每个零幅行首选轨迹的距离，取最大（mm）。中位数和分位数按有行的窗算：

{B['TWO_N1']}

N2 06：每行对正式账本同键行，各用各的首选（mm）。有 {t2['windows_without_R']:,} 个窗没有替换行，记 0；每个窗都有删除行：[C03]

{B['TWO_N2']}

首选不同的行：N1 06、07 没有，08 有 {L['08']['zero_rows_other_first_choice']['N1']} 行；N2 06 有 {L['06']['zero_rows_other_first_choice']['N2']} 行，都是替换行。[C03][C04][C05][C08]

## 表三 第 18 片异常窗里首选不同的那一行

- **类型：次序对照**（“其余”）。该窗 {tt['rows_of_the_window']} 行里有这 1 行首选不同。[C06]
- 严格结果里模态 0 和模态 5 分数完全相同，按第一个最大值取模态 {tt['first_choice_strict']}；原正式账本里模态 5 高 {tt['top_two_gap_units']['ledger']:.0f} 个单位，取模态 {tt['first_choice_ledger']}。两条首选轨迹相距 {tt['first_choices_apart_mm']:.2f} mm。[C06]

{B['THREE']}

## 表四 第 17 片异常窗的三行

九份结果：原正式账本、原批、复放六遍（A1 至 A3，C17_1 至 C17_3）、严格结果。下表是两两之间的最大单坐标差（mm），前三列是前 30 帧，后三列是 60 帧，60 帧只作诊断。[C06]

{B['FOUR_PAIRS']}

按模态分开，前 30 帧、36 对里的最大值（mm）：

{B['FOUR_MODES']}

差最大的那一对，逐帧的最大单坐标差（mm）：

{B['FOUR_FRAMES']}

- **前 30 帧里，差随帧数增长，不是整体平移。** 三行都是从第 1 帧的 0.002 至 0.003 mm 起逐帧变大，到第 30 帧最大。[C06]
- **差集中在模态 0**，其余五个模态最大 {max(v for r in fr for v in r['largest_by_mode_first30_mm'][1:]):.4f} mm。三行的九份结果两两都不相同，首选全部相同。严格设置下，正式程序与零幅路径在这三行上逐字节相同。[C06]

该窗换入这同一个对象的行共 {q['rows_in_the_ledger']} 行，都是替换行。“零幅对正式账本”的最大单坐标差（mm）：[C06]

{B['FOUR_OBJECT']}

## 做法与核对

- **07 账本按你 01:02 的授权读。** 读之前核过：账本元数据和回执记的权重摘要，都与零幅作业配置里 07 所记的相同（6bfadb03）。只读了那一个目录。[C02][C13]
- **三颗的核对都通过：** 读到的行数等于数据库自己数出的行数；S0 行与零幅作业当时摘取的 S0 行逐字节相同；首选相同的行没有一行超过“根号 2 乘最大单坐标差”；首选不同的 22 行，距离与四窗鉴别已报的一致。[C03][C04][C05][C08][C09]
- 验收计划和脚本的摘要在第一次运行前记下；自检全过，应当不过的例子都没有过。[C09][C10][C11]
- 三颗依次读，用了 {secs['08']:,}、{secs['06']:,}、{secs['07']:,} 秒（08、06、07），按 243 的时钟在 02:38 全部结束，退出码都是 0。[C12][C03][C04][C05]
- 我自己处理的工程问题：243 的机械盘随机读太慢，我在旁边加了一个顺序预读，读数脚本没有改；02:30 左右 VPN 断了，03:50 按你定的规则重连，服务器上的读表没有受影响。[C15][C16][C12]

```claims
''' + '\n'.join(f"{c} | sha | T5\\{p.replace('/', chr(92))} | {hashlib.sha256((T5 / p).read_bytes()).hexdigest()}" for c, p in CL) + '\n```\n'
assert all(r['by_frame_all_modes_mm'] == sorted(r['by_frame_all_modes_mm']) and r['distinct_results'] == 9 and r['first_choices_all_the_same'] for r in fr) and all(0.0015 <= r['by_frame_all_modes_mm'][0] < 0.0035 for r in fr) and x['table_four']['strict_formal_run_same_bytes_as_strict_zero_run'] and q['kinds_in_the_ledger'] == ['R'] and t2['windows_without_D'] == 0
assert L['08']['table_one']['0']['by_kind']['other']['windows'] == 1 and L['08']['table_one']['0']['by_kind']['other']['rows'] * 2 > L['08']['table_one']['0']['rows'] and sum(L[s]['known_distances_agree'] for s in L) == 22 and t2['D_largest']['over']['1 mm'] == 0
out.open('x', encoding='utf-8', newline='\n').write(doc); print('WROTE', out, len(doc), hashlib.sha256(out.read_bytes()).hexdigest())
