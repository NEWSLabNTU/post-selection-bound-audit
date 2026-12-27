# -*- coding: utf-8 -*-
"""Print the structure of merged.json and two sample entries for scope 1."""
import json, collections, sys
sys.stdout.reconfigure(encoding='utf-8')
d = json.load(open('D:/Codex/2026-10-23/task-5/cl_mainline_novelty_deep_20261223/out/records/merged.json', encoding='utf-8'))
print(type(d).__name__, list(d.keys())[:20] if isinstance(d, dict) else len(d))
for k, v in (d.items() if isinstance(d, dict) else []):
    print(k, type(v).__name__, len(v) if hasattr(v, '__len__') else v)
P = d['papers'] if isinstance(d, dict) and 'papers' in d else d
P = list(P.values()) if isinstance(P, dict) else P
print(collections.Counter(tuple(sorted(p)) for p in P).most_common(4))
for k in ('scope', 'verdict', 'status', 'grade', 'level', 'read'):
    if any(k in p for p in P): print(k, collections.Counter(str(p.get(k)) for p in P).most_common(12))
for p in [p for p in P if str(p.get('scope')) == '1'][:3]: print(json.dumps(p, ensure_ascii=False, indent=1)[:2500])
