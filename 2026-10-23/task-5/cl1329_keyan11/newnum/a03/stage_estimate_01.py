"""PC, read-only. Real first group of a03, estimated from the one-fifth comparison on 241.
usage: python -I -B stage_estimate_01.py <saved stdout of stageread241_01.sh>"""
import re, sys
from pathlib import Path
t = Path(sys.argv[1]).read_text('utf-8'); G = {m[0]: float(m[1]) for m in re.findall(r'^(\w+)\.jsonl GROUP G ([0-9.]+)', t, re.M)}
by = {m[0]: eval(m[1]) for m in re.findall(r"^(\w+)\.jsonl GROUP .*? by (\{.*?\})", t, re.M)}; ne = {m[0]: eval(m[1]) for m in re.findall(r"nested (\{.*?\})", t) and re.findall(r"^(\w+)\.jsonl GROUP .*nested (\{.*?\})", t, re.M)}
full = 1361.03                       # a03 tree, full size synthetic, 241, record 9895
real = {'7.4': 7603.0, '7.6': 8069.0, '7.8': 8508.0}   # a02 real seconds on one core for c = 7.4, 7.6, 7.8 cores in the training, a02_segments_01.py
print('one-fifth G', G)
for k in by: print(k, 'by stage x5', {a: round(5 * v, 1) for a, v in by[k].items()}, 'nested x5', {a: round(5 * v, 1) for a, v in ne[k].items()})
n = [v for k, v in G.items() if k.startswith('N')]
print('linear scaling check: a03 tree one-fifth x5', [round(5 * v, 1) for v in n], 'against full', full, 'ratio', [round(full / (5 * v), 4) for v in n])
if 'O_01' in G:
    for s, lab in ((1.0, 'x5'), (full / (5 * sum(n) / len(n)), 'x5 and the same size correction as the a03 tree')):
        o = 5 * G['O_01'] * s
        print('old code without training, full size', lab, round(o, 1))
        for c, r in real.items(): print('   a02 real', r, '(c', c, ') real/synthetic %.3f' % (r / o), '-> a03 real first group %.0f s' % (full * r / o), '| limit 1650 s | load allowed up to %.3f' % (1650 / full))
