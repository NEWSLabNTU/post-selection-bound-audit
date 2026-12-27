import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
for k, v in d.items():
    s = json.dumps(v, ensure_ascii=False)
    print(k, ':', s[:420] if k not in ('code', 'inputs', 'ledgers', 'tables') else '(%d chars)' % len(s))
