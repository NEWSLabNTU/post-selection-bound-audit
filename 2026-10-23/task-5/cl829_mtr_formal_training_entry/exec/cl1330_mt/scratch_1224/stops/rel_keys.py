import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
print(sorted(d)); print(d['kind'], d['mode'], d['science'], d['root'], d['labels'], d['counts'])
print(json.dumps(d['inputs'])[:900]); print(json.dumps(d['tables'])[:900])
for s, a in d['ledgers'].items():
    print(s, {k: v['root'] for k, v in a.items() if isinstance(v, dict)})
