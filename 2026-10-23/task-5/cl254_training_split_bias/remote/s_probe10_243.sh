date -Iseconds
B=/mnt/disk1/thsxw/unitraj_av2_v1
PY=$B/env/miniforge3/envs/unitraj_cu128/bin/python
cd /tmp && CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 nice -n 19 ionice -c2 -n7 $PY -B - <<'PYX'
import time
import h5py, numpy as np
R = '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2'
f = h5py.File(R + '/0.h5', 'r')
t0 = time.time()
names = list(f)
print('listing %d names %.2f s' % (len(names), time.time() - t0))
t0 = time.time()
addr = np.array([f.id.links.get_info(nm.encode()).u for nm in names], dtype=np.int64)
print('link addresses %.2f s' % (time.time() - t0), 'min', addr.min(), 'max', addr.max())
order = np.argsort(addr, kind='mergesort')
print('address order equals name order:', bool(np.array_equal(order, np.arange(len(names)))), '| first by address', [names[i] for i in order[:3]])
dec = lambda v: v.decode('utf-8') if isinstance(v, bytes) else str(v)
for lo in (0, 15000):
    sel = order[lo:lo + 3000]
    t0 = time.time()
    cid = [dec(f[names[i]]['center_objects_id'][()]) for i in sel]
    print('address order, records %d..%d: center_objects_id of 3000 in %.2f s, ego %d' % (lo, lo + 3000, time.time() - t0, sum(1 for c in cid if c == 'ego')))
    g = f[names[sel[0]]]
    print('  dataset offsets in one group', {k: g[k].id.get_offset() for k in ('center_objects_id', 'obj_trajs', 'map_polylines', 'center_gt_trajs')}, 'group addr', int(addr[sel[0]]))
    t0 = time.time(); n = 0
    for i, c in zip(sel, cid):
        if c == 'ego':
            g = f[names[i]]; a = g['obj_trajs'][()]; b = g['obj_trajs_mask'][()]; m1 = g['map_polylines'][()]; m2 = g['map_polylines_mask'][()]
            n += 1
    print('  inputs of %d ego records in %.2f s' % (n, time.time() - t0))
PYX
date -Iseconds
