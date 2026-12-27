"""The rehearsal's two result files (synthetic labels) against those of the second version's rehearsal: every number and text, named differences only.
usage: compare_numbers.py ROOT_BEFORE ROOT...      must be equal except the config digest (the config names its log folder) and the timing"""
import hashlib
import json
import sys


def flat(x, p=''):
    if isinstance(x, dict):
        for k in x:
            yield from flat(x[k], p + '/' + k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from flat(v, '%s/%d' % (p, i))
    else:
        yield p, repr(x)


bad = 0
for root in sys.argv[2:]:
    for n in ('RESULTS_MAIN.json', 'RESULTS_DESCRIPTIVE.json'):
        a, b = (dict(flat(json.load(open('%s/%s' % (r, n), encoding='utf-8')))) for r in (sys.argv[1], root))
        d = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
        other = [k for k in d if k != '/config_sha256' and not k.startswith('/timing/')]
        bad += bool(other)
        print('%s %s: %d values, different: %s | expected only the config digest and the timing | %s' % (root[-28:], n, len(a), d, 'DIFFERENT' if other else 'OK'))
    h = [hashlib.sha256(open(r + '/SCENE_TOTALS_MAIN.csv', 'rb').read()).hexdigest() for r in (sys.argv[1], root)]
    bad += h[0] != h[1]
    print('%s SCENE_TOTALS_MAIN.csv | expected %s | observed %s | %s' % (root[-28:], h[0], h[1], 'OK' if h[0] == h[1] else 'DIFFERENT'))
sys.exit(1 if bad else 0)
