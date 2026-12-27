import json, sys
t = open(sys.argv[1], encoding='utf-8').read()
i = t.index('{"repair"') if '{"repair"' in t else t.index('{')
x = json.JSONDecoder().raw_decode(t[i:])[0]
x = x.get('result', x)
part = x[sys.argv[2]]
if len(sys.argv) > 3:
    for k in ('checked', 'not_checked'):
        print('##', k)
        for l in part[k]:
            print('-', l)
else:
    for f in part['findings']:
        print('=====', f['level'], '|', f['where'], '\n', f['what'], '\nEVIDENCE', f['evidence'], '\nFIX', f['fix'])
