import json, sys
for x in map(json.loads, open(sys.argv[1], encoding='utf-8')):
    d = x['d']; h = d.get('handed') or {}
    print(' ', x['id'], '->', d['first'], [{k: v for k, v in q.items() if k in ('open', 'changed', 'unlogged', 'differs', 'rc')} for q in d['question']], 'judged', h.get('judged'), 'changed', h.get('changed'), 'unlogged', h.get('unlogged'))
