"""Render counts.json into markdown tables (numbers only). Reads only composition_meta_v1/out/counts.json."""
import sys, json
sys.dont_write_bytecode = True
from pathlib import Path
OUT = Path('/root/autodl-tmp/composition_meta_v1/out')
R = json.loads((OUT / 'counts.json').read_text(encoding='utf-8'))
CITIES = ['las_vegas', 'us-ma-boston', 'us-pa-pittsburgh-hazelwood', 'sg-one-north']; TYPES = ['vehicle', 'pedestrian', 'bicycle']
TN = dict(vehicle='车辆', pedestrian='行人', bicycle='自行车')
L = []
def tbl(head, rows): L.append('| ' + ' | '.join(head) + ' |'); L.append('|' + '---|' * len(head)); [L.append('| ' + ' | '.join(str(x) for x in r) + ' |') for r in rows]; L.append('')
def ct(d, total=True):
    rows = [[c] + [d[c][t] for t in TYPES] + [sum(d[c].values())] for c in CITIES]
    if total: rows.append(['合计'] + [sum(d[c][t] for c in CITIES) for t in TYPES] + [sum(sum(d[c].values()) for c in CITIES)])
    return rows
def rt(d): return [[c] + ['—' if d[c][t] is None else d[c][t] for t in TYPES] for c in CITIES]
H = ['城市'] + [TN[t] for t in TYPES] + ['合计']
for m in ['SF', 'WF']:
    M = R['models'][m]; B = M['B']; A = M['A']
    L.append(f'## {m}\n'); L.append('### B1 总量\n')
    tbl(['城市', 'recordings', '窗口', '依赖组 G'], [[c, B['totals']['by_city'][c]['recordings'], B['totals']['by_city'][c]['windows'], B['totals']['by_city'][c]['groups']] for c in CITIES] + [['合计', B['totals']['recordings'], B['totals']['windows'], B['totals']['groups']]])
    L.append('### B2 组规模\n')
    tbl(['量', 'min', '中位', '均值', 'max'], [['每组 recordings', B['group_size_recordings']['min'], B['group_size_recordings']['median'], B['group_size_recordings']['mean'], B['group_size_recordings']['max']],
                                            ['每组窗口', B['group_size_windows']['min'], B['group_size_windows']['median'], B['group_size_windows']['mean'], B['group_size_windows']['max']]])
    tbl(['每组窗口数'] + list(B['group_size_windows']['histogram']), [['组数'] + list(B['group_size_windows']['histogram'].values())])
    L.append(f"窗口最多的组占全部窗口：{B['largest_group_window_fraction']}（{B['group_size_windows']['max']}/{B['totals']['windows']}）\n")
    L.append(f"### B3 截断外候选 Σc_w = {B['sum_c_w']}\n"); tbl(H, ct(B['c_w_by_city_type']))
    L.append('### B4 供体池：非 ego、20 帧有效的 agent 实例数\n'); tbl(H, ct(B['donor_instances_by_city_type']))
    L.append('去重轨迹数（recording + track token）\n'); tbl(H, ct(B['donor_unique_tracks_by_city_type']))
    C = M['C']
    for s in ['2/3', '3/5', '1/2']:
        X = C[s]; T, D = X['T'], X['D']
        L.append(f'### C  s = {s}（{m}）\n')
        tbl(['城市', '组数 n', 'n_T', 'n_D', 'T recordings', 'T 窗口', 'D recordings', 'D 窗口'],
            [[c, X['per_city_n'][c]['n'], X['per_city_n'][c]['n_T'], X['per_city_n'][c]['n'] - X['per_city_n'][c]['n_T'], T['by_city'][c]['recordings'], T['by_city'][c]['windows'], D['by_city'][c]['recordings'], D['by_city'][c]['windows']] for c in CITIES if c in X['per_city_n']]
            + [['合计', T['groups'] + D['groups'], T['groups'], D['groups'], T['recordings'], T['windows'], D['recordings'], D['windows']]])
        L.append(f"T 组数 {T['groups']}{'（<20）' if X['T_groups_lt_20'] else ''}；D 组数 {D['groups']}{'（<20）' if X['D_groups_lt_20'] else ''}；n_T<20 的城市：{', '.join(X['cities_T_groups_lt_20']) or '无'}\n")
        L.append(f"a. T 截断外候选 Σc_w = {T['sum_c_w']}\n"); tbl(H, ct(T['c_w_by_city_type']))
        L.append('b. D 供体实例数\n'); tbl(H, ct(D['donor_instances_by_city_type'])); L.append('b. D 去重供体轨迹数\n'); tbl(H, ct(D['donor_unique_tracks_by_city_type']))
        L.append('c. D 去重供体轨迹数 / T 截断外候选数\n'); tbl(['城市'] + [TN[t] for t in TYPES], rt(X['ratio_D_unique_donors_over_T_c']))
        L.append(f"d. 互换（D 作目标、T 作供体）：D Σc_w = {D['sum_c_w']}\n"); tbl(H, ct(D['c_w_by_city_type']))
        L.append('d. T 供体实例数\n'); tbl(H, ct(T['donor_instances_by_city_type'])); L.append('d. T 去重供体轨迹数\n'); tbl(H, ct(T['donor_unique_tracks_by_city_type']))
        L.append('d. T 去重供体轨迹数 / D 截断外候选数\n'); tbl(['城市'] + [TN[t] for t in TYPES], rt(X['swapped']['ratio_T_unique_donors_over_D_c']))
    L.append(f"单组城市（不参与拆分）：{C['single_group_cities'] or '无'}；无组城市：{C['empty_cities'] or '无'}\n")
(OUT / 'tables.md').write_text('\n'.join(L), encoding='utf-8'); print('ok', len(L))
