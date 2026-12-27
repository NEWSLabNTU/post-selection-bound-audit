import json
import sys
for line in open(sys.argv[1], encoding='utf-8'):
    x = json.loads(line)
    if x.get('type') != 'result':
        continue
    r = x['result'] if isinstance(x['result'], dict) else json.loads(x['result'])
    print('---', len(r['findings']))
    if len(r['findings']) < 10:
        for f in r['findings']:
            print('*', f['severity'], '|', f['title'], '\n   WRONG', f['what_is_wrong'][:700], '\n   REPAIR', f['repair'][:500])
