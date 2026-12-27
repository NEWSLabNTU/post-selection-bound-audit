import json, sys
for p in sys.argv[1:]:
    r = [json.loads(x) for x in open(p)]
    for tag in sorted({','.join(x['truth'].split(',')[1:]) + '|' + x.get('fault', '') for x in r}):
        q = [x for x in r if ','.join(x['truth'].split(',')[1:]) + '|' + x.get('fault', '') == tag]
        for w in ('W4', 'W2', 'W1'):
            v = [x[w] for x in q if x[w]]
            if v:
                print(p, tag, w, 'truths', len(v), 'mean of points %.3f' % (sum(a[0] for a in v) / len(v)), 'points below 0:', sum(a[0] < 0 for a in v), '| band below 0:', sum(a[2] < 0 for a in v), 'above 0:', sum(a[1] > 0 for a in v), 'zero inside:', sum(a[1] <= 0 <= a[2] for a in v))
        both = [x for x in q if x['W2']]
        if both:
            print(p, tag, 'either W4 or W2 without zero:', sum(not (x['W4'][1] <= 0 <= x['W4'][2] and x['W2'][1] <= 0 <= x['W2'][2]) for x in both), 'of', len(both), '| both above:', sum(x['W4'][1] > 0 and x['W2'][1] > 0 for x in both))
