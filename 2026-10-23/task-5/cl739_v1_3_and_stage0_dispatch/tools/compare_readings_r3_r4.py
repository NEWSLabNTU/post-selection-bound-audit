"""CL739 supplement 08 check: list every JSON path where two supp07_readings.json files differ (r3 vs r4)."""
import json, sys
def walk(a, b, p, out):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append('%s.%s (%s)' % (p, k, 'only r4' if k not in a else 'only r3'))
            else:
                walk(a[k], b[k], '%s.%s' % (p, k), out)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, '%s[%d]' % (p, i), out)
    elif a != b:
        out.append(p)
r3, r4 = json.load(open(sys.argv[1], encoding='utf-8')), json.load(open(sys.argv[2], encoding='utf-8'))
out = []
walk(r3, r4, '', out)
leaf = sorted({o.split('.')[-1].split(' ')[0] for o in out})
print('differing_paths=%d distinct_leaf_keys=%s' % (len(out), leaf))
for o in out:
    print('  ' + o)
