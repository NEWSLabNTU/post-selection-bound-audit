"""Which roots do the 241 environment.json runtime files live under? PC only."""
import collections, json, sys
p = sys.argv[1]
e = json.load(open(p, encoding='utf-8'))
print({k: (v if not isinstance(v, (list, dict)) else type(v).__name__ + str(len(v))) for k, v in e.items()})
c = collections.Counter('/'.join(d['path'].split('/')[:7]) for d in e['runtime_files'])
for k, n in c.most_common():
    print(n, k)
