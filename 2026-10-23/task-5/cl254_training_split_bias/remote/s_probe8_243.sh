date -Iseconds
B=/mnt/disk1/thsxw/unitraj_av2_v1
PY=$B/env/miniforge3/envs/unitraj_cu128/bin/python
ls -d $B/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch 2>&1
ls /home/thsxw | head -40
df -h /home/thsxw /mnt/disk1 | cat
cd /tmp && CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 nice -n 19 ionice -c2 -n7 $PY -B - <<'PYX'
import collections, pickle, time
import h5py, numpy as np
R = '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full'
with open(R + '/file_list.pkl', 'rb') as f:
    L = pickle.load(f)
print('file_list type', type(L).__name__, len(L))
keys = list(L.keys()) if isinstance(L, dict) else list(L)
print('first keys', keys[:3])
if isinstance(L, dict):
    v = L[keys[0]]
    print('value type', type(v).__name__, (list(v.keys()) if isinstance(v, dict) else v))
    print('value 0', {k: (x if not hasattr(x, 'shape') else ('array', x.shape)) for k, x in v.items()} if isinstance(v, dict) else v)
dec = lambda v: v.decode('utf-8') if isinstance(v, bytes) else str(v)
f = h5py.File(R + '/0.h5', 'r')
t0 = time.time()
names = []
for i, nm in enumerate(f):
    names.append(nm)
    if i >= 3999:
        break
print('iterating 4000 names %.2f s' % (time.time() - t0), names[:3])
print('h5 key order equals file_list order (first 4000):', names == keys[:4000], '| sorted:', names == sorted(names))
t0 = time.time()
cid = [dec(f[nm]['center_objects_id'][()]) for nm in names]
print('reading center_objects_id of 4000 records %.2f s' % (time.time() - t0))
c = collections.Counter(cid)
print('center ids: ego', c.get('ego', 0), 'distinct', len(c), 'top', c.most_common(4))
ego = [nm for nm, x in zip(names, cid) if x == 'ego']
g = f[ego[0]]
print('fields', {k: (tuple(g[k].shape), str(g[k].dtype)) for k in g.keys()})
for k in ('center_objects_id', 'scenario_id', 'dataset_name', 'track_index_to_predict', 'center_objects_type'):
    print(' ', k, repr(g[k][()]))
print('ego group names', ego[:5])
print('ego scenario ids', [dec(f[nm]['scenario_id'][()]) for nm in ego[:5]])
sc = [dec(f[nm]['scenario_id'][()]) for nm in names[:400]]
print('records per scenario (first 400):', collections.Counter(collections.Counter(sc).values()))
ti = collections.Counter(int(np.asarray(f[nm]['track_index_to_predict'][()]).reshape(())) for nm in ego)
print('ego track_index counts', dict(ti), 'of', len(ego))
t0 = time.time()
for nm in ego[:100]:
    g = f[nm]
    a = g['obj_trajs'][()]; b = g['obj_trajs_mask'][()]; c_ = g['map_polylines'][()]; d = g['map_polylines_mask'][()]
print('reading inputs of 100 ego records %.2f s' % (time.time() - t0), a.dtype, b.dtype, c_.dtype, d.dtype)
print('chunking/compression', g['map_polylines'].chunks, g['map_polylines'].compression, g['obj_trajs'].compression)
PYX
echo "--- scenario -> recording sources (names only)"
ls $B/data/scenarionet/train-s02-batch-0001 | head -8
ls $B/data/scenarionet/train-s02-batch-0001 | wc -l
ls $B/runtime/task_CL75_h5_serial/train-s02-batch-0001 | head -20
date -Iseconds
