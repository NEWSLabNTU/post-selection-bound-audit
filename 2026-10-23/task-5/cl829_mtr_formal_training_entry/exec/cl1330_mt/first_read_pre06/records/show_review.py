import json, sys
t = open(sys.argv[1], encoding='utf-8').read()
i = t.index('[{"key"') if '[{"key"' in t else None
d = json.JSONDecoder()
if i is None:
    x = json.loads(t); r = x['result'] if isinstance(x, dict) else x
    r = json.loads(r) if isinstance(r, str) else r
else:
    r = d.raw_decode(t[i:])[0]
json.dump(r, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k in r:
    print('=====', k['key'], len(k['findings']))
    v = {x['title']: x for x in (k['verdicts'] or [])}
    for f in k['findings']:
        y = v.get(f['title'], {})
        print('--', f['severity'], '|', f['title'], '\n   VERDICT', y.get('real'), y.get('severity'), '|', (y.get('reason') or '')[:int(sys.argv[3])])
