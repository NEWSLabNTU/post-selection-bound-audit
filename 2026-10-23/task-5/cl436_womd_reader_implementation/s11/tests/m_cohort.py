"""CL436 supplement 11, T2: one stand-in cohort with the real ledgers' per-scene counts. Judges nothing.

  python -B m_cohort.py NAME [SCENES]     writes T/cohorts/NAME (new) with config.json
"""
import json
import os
import sys

import numpy as np

import lib11
import t11_cohort
import tlib as L
from standin.dev_spine import bound_cfg

R, D, T = (os.environ[k] for k in ('S11_R', 'S11_D', 'S11_T'))
name = sys.argv[1]
limit = int(sys.argv[2]) if len(sys.argv) > 2 else None
rows = lib11.select(L.jload(os.path.join(T, 'layout.json'))['rows'], limit)
speeds = np.random.Generator(np.random.PCG64(23)).uniform(0.0, 12.0, size=len(rows))
layout = [{'L': r[0], 'n_occ': r[1], 'v0': float(v)} for r, v in zip(rows, speeds)]
cdir = os.path.join(T, 'cohorts', name)
os.makedirs(cdir)
cfg = t11_cohort.make_cohort(os.path.join(cdir, 'cohort'), layout, invalid_cached=())
cfg.update(bound_cfg(D))
cfg['stages'] = ['arms', 'item12', 'noise', 'projection_sign']
cfg['task_root'] = os.path.realpath(R)
with open(os.path.join(cdir, 'config.json'), 'x', encoding='utf-8') as f:
    json.dump(cfg, f, indent=1, ensure_ascii=False)
size = files = 0
for d, _, names in os.walk(cdir):
    for n in names:
        size += os.path.getsize(os.path.join(d, n))
        files += 1
print(json.dumps({'cohort': name, 'scenes': len(rows), 'files': files, 'bytes': size}))
