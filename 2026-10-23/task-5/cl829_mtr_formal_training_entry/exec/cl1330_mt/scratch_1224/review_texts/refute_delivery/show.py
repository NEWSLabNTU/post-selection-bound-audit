import json, sys
for f in sys.argv[1:]:
    print('=====', f)
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        d = json.loads(l)
        r = d.get('result')
        print('---', i, {k: (v if len(str(v)) < 120 else str(v)[:120]) for k, v in d.items() if k != 'result'})
        if r is not None:
            print(json.dumps(r, ensure_ascii=False, indent=1) if not isinstance(r, str) else r)
