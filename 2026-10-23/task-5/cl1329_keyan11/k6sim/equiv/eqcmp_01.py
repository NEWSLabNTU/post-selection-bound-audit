"""Research 11, CL1329. Compare the per-group result digests written by k6groups_01/02.py for
several code trees on the same synthetic world. Reads only those jsonl files.
Usage: python3 -I -B eqcmp_01.py <reference.jsonl> <other.jsonl> [<other.jsonl> ...]
"""
import json, sys


def load(path):
    groups, extra = {}, {}
    with open(path) as f:
        for line in f:
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get('event') == 'group':
                groups[r['index']] = r
            elif r.get('event') in ('start', 'groups_done', 'diagnosis', 'diagnosis_error', 'end', 'result'):
                extra[r['event']] = r
    return groups, extra


ref, ref_x = load(sys.argv[1])
print('reference', sys.argv[1], 'groups', len(ref), 'tree', ref_x.get('start', {}).get('tree'))
for path in sys.argv[2:]:
    g, x = load(path)
    both = sorted(set(ref) & set(g))
    same = [i for i in both if ref[i]['digest'] == g[i]['digest'] and ref[i]['key'] == g[i]['key']]
    diff = [i for i in both if i not in same]
    keys = [tuple(ref[i]['key']) for i in both]
    print('==', path, 'groups', len(g), 'tree', x.get('start', {}).get('tree'))
    print('compared', len(both), 'equal', len(same), 'different', len(diff), 'first different', diff[:5])
    print('of the compared: zero dose', sum(k[1] == 'P0' for k in keys), 'P1', sum(k[1] == 'P1' for k in keys),
          'P2', sum(k[1] == 'P2' for k in keys), 'break b=1', sum(k[3] == 1 for k in keys),
          'j=0 rows', sum(k[0] == 0 for k in keys), 'streams j', len({k[0] for k in keys}))
    print('moved windows summed over compared groups and seeds', sum(v[1] for i in both for v in ref[i]['moves'].values()),
          'effective', sum(v[2] for i in both for v in ref[i]['moves'].values()),
          'groups with any effective move', sum(any(v[2] for v in ref[i]['moves'].values()) for i in both))
    print('acted counts equal in all compared', all(ref[i]['acted'] == g[i]['acted'] for i in both),
          'passing equal', all(ref[i]['passing'] == g[i]['passing'] for i in both),
          'distinct passing sets', sorted({tuple(ref[i]['passing']) for i in both}))
    print('seconds per group: reference %.1f, this %.1f' % (
        sum(ref[i]['seconds'] for i in both) / max(1, len(both)), sum(g[i]['seconds'] for i in both) / max(1, len(both))))
    for name in ('groups_done', 'diagnosis', 'diagnosis_error'):
        a, b = ref_x.get(name), x.get(name)
        if a or b:
            pick = lambda r: None if r is None else {k: r[k] for k in ('chain', 'digest', 'count', 'type', 'text', 'joint_support') if k in r}
            print(name, 'reference', pick(a), '| this', pick(b), '| equal', pick(a) == pick(b))
    if 'result' in ref_x and 'result' in x:
        print('zero-group result line equal', ref_x['result'] == x['result'])
    cache = [(i, g[i]['count_cache']['entries'], g[i]['count_cache']['bytes'], g[i]['count_cache']['keys_n'], g[i]['ru_maxrss_bytes'])
             for i in sorted(g) if g[i].get('count_cache')]
    if cache:
        print('count cache after group (index, entries, bytes, n values, peak RSS):')
        for row in cache[:3] + cache[-3:]:
            print('  ', row)
        print('entries: min %d max %d; bytes max %d; first group with the final entry count %d' % (
            min(c[1] for c in cache), max(c[1] for c in cache), max(c[2] for c in cache),
            next(c[0] for c in cache if c[1] == cache[-1][1])))
