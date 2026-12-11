import hashlib, json, os, sys
new, old = sys.argv[1], sys.argv[2]          # new: test-1 dir, old: CL152 dir on 241
def h(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
files = ['T1_B1.csv', 'T2_B2.csv', 'T3_B4.csv', 'T4_B5.csv', 'T5_B9.csv', 'BANDS.json', 'window_quantities.csv', 'RUN_CHECKS.json']
res = {'files': {}}
for f in files:
    a, b = os.path.join(new, 'out', f), os.path.join(old, 'out', f)
    res['files'][f] = {'new': h(a) if os.path.exists(a) else None, 'cl152': h(b), 'identical': os.path.exists(a) and h(a) == h(b)}
a, b = os.path.join(new, 'PREFLIGHT.json'), os.path.join(old, 'PREFLIGHT.json')
res['files']['PREFLIGHT.json'] = {'new': h(a), 'cl152': h(b), 'identical': h(a) == h(b)}
# RUN_CHECKS.json: list every differing key path (values are not printed)
def paths(o, p=''):
    if isinstance(o, dict):
        out = {}
        for k, v in o.items(): out.update(paths(v, p + '/' + k))
        return out
    return {p: o}
if os.path.exists(os.path.join(new, 'out', 'RUN_CHECKS.json')):
    x = paths(json.load(open(os.path.join(new, 'out', 'RUN_CHECKS.json'))))
    y = paths(json.load(open(os.path.join(old, 'out', 'RUN_CHECKS.json'))))
    res['run_checks_differing_keys'] = sorted(k for k in set(x) | set(y) if x.get(k) != y.get(k))
print(json.dumps(res, indent=1, sort_keys=True))
