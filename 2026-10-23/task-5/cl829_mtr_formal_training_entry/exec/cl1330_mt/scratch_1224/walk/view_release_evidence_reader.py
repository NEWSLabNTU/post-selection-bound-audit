import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
for k in d:
    if k in ('code',):
        continue
    print('==', k)
    print(json.dumps(d[k], ensure_ascii=False, indent=1)[:9000])
