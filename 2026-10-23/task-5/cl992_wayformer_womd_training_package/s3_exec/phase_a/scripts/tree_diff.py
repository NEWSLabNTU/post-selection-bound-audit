#!/usr/bin/env python3
"""CL992-S3 phase A: files of the bound trees that differ between the tree CL211 used on 241 (AutoBot nuPlan
seed 20261008 config, as saved in cl211_logs/shards/00008/nuplan_values.json, printed in #6112) and the tree the
Wayformer nuPlan seed 20261008 config names on 142 (#2164 config dump, #2165 sha256sum output).
Reads only the saved console records.  Writes records/TREE_DIFF.txt.
Run:  python -I -B tree_diff.py <records dir>
"""
import json
import re
import sys
from pathlib import Path

REC = Path(sys.argv[1])
out = []


def say(s=''):
    out.append(s)
    print(s)


def block(path, begin, end):
    text = path.read_text(encoding='utf-8', errors='replace')
    i = text.index(begin) + len(begin)
    j = text.index(end, i)
    return text[i:j]


nv = json.loads(block(REC / 's1_241_a.console.txt', '=== nuplan_values.json 00008 BEGIN', '=== nuplan_values.json 00008 END'))
a_src = nv['bound_source_sha256']
a_imp = nv.get('bound_import_sha256', {})

# 142 config: #2164 printed formal-s20261008-v1.json between the two markers below
doc = json.loads(block(REC / 's1_142_a.console.txt', '=== baseline config text BEGIN', '=== baseline config text END'))
fields = doc['fields'] if 'fields' in doc else doc
val = {k: (v['value'] if isinstance(v, dict) and 'value' in v else v) for k, v in fields.items()}
b_src_cfg = val['bound_source_sha256']
b_imp = val.get('bound_import_sha256', {})

b_src_obs = {}
for line in block(REC / 's1_142_b.console.txt', '=== bound UniTraj sources sha256', '=== unitraj/datasets listing').splitlines():
    p = line.split()
    if len(p) == 2 and re.fullmatch(r'[0-9a-f]{64}', p[0]):
        b_src_obs[p[1]] = p[0]

say('A = CL211 tree on 241 (nuplan_values.json bound_source_sha256, %d files)' % len(a_src))
say('B = 142 tree (config bound_source_sha256, %d files; observed sha256sum on 142, %d files)' % (len(b_src_cfg), len(b_src_obs)))
say('B config vs B observed: %s' % ('all equal' if all(b_src_obs.get(k) == v for k, v in b_src_cfg.items()) else
                                    {k: (v, b_src_obs.get(k)) for k, v in b_src_cfg.items() if b_src_obs.get(k) != v}))
say()
say('%-45s %-10s %-10s %s' % ('bound source file', 'A', 'B', 'status'))
for k in sorted(set(a_src) | set(b_src_obs)):
    a, b = a_src.get(k), b_src_obs.get(k)
    st = 'equal' if a == b else ('only A' if b is None else 'only B' if a is None else 'DIFFERENT')
    say('%-45s %-10s %-10s %s' % (k, (a or '-')[:8], (b or '-')[:8], st))
say()
say('bound imported modules (from the two configs; A = CL211 nuPlan AutoBot values, B = 142 Wayformer config)')
say('%-50s %-10s %-10s %s' % ('module file', 'A', 'B', 'status'))
for k in sorted(set(a_imp) | set(b_imp)):
    a, b = a_imp.get(k), b_imp.get(k)
    st = 'equal' if a == b else ('only A' if b is None else 'only B' if a is None else 'DIFFERENT')
    say('%-50s %-10s %-10s %s' % (k, (a or '-')[:8], (b or '-')[:8], st))
(REC / 'TREE_DIFF.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('WROTE', REC / 'TREE_DIFF.txt')
