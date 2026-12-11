#!/usr/bin/env python3
"""CL711: render the report tables from a fetched cl711_result.json (SHA checked first).  Numbers are copied by this
script, never by hand.  Type ids are labelled from the native map_infos keys of preprocess (deployed 201-264).
usage: python render_cl711_tables.py RESULT_JSON EXPECTED_SHA OUT_MD
"""
import hashlib
import json
import sys
from pathlib import Path

src, want, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
raw = src.read_bytes()
got = hashlib.sha256(raw).hexdigest()
print('RESULT_SHA observed %s expected %s %s' % (got, want, 'MATCH' if got == want else 'MISMATCH'))
assert got == want
r = json.loads(raw)
LABEL = {1: 'lane (FREEWAY)', 2: 'lane (SURFACE_STREET / UNSTRUCTURE)', 3: 'lane (BIKE_LANE)',
         6: 'road_line BROKEN_SINGLE_WHITE', 7: 'road_line SOLID_SINGLE_WHITE / ROAD_EDGE_SIDEWALK',
         8: 'road_line SOLID_DOUBLE_WHITE', 9: 'road_line BROKEN_SINGLE_YELLOW', 10: 'road_line BROKEN_DOUBLE_YELLOW',
         11: 'road_line SOLID_SINGLE_YELLOW', 12: 'road_line SOLID_DOUBLE_YELLOW', 13: 'road_line PASSING_DOUBLE_YELLOW',
         15: 'road_edge BOUNDARY_LINE', 16: 'road_edge BOUNDARY_MEDIAN', 17: 'stop_sign', 18: 'crosswalk',
         19: 'speed_bump', 0: 'type 0 (skipped / padding)'}
Q = ['p0', 'p5', 'p25', 'p50', 'p75', 'p95', 'p100']
L = []
w = L.append


def qrow(name, q, fmt='%.2f'):
    if not q or q.get('n', 0) == 0:
        return '| %s | 0 | %s |' % (name, ' | '.join('—' for _ in Q))
    return '| %s | %s | %s |' % (name, '{:,}'.format(q['n']), ' | '.join(fmt % q[k] for k in Q))


head = '| 行 | n | 最小 | 5% | 25% | 中位数 | 75% | 95% | 最大 |\n|---|---|---|---|---|---|---|---|---|'
w('status %s; scenes_listed %d; scenes_counted %d; scene_reads_verified %d' % (
    r['status'], r['scenes_listed'], r['scenes_counted'], r['scene_reads_verified']))
w('params %s' % json.dumps(r['params'], sort_keys=True))
w('\n### Q1 第 256 位与第 768 位那一段的距离（m）\n')
w(head)
w(qrow('d256 按样本键', r['Q1']['by_sample']['d256']))
w(qrow('d768 按样本键', r['Q1']['by_sample']['d768']))
w(qrow('d256 按场景（各场景样本中位数）', r['Q1']['by_scene_median']['d256']))
w(qrow('d768 按场景（各场景样本中位数）', r['Q1']['by_scene_median']['d768']))
w('\n### Q2 留下的段的有效点落在 Wayformer 方框内的占比（按样本键）\n')
w(head)
w(qrow('上限 768', r['Q2']['cap768'], '%.4f'))
w(qrow('上限 256', r['Q2']['cap256'], '%.4f'))
for key, title in (('candidates_by_scene', 'Q3(a) 截断前全部候选段（每个场景一次）'), ('kept_by_sample', 'Q3(b) 每个样本留下的段（按样本键）')):
    w('\n### %s\n' % title)
    w('| 类型 id | 含义 | 段数 | ≤2 点段数 | ≤2 点占比 | 1 点 | 2 点 | 20 点 | 20 点占比 | 混类段 |\n|---|---|---|---|---|---|---|---|---|---|')
    for t, v in sorted(r['Q3'][key].items(), key=lambda kv: int(kv[0])):
        h = v['valid_points_hist']
        w('| %s | %s | %s | %s | %.4f | %s | %s | %s | %.4f | %s |' % (
            t, LABEL.get(int(t), '?'), '{:,}'.format(v['segments']), '{:,}'.format(v['le2_count']), v['le2_share'],
            '{:,}'.format(h.get('1', 0)), '{:,}'.format(h.get('2', 0)), '{:,}'.format(h.get('20', 0)),
            h.get('20', 0) / v['segments'], '{:,}'.format(v['mixed_type_segments'])))
    w('\n完整直方图（有效点数: 段数）：\n')
    for t, v in sorted(r['Q3'][key].items(), key=lambda kv: int(kv[0])):
        w('- %s: %s' % (t, ', '.join('%s: %s' % (k, '{:,}'.format(n)) for k, n in sorted(v['valid_points_hist'].items(), key=lambda kv: int(kv[0])))))
w('\n### Q4 转换后场景里的原始折线（preprocess 之前）\n')
w('| 类型 id | 含义 | 条数 | 每条点数 最小 / 5% / 25% / 中位 / 75% / 95% / 最大 | 相邻点间距 m 最小 / 5% / 25% / 中位 / 75% / 95% / 最大 | 间距总数 | 间距 > 阈值 |\n|---|---|---|---|---|---|---|')
for t, v in sorted(r['Q4']['by_type_id'].items(), key=lambda kv: int(kv[0])):
    p, g = v['points_per_feature'], v['gap_m']
    ps = ' / '.join('%d' % p[k] for k in Q) if p.get('n') else '—'
    gs = ' / '.join('%.3f' % g[k] for k in Q) if g.get('n') else '—'
    w('| %s | %s | %s | %s | %s | %s | %s |' % (t, LABEL.get(int(t), '?'), '{:,}'.format(v['features']), ps, gs,
                                               '{:,}'.format(v['gaps_total']), '{:,}'.format(v['gaps_gt_thresh'])))
la = r['Q4']['lanes']
w('\n车道（id 1–3）：共 %s 条；点数 ≥ max_points_per_lane 的 %s 条（占比 %.4f，这些不重采样）；其中相邻点间距 %s 个，间距 > 阈值的 %s 个（占比 %s）。' % (
    '{:,}'.format(la['lanes']), '{:,}'.format(la['lanes_ge_limit']), la['share_lanes_ge_limit'],
    '{:,}'.format(la['gaps_in_ge_limit']), '{:,}'.format(la['gaps_gt_thresh_in_ge_limit']),
    ('%.6f' % la['share_gaps_gt_thresh_in_ge_limit']) if la['share_gaps_gt_thresh_in_ge_limit'] is not None else '—'))
w('\n原始类型字符串 → 类型 id → 条数（全部场景）：\n')
for a, b, n in r['Q4']['raw_types']:
    w('- `%s` → %s → %s' % (a, b, '{:,}'.format(n)))
w('\n### U4 / U5 交叉核对\n')
w('```\n%s\n```' % json.dumps(r['U4_cross_check'], indent=1, sort_keys=True))
out.write_text('\n'.join(L) + '\n', encoding='utf-8')
print('WROTE', out)
