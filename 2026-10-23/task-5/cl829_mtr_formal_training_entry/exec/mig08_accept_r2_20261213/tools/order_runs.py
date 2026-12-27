"""In which file order does the seed-08 training walk its 20 input files, and where is it now?  Read-only; opens the frozen order file and the batch log only.
usage (142): python3 -I -S -B - < order_runs.py"""
import json
import time

CFG = '/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/MTR_NUPLAN_S20261008_CANDIDATE.json'
cfg = json.load(open(CFG))


def find(o, key):
    if isinstance(o, dict):
        if key in o and isinstance(o[key], dict) and str(o[key].get('path', '')).endswith('order_20261008.jsonl'):
            return o[key]
        for v in o.values():
            r = find(v, key)
            if r:
                return r
    return None


roots = [r['root_id'] for r in cfg['fields']['train_roots']['value']]
order = find(cfg, 'order')['path']
t = time.time()
runs, n = [], 0
for line in open(order):
    r = json.loads(line)['root_id']
    if not runs or runs[-1][0] != r:
        runs.append([r, n, 0])
    runs[-1][2] += 1
    n += 1
print('rows', n, 'batches of 64', -(-n // 64), 'runs', len(runs), 'distinct roots', len({x[0] for x in runs}), 'read s %.1f' % (time.time() - t))
for r, start, length in runs[:40]:
    print('file %2d  batches %6d - %6d  rows %d' % (roots.index(r) + 1, start // 64, (start + length) // 64, length))
