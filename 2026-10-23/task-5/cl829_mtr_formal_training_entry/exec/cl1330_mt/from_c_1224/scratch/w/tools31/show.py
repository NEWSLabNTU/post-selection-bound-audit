"""Print the two reviews in full."""
import json, sys
t = open(sys.argv[1], encoding='utf-8').read()
i = t.index('{"numbers"') if '{"numbers"' in t else t.index('{')
d = json.JSONDecoder().raw_decode(t[i:])[0]
d = d.get('result', d)
for part in sys.argv[2:]:
    x = d[part]
    for f in x['findings']:
        print('=====', part, f['level'], '|', f['where'], '\nWHAT', f['what'], '\nEVIDENCE', f['evidence'], '\nFIX', f['fix'])
    print('----- checked'); print('\n'.join('* ' + c for c in x['checked']))
    print('----- not checked'); print('\n'.join('* ' + c for c in x['not_checked']))
