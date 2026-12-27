# -*- coding: utf-8 -*-
"""made-up outputs with the same field names, to try check_j5.py on this machine"""
import json, sys
from pathlib import Path
import numpy as np
root = Path(sys.argv[1])
old = ['top1_ade_mm', 'minade_mm', 'weighted_ade_mm', 'native_winner_ade_mm', 'calibrated_top1_ade_mm']
for r in ('join_r1_good', 'join_r2_good', 'join_r2_partial'):
    (root / r / 'scores').mkdir(parents=True)
    new = r != 'join_r1_good'
    (root / r / 'RESULTS.json').write_text(json.dumps({'a': 'x' * 400, 'sentences': {'delta': 'd', 'endpoints': {'N6-C-med': {'bands': 'b'}}}, 'z': r == 'join_r2_partial'}), encoding='utf-8')
    d = {'files': [1]}
    if new: d['descriptive_fields'] = {k: '描述用：x' for k in ('top1_endpoint_3s_mm', 'arms_endpoint_3s_mm')}
    (root / r / 'SCORES.json').write_text(json.dumps(d, ensure_ascii=False), encoding='utf-8')
    for s in (20261006, 20261007, 20261008):
        a = dict(scalar_names=np.array(old + ['top1_endpoint_3s_mm'] * new), arm_names=np.array(['C']), scalars=np.zeros((5 + new, 3)), arms=np.zeros((1, 2)), offsets=np.arange(3))
        if new: a['arms_endpoint_3s_mm'] = np.zeros((1, 2))
        np.savez(root / r / 'scores' / ('formal_%d.npz' % s), **a)
