#!/usr/bin/env python3
"""CL447 supplement 14: tests of the acceptance and tie functions on synthetic arrays (no data is read).
argv: <code dir>   exit 0 all as expected"""
import importlib.util
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
C = sys.argv[1]


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(C, name + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


A, T, X = load('accept_wf_dev_v1'), load('list_map_ties_v1'), load('wf_xcheck_v3')
bad = 0


def expect(name, got, want):
    global bad
    bad += got != want
    print('%-52s %s' % (name, 'OK' if got == want else 'BAD got=%r want=%r' % (got, want)))


def record(slots, roads, points):
    obj = np.zeros((slots, 21, 39), np.float32)
    obj[:15] = np.arange(15, dtype=np.float32)[:, None, None]
    fut = np.zeros((slots, 60, 4), np.float32)
    fut[:15] = np.arange(15, dtype=np.float32)[:, None, None]
    return {'center_gt_trajs': np.ones((60, 4), np.float32), 'center_gt_trajs_mask': np.ones(60, np.float32),
            'center_objects_id': np.array(b'7'),'obj_trajs': obj, 'obj_trajs_future_state': fut,
            'map_polylines': np.zeros((roads, points, 29), np.float32),
            'map_polylines_mask': np.zeros((roads, points), bool), 'kalman_difficulty': np.array([1.0, np.nan, 3.0])}


BAD = ('differ', 'dtype_differs', 'shape_differs')
differing = lambda out: sorted(k for k, v in out.items() if v in BAD)
ref, new = record(15, 256, 20), record(32, 384, 30)
out = A.compare_record(ref, new, X)
expect('equal pair: no difference', differing(out), [])
expect('agent field compared on reference slots', out['obj_trajs'], 'equal_on_reference_slots')
expect('map field not compared', out['map_polylines'], 'map_shape_not_compared')
expect('NaN at the same place is equal', out['kalman_difficulty'], 'equal')
x = dict(new, center_gt_trajs=new['center_gt_trajs'].copy())
x['center_gt_trajs'][59, 3] = np.nextafter(np.float32(1), np.float32(2))
expect('one ULP in the truth is counted', differing(A.compare_record(ref, x, X)), ['center_gt_trajs'])
x = dict(new, center_gt_trajs_mask=new['center_gt_trajs_mask'].copy())
x['center_gt_trajs_mask'][0] = 0
expect('mask change is counted', differing(A.compare_record(ref, x, X)), ['center_gt_trajs_mask'])
for label, value in (('shape', np.ones((60, 5), np.float32)), ('dtype', np.ones((60, 4), np.float64))):
    try:
        A.compare_record(ref, dict(new, center_gt_trajs=value), X)
        stopped = False
    except A.StopShape:
        stopped = True
    expect('truth %s difference stops' % label, stopped, True)
try:
    A.compare_record(ref, {k: v for k, v in new.items() if k != 'center_gt_trajs_mask'}, X)
    stopped = False
except A.StopShape:
    stopped = True
expect('absent truth field stops', stopped, True)
x = dict(new, obj_trajs=new['obj_trajs'].copy())
x['obj_trajs'][14, 20, 38] += 1
expect('reference slot change is counted', differing(A.compare_record(ref, x, X)), ['obj_trajs'])
x = dict(new, obj_trajs=new['obj_trajs'].copy())
x['obj_trajs'][15, 0, 0] += 1
expect('slot beyond the reference is not compared', differing(A.compare_record(ref, x, X)), [])
x = dict(new, obj_trajs=new['obj_trajs'].copy())
x['obj_trajs'][[1, 2]] = x['obj_trajs'][[2, 1]]
expect('slot swap is counted', differing(A.compare_record(ref, x, X)), ['obj_trajs'])
expect('another map shape fails', differing(A.compare_record(ref, dict(new, map_polylines=np.zeros((300, 30, 29), np.float32)), X)),
       ['map_polylines'])
expect('extra field fails', differing(A.compare_record(ref, dict(new, extra=np.zeros(1)), X)), ['<field set>'])
expect('same model: full equality', differing(A.compare_record(ref, record(15, 256, 20), X)), [])
pr = {'scenario_id': 's', 'center_objects_id': 'c', 'n_valid_slots': 15, 'slot_object_ids': [str(i) for i in range(15)]}
pn = {'scenario_id': 's', 'center_objects_id': 'c', 'n_valid_slots': 20,
      'slot_object_ids': [str(i) for i in range(20)] + [None] * 12}
expect('provenance prefix equal', A.compare_provenance(pr, pn), [])
expect('provenance prefix change', A.compare_provenance(pr, dict(pn, slot_object_ids=['x'] + pn['slot_object_ids'][1:])),
       ['slot_object_ids_on_reference_slots'])

p, m = np.zeros((6, 4, 29), np.float32), np.zeros((6, 4), bool)
m[:4, 0] = True
p[0, 0, 0], p[1, 0, 0], p[2, 0, 0], p[3, 0, 0] = 30, 35, 35, 40
p[2, 0, 4] = 1
k = T.map_keys(p, m, [30.0, 0.0])
expect('keys', k.tolist(), [90.0, 95.0, 95.0, 100.0, 1e10, 1e10])
ok, g = T.tie_groups(k, p, m)
expect('non-decreasing', ok, True)
expect('two groups', [(x['rows'], x['padding'], x['identical_rows']) for x in g],
       [([1, 2], False, False), ([4, 5], True, True)])
expect('descending detected', T.tie_groups(k[::-1], p, m)[0], False)
expect('no tie', T.tie_groups(np.array([1.0, 2.0, 3.0]), p, m), (True, []))
print('failed', bad)
raise SystemExit(1 if bad else 0)
