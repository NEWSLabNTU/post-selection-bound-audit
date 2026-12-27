import json, math
from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06')
x = json.loads((R / 'RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json').read_text('utf-8'))
def walk(o, p=''):
    if isinstance(o, dict):
        if 'kept43.py' in o or 'seed41.py' in o:
            print('programs at', p or '/', len(o))
        for k, v in o.items():
            walk(v, p + '/' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, p + '/%d' % i)
    elif isinstance(o, str) and ('signed/' in o or 'TO_BE_FILLED' in o):
        print(p, '=', o[-110:])
walk(x)
print(x.get('counts'))
# rounding outward
f = lambda v: math.floor(v * 1000) / 1000
c = lambda v: math.ceil(v * 1000) / 1000
n = json.loads((R / 'records/site/final/NUMBERS.json').read_text('utf-8'))
for w, d in n.items():
    for k, (m, a, b) in d['band'].items():
        print(w, k, '%.3f [%.3f, %.3f]' % (m, f(a), c(b)))
t = [i / 30 for i in range(1, 31)]
s = [u + u * u for u in t]
print('A at three seconds, mm', 30 * 2 / (sum(s) / 30))
import re
out = [l for l in (R / 'records/TRIALS_CITED.txt').read_text('utf-8').split('\n') if l.startswith('null')]
seen = {}
for l in out:
    k = l.split(',')[0]
    g = re.findall(r'(W4|W2)\s+(-?[\d.]+) \[\s*(-?[\d.]+)\s+(-?[\d.]+)\]', l)
    seen[k] = {a: ('below' if float(hi) < 0 else 'above' if float(lo) > 0 else 'zero') for a, m, lo, hi in g}
print(len(seen), [k for k, v in seen.items() if v['W4'] != 'zero'], [k for k, v in seen.items() if v['W2'] != 'zero'])
print('label-free pass: MB/s', 297266096345 / 22702 / 1e6, 'under 40 MB/s alone, h', 297266096345 / 40e6 / 3600)
print('662 MiB in 1e6 bytes', 662 * 2**20 / 1e6)
