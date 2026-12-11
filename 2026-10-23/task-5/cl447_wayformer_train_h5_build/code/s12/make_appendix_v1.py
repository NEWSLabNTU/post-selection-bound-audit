#!/usr/bin/env python3
"""Tables of the supplement 12 report from the stored outputs; every total is checked against summary.json.
argv: <evidence/s12/out> <out .md>"""
import csv
import hashlib
import json
import os
import sys

D = sys.argv[1]
S = json.load(open(os.path.join(D, 'summary.json')))
for name, want in S['outputs'].items():
    if hashlib.sha256(open(os.path.join(D, name), 'rb').read()).hexdigest() != want:
        sys.exit('sha differs: ' + name)
load = lambda n: [json.loads(l) for l in open(os.path.join(D, n + '_diff_records.jsonl'))]
R, M = load('set'), load('map')
A = list(csv.DictReader(open(os.path.join(D, 'set_diff_agents.csv'), newline='')))
checks = [('set records', len(R), S['counts']['set_differs']), ('map records', len(M), S['counts']['map_differs']),
          ('agents', len(A), S['swapped_agents']['total']),
          ('invalid agents', sum(a['valid_at_frame21'] == '0' for a in A), S['swapped_agents']['invalid_at_frame21']),
          ('agents in records', sum(len(r['only_reference']) + len(r['only_candidate']) for r in R), len(A)),
          ('map positions', sum(len(r['changed_positions']) for r in M), S['findings']['map:changed_positions'])]
for name, got, want in checks:
    print('%s %s %s %s' % (name, got, want, 'OK' if got == want else 'DIFFERS'))
if any(g != w for _, g, w in checks):
    sys.exit(1)
short = lambda g: g.split('_sample-')[-1]


def cell(items):
    return '<br>'.join('`%s` %s %s' % (a['id'], '有效' if a['valid_at_frame21'] else '无效',
                                        '1e10' if a['key'] == 1e10 else repr(a['key'])) for a in items)


o = ['# CL447 补充 12 附表', '', '由 `code/s12/make_appendix_v1.py` 从 `evidence/s12/out/` 生成。样本名省略前缀 `train-s02-batch-0001_sample-`。', '',
     '## A. 被选集合不同的 %d 条样本' % len(R), '',
     '每个智能体依次给出：ID、当前帧（第 21 帧）是否有效、排序所用的距离值。', '',
     '| # | 样本 | 场景 | 中心智能体 | 当前帧有效数 / 候选数 | 只在参照（243） | 只在候选（142） |', '|--:|---|---|---|--:|---|---|']
for i, r in enumerate(R, 1):
    o.append('| %d | %s | `%s` | `%s` | %d / %d | %s | %s |' % (i, short(r['group']), r['scenario_id'], r['center_objects_id'],
             r['valid_at_frame21'], r['candidates'], cell(r['only_reference']), cell(r['only_candidate'])))
o += ['', '## B. 地图换序的 %d 条样本' % len(M), '',
      '每个换序位置给出：槽位、两边相同的距离值、不同的列（`map_polylines` 的列号）。', '', '| # | 样本 | 换序位置 |', '|--:|---|---|']
for i, r in enumerate(M, 1):
    o.append('| %d | %s | %s |' % (i, short(r['group']), '<br>'.join('%d: %r（列 %s）%s' % (p['slot'], p['reference_key'],
             ','.join(map(str, p['differing_columns'])), '' if p['same_key'] else ' 距离不同') for p in r['changed_positions'])))
open(sys.argv[2], 'x', encoding='utf-8', newline='\n').write('\n'.join(o) + '\n')
