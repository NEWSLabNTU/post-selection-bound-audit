import json, sys
d = json.loads(open(sys.argv[1], encoding='utf-8').read())
print(sorted(d))
for k in ('conditions', 'disclosures', 'order_control', 'access_log', 'science', 'tables', 'counts', 'poll_seconds', 'mode'):
    print('==', k)
    v = d.get(k)
    if isinstance(v, list):
        for x in v:
            print('  *', x)
    else:
        print(json.dumps(v, ensure_ascii=False, indent=1)[:2500])
for s, v in d['ledgers'].items():
    for a, x in v.items():
        if isinstance(x, dict):
            print(s, a, {k: (sorted(y) if isinstance(y, dict) else y) for k, y in x.items()})
