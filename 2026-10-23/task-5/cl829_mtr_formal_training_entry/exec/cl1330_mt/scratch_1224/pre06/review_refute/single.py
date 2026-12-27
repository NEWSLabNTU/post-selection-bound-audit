"""The quick fit of try53.py, one truth at a time, in one process; appends a line per truth. Usage: single.py <kept> <kit rehearsal> <out.jsonl> <truth> [...]"""
import json, sys, time
sys.path.insert(0, sys.argv[2])
import numpy as np
import try53
from try53 import c, joint, ade
D = try53.load(sys.argv[1]); M = c.registered(D.n)
for text in sys.argv[4:]:
    t = time.time()
    name, axis, m, a, b, items, *of = text.split(',')
    y, e, A, B, place = try53.truth(D, name, axis, float(m), float(a), float(b), items, *of)
    f = try53.fit(D, y); n6, s, c0 = f.totals['N6|F0'], f.totals['S|F0'], f.baseline
    r = dict(truth=text, W4=joint.band(n6 - c0, M), W2=joint.band(s - n6, M), W1=joint.band(s - c0, M), noise=float(np.median(ade(e))), B=float(np.median(ade(B[D.L >= 1]))),
             acted=[int(f.acted['N6|F0'].sum()), int(f.acted['S|F0'].sum())], s=round(time.time() - t))
    open(sys.argv[3], 'a').write(json.dumps(r) + '\n')
    print(json.dumps(r), flush=True)
