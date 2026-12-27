import json
import sys
for q in open(sys.argv[1], encoding='utf-8'):
    d = json.loads(q)
    r = d.get('result', d.get('value'))
    print('##', {k: (v if len(str(v)) < 120 else '...') for k, v in d.items() if k not in ('result', 'value')})
    if r is not None:
        print(json.dumps(r, ensure_ascii=False, indent=1)[:int(sys.argv[2])])
