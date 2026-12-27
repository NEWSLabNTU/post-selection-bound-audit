# -*- coding: utf-8 -*-
"""PC, research 11. Turns the fetched table readings (6f176f41, section 2) into Markdown tables; every number is read from the result files, none is typed. Writes <result folder>/TABLES.md.
usage: python -I -B section5.py <result folder>"""
import json, sys
from pathlib import Path
R = Path(sys.argv[1]); rows = json.loads((R / 'out/rows.json').read_text()); L = {s: json.loads((R / f'out/ledger_{s}.json').read_text()) for s in (20261006, 20261007, 20261008) if (R / f'out/ledger_{s}.json').exists()}
short = lambda s: str(s)[-2:]; STEP = {'0': '恰为 0', '2 units of 2^-24': '≤2 单位', '4 units of 2^-24': '≤4 单位', '2e-6': '≤2e-6', '1e-4': '≤1e-4'}; K = dict(S0='S0', D='删除', R='替换', other='其余'); T = {20261006: '[T06]', 20261007: '[T07]', 20261008: '[T08]'}; o = []


def mm(v): return '0' if v == 0 else f'{v:.1e}' if abs(v) < 0.001 else f'{v:.3f}' if abs(v) < 1 else f'{v:.2f}' if abs(v) < 100 else f'{v:.1f}'


def table(head, body): o.append('| ' + ' | '.join(head) + ' |'); o.append('|' + '|'.join(['---'] + ['---:'] * (len(head) - 1)) + '|'); o.extend('| ' + ' | '.join(map(str, r)) + ' |' for r in body); o.append('')


o.append('ONE_LEDGERS'); table(['账本', '总行数', 'S0、删除、替换、其余', '窗数', '分数范围', '不能用 float32 精确表示的行', '存下的首选不是第一个最大值的行'], [[short(s), f"{d['rows_all']:,}", '、'.join(f"{d['rows'][k]:,}" for k in K), f"{d['windows']:,}", f"{d['score_min']:.3g} 到 {d['score_max']:.6f}", d['scores_not_exact_in_float32'], f"{d['rows_where_stored_first_choice_is_not_the_first_largest']['ledger']} {T[s]}"] for s, d in L.items()])
o.append('ONE_ROWS'); table(['账本', '档', '并列行', '占总行数', '所在窗', 'S0 行（窗）', '删除行（窗）', '替换行（窗）', '其余行（窗）'], [[short(s), STEP[k], f"{v['rows']:,}", f"{v['rows'] / d['rows_all']:.3%}", f"{v['windows']:,}", *(f"{v['by_kind'][x]['rows']:,}（{v['by_kind'][x]['windows']:,}）" for x in ('S0', 'D', 'R')), f"{v['by_kind']['other']['rows']:,}（{v['by_kind']['other']['windows']:,}） {T[s]}"] for s, d in L.items() for k, v in d['table_one'].items()])
sp = lambda q: [mm(q['median']), mm(q['q90']), mm(q['q99']), mm(q['largest']), *(f'{n:,}' for n in q['over'].values())] if q['n'] else ['无'] * 7
o.append('ONE_SPAN'); table(['账本', '档', '跨度中位数', '0.9 分位', '0.99 分位', '最大', '超过 1 mm 的行', '超过 10 mm 的行', '超过 100 mm 的行'], [(lambda c: [short(s), STEP[k], *c[:-1], c[-1] + ' ' + T[s]])(sp(v['span_mm'])) for s, d in L.items() for k, v in d['table_one'].items()])
o.append('ONE_S0_SPAN'); table(['账本', '档', 'S0 并列行', '跨度中位数', '0.9 分位', '0.99 分位', '最大', '超过 1 mm', '超过 10 mm', '超过 100 mm'], [(lambda c: [short(s), STEP[k], v['by_kind']['S0']['rows'], *c[:-1], c[-1] + ' ' + T[s]])(sp(v['by_kind']['S0']['span_mm'])) for s, d in L.items() for k, v in d['table_one'].items()])
o.append('TWO_N1'); table(['账本', '零幅行', '有行的窗', '有行的窗平均', '按 5,858 窗平均', '中位数', '0.99 分位', '最大', '超过 0.1 mm 的窗', '超过 1 mm 的窗', '首选不同的行'], [(lambda q: ['N1 ' + short(s), f"{d['table_two_N1']['rows']:,}", f"{q['n']:,}", mm(q['mean']), mm(q['over_all_windows']['mean']), mm(q['median']), mm(q['q99']), mm(q['largest']), q['over']['0.1 mm'], q['over']['1 mm'], f"{d['zero_rows_other_first_choice']['N1']} {T[s]}"])(d['table_two_N1']['largest_distance_mm']) for s, d in L.items()])
if 20261006 in L:
    t = L[20261006]['table_two_N2']; o.append('TWO_N2'); table(['N2 06，每窗一个数', '按 5,858 窗平均', '中位数', '0.9 分位', '0.99 分位', '最大', '超过 1 mm 的窗', '超过 10 mm 的窗', '超过 100 mm 的窗'], [[n, mm(t[k]['mean']), mm(t[k]['median']), mm(t[k]['q90']), mm(t[k]['q99']), mm(t[k]['largest']), *list(t[k]['over'].values())[:-1], f"{list(t[k]['over'].values())[-1]} [T06]"] for n, k in (('S0 行的距离', 'S0'), ('替换行最大值', 'R_largest'), ('删除行最大值', 'D_largest'), ('S0 行加替换行最大值', 'S0_plus_R_largest'))]); o.append(f"windows {t['windows']} without R {t['windows_without_R']} without D {t['windows_without_D']} other first choice {L[20261006]['zero_rows_other_first_choice']}"); o.append('')
a = rows['table_three']; o.append('THREE'); table(['模态', '严格结果的分数', '原正式账本的分数', '分数差（单位）', '同编号模态平均距离（mm）', '同编号模态最大单坐标差（mm）'], [[m, f"{a['scores_strict'][m]:.8f}", f"{a['scores_ledger'][m]:.8f}", f"{a['score_difference_units'][m]:g}", mm(a['same_mode_apart_mm'][m]), mm(a['same_mode_largest_coordinate_mm'][m]) + ' [TR]'] for m in range(6)]); o.append(json.dumps({k: v for k, v in a.items() if 'mode' not in k and 'scores' not in k and 'units' != k[-5:]})); o.append('')
b = rows['table_four']; N = {'formal ledger': '正式账本', 'original batch': '原批', 'strict': '严格'}; pair = lambda p: ' 对 '.join(N.get(x, x) for x in p.split(' | ')); r = b['rows']; assert all(x['pairs'] == r[0]['pairs'] for x in r) and len(r) == 3
o.append('FOUR_PAIRS'); table(['两份结果', '行 1', '行 2', '行 3', '行 1，60 帧', '行 2，60 帧', '行 3，60 帧'], [[pair(p), *(f"{x['first30_mm'][i]:.4f}" for x in r), *(f"{x['sixty_mm'][i]:.3f}" for x in r[:2]), f"{r[2]['sixty_mm'][i]:.3f} [TR]"] for i, p in enumerate(r[0]['pairs'])])
o.append('FOUR_MODES'); table(['行', *(f'模态 {m}' for m in range(6)), '差最大的一对'], [[i + 1, *(f'{v:.4f}' for v in x['largest_by_mode_first30_mm']), pair(x['farthest_pair']) + ' [TR]'] for i, x in enumerate(r)])
o.append('FOUR_FRAMES'); table(['行', '第 1 到 10 帧', '第 11 到 20 帧', '第 21 到 30 帧'], [[i + 1, *('、'.join(f'{v:.3f}' for v in x['by_frame_all_modes_mm'][j:j + 10]) for j in (0, 10)), '、'.join(f'{v:.3f}' for v in x['by_frame_all_modes_mm'][20:]) + ' [TR]'] for i, x in enumerate(r)])
q = b['same_incoming_object']; z, z6 = q['zero_to_ledger_first30_mm'], q['zero_to_ledger_sixty_mm']; o.append('FOUR_OBJECT'); table(['该窗的零幅行', '行数', '前 30 帧中位数', '前 30 帧最大', '60 帧中位数', '60 帧最大'], [[n, z[k]['rows'], f"{z[k]['median']:.4f}", f"{z[k]['largest']:.4f}", f"{z6[k]['median']:.4f}", f"{z6[k]['largest']:.4f} [TR]"] for n, k in (('换入同一个对象的行', 'these'), ('其余行', 'others'))])
for i, x in enumerate(r): f = x['by_frame_all_modes_mm']; o.append(f"row {i + 1}: grows every frame {all(p < s for p, s in zip(f, f[1:]))}, distinct {x['distinct_results']}, same first choice {x['first_choices_all_the_same']}, median of 36 {sorted(x['first30_mm'])[17]:.4f} {sorted(x['first30_mm'])[18]:.4f}")
(R / 'TABLES.md').write_text('\n'.join(o) + '\n', encoding='utf-8'); print('WROTE', len(o), 'lines', sorted(L))
