"""Per record: 142 canon digests vs 241 variant A (cleared ego) and C (uncleared training branch).
usage: python -I -B compare_canon.py CANON_142_CONSOLE CANON_241_CONSOLE"""
import json, sys
def load(p):
    out = {}
    for l in open(p, encoding='utf-8'):
        if l.startswith('CANON {'):
            r = json.loads(l[6:]); out[(r['scenario_id'], r['host'])] = r
    return out
a, b = load(sys.argv[1]), load(sys.argv[2])
keys = sorted({k for k, h in a})
tot = {}
for k in keys:
    r = a[(k, '142')]
    line = ['REC', k, 'n_valid_at_20=%d' % r['n_valid_at_20']]
    for v in ('241A', '241C'):
        o = b.get((k, v))
        res = '-'.join('%s:%s' % (f[0], 'Y' if o and o[f] == r[f] else 'N') for f in ('valid_in_order', 'rest_as_set', 'all_as_set'))
        line.append('%s %s' % (v, res)); tot.setdefault((v, res), 0); tot[(v, res)] += 1
    print(' '.join(line))
print('RECORDS', len(keys))
for (v, res), n in sorted(tot.items()):
    print('COUNT', v, res, n)
