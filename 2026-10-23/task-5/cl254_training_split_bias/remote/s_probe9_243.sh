date -Iseconds
B=/mnt/disk1/thsxw/unitraj_av2_v1
PY=$B/env/miniforge3/envs/unitraj_cu128/bin/python
cd /tmp && CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 nice -n 19 ionice -c2 -n7 $PY -B - <<'PYX'
import pickle, time
import h5py, numpy as np
R = '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full'
t0 = time.time()
with open(R + '/file_list.pkl', 'rb') as f:
    keys = list(pickle.load(f).keys())
print('file_list load %.2f s' % (time.time() - t0), len(keys), keys[:2])
f = h5py.File(R + '/0.h5', 'r')
dec = lambda v: v.decode('utf-8') if isinstance(v, bytes) else str(v)
for lo in (0, 20000):
    t0 = time.time()
    ks = keys[lo:lo + 3000]
    offs = [f[k]['center_objects_id'].id.get_offset() for k in ks[:200]]
    print('offsets of center_objects_id (first 200, file_list order) monotone:', all(b > a for a, b in zip(offs, offs[1:])), offs[:4])
    cid = [dec(f[k]['center_objects_id'][()]) for k in ks]
    dt = time.time() - t0
    print('file_list order, records %d..%d: center_objects_id of 3000 in %.2f s, ego %d' % (lo, lo + 3000, dt, sum(1 for c in cid if c == 'ego')))
    t0 = time.time()
    n = 0
    for k, c in zip(ks, cid):
        if c == 'ego' and n < 150:
            g = f[k]; a = g['obj_trajs'][()]; b = g['obj_trajs_mask'][()]; m1 = g['map_polylines'][()]; m2 = g['map_polylines_mask'][()]
            n += 1
    print('inputs of %d ego records in %.2f s' % (n, time.time() - t0))
PYX
date -Iseconds
