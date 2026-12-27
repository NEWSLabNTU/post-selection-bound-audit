import json, sys
base = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/stops/rows/'
area = sys.argv[1]
d = json.load(open(base + area + '.json', encoding='utf-8'))
mode = sys.argv[2]
rows = d if isinstance(d, list) else d.get('entries') or d.get('rows') or d
if mode == 'keys':
    print(type(d).__name__, list(d.keys()) if isinstance(d, dict) else len(d))
    r = rows[0] if isinstance(rows, list) else None
    print(json.dumps(r, ensure_ascii=False, indent=1))
    import collections
    print(collections.Counter((x.get('kind'), x.get('main_state')) for x in rows))
else:
    want = set(sys.argv[3].split(',')) if len(sys.argv) > 3 else None
    for x in rows:
        sel = x.get('main_state') in ('没封存', '主表没写出') or x.get('kind') in ('LABEL', 'BOTH')
        if mode == 'sel' and not sel: continue
        if mode == 'rest' and sel: continue
        if want and x.get('id') not in want: continue
        print('-----', 'SEL' if sel else 'rest')
        for k, v in x.items():
            print(f'{k}: {json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v}')
