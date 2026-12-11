#!/usr/bin/env python3
"""Tests of characterise_v1.py before the real run: pure functions on synthetic input, plus a functionality smoke of the
observation on two scenes that prints shapes and line numbers only (no product is read, nothing is compared).
argv: <characterise_v1.py> <mirror of /mnt/disk1>"""
import importlib.util
import json
import pickle
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('c', sys.argv[1])
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
bad = 0


def expect(name, got, want):
    global bad
    bad += got != want
    print('%-34s %s' % (name, 'OK' if got == want else 'BAD got=%r want=%r' % (got, want)))


k = c.cutoff(np.array([3.0, 1e10, 1.0, 1e10, 1e10]), 3)
expect('tie at 1e10 across the cutoff', (k['tie'], k['value'], k['tie_size'], k['tie_kept']), (True, 1e10, 3, 1))
k = c.cutoff(np.array([3.0, 2.0, 1.0, 1e10]), 3)
expect('no tie at the cutoff', (k['tie'], k['value'], k['next']), (False, 3.0, 1e10))
k = c.cutoff(np.array([2.0, 2.0, 1.0]), 2)
expect('finite tie at the cutoff', (k['tie'], k['value']), (True, 2.0))
expect('no truncation', c.cutoff(np.array([1.0]), 3)['truncates'], False)
expect('1e10 ties are not finite ties', c.finite_tie(np.array([1.0, 1e10, 1e10])), False)
expect('finite tie', c.finite_tie(np.array([1.0, 1.0, 1e10])), True)
p, m = np.zeros((3, 4, 29), dtype=np.float32), np.zeros((3, 4), dtype=bool)
p[0, :2, 0] = [30.0, 33.0]
m[0, :2] = True
m[1, 0] = True
d = c.map_keys(p, m, [30.0, 0.0])
expect('map key with padded points', d.tolist(), [(0.0 + 3.0 + 30.0 + 30.0) / 2, 120.0, 1e10])
obs = c.ObservedNumpy()
expect('observed argsort is numpy argsort', obs.argsort(np.array([2, 0, 1])).tolist(), [1, 2, 0])
expect('observed one call', len(obs.calls), 1)

M = Path(sys.argv[2])
here = lambda x: M / Path(x).relative_to('/mnt/disk1')
plan = json.loads((M / 'thsxw/cl447_wayformer_h5/runtime/train-s02-batch-0001/attempt-2/plan_write.json').read_bytes())['writer']
base, ds, cfg, _ = c.load_native(M, plan)
obs = c.ObservedNumpy()
mapping = pickle.loads(here(plan['dataset_mapping']['path']).read_bytes())
for s in json.loads(here(plan['scene_manifest']['path']).read_bytes())['scenes'][:2]:
    err, rows = c.scene_keys(base, ds, obs, here(plan['scenario_root']), mapping, s['export_name'])
    expect('smoke: no error', err, None)
    expect('smoke: numpy restored', base.np is np, True)
    expect('smoke: lines', sorted(x[0] for x in obs.calls), [624, 788])
    print('  centres', len(rows), 'agent key shape', rows[0]['keys'].shape, rows[0]['key_dtype'], 'map key shape', rows[0]['map_keys'].shape)
print('failed', bad)
raise SystemExit(1 if bad else 0)
