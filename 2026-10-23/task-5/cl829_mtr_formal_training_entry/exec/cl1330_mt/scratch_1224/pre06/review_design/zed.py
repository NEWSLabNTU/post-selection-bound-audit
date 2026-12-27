import json, math
import numpy as np
for p, tag in (('qab.jsonl', '.9,60'), ('qab.jsonl', '.45,30'), ('qnull.jsonl', '.9,60'), ('snull.jsonl', '.9,60')):
    r = [json.loads(x) for x in open(p)]
    r = [x for x in r if tag in x['truth']]
    z = np.array([x['W4'][0] / ((x['W4'][2] - x['W4'][1]) / 3.92) for x in r])
    print(p, tag, 'W4 in standard errors: mean %.2f sd %.2f min %.2f max %.2f' % (z.mean(), z.std(ddof=1), z.min(), z.max()), '| normal guess of missing: P(z<1.96) = %.3f, P(|z|>1.96) = %.3f' % (.5 * math.erfc((z.mean() - 1.96) / z.std(ddof=1) / 2 ** .5), .5 * math.erfc((z.mean() + 1.96) / z.std(ddof=1) / 2 ** .5) + .5 * math.erfc((1.96 - z.mean()) / z.std(ddof=1) / 2 ** .5)))
