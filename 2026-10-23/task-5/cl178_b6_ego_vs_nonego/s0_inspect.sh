nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds
# CL178 step 0: read-only, label-free inspection (no truth field is opened).
D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133; C7=/home/thsxw/cl131/formal_s20261007
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cat $C7/cache_v2/HEADER.json; echo
ls $D; ls $D/code/task_CL75_h5_serial_v4 2>/dev/null | head; ls $D/code/task_CL75_h5_serial_v4/inputs 2>/dev/null
find $D -maxdepth 4 -name '*prov*' 2>/dev/null | head -20
ls -la /home/thsxw/cl131/formal_s20261007/ckpt /home/thsxw/cl131/formal_s20261008/ckpt
grep -o '"batch_size": [0-9]*' $C7/ledger/HEADER.json /home/thsxw/cl131/formal_s20261008/ledger/HEADER.json
nice -n 19 env PYTHONPATH=$C7/code $PY -I -B - <<'PY'
import h5py, collections, json, sys
sys.path.insert(0, '/home/thsxw/cl131/formal_s20261007/code')
from cl131.common import H5_INPUT_WHITELIST
f = h5py.File('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5', 'r')
top = list(f.keys())
print('top-level keys', len(top), top[:3])
g = f[top[0]]
print('group fields', sorted(g.keys()))
typ = collections.Counter(); ti = collections.Counter(); ds = collections.Counter()
for k in top:
    g = f[k]
    t = g['center_objects_type'][()]
    typ[str(t.tolist() if hasattr(t, 'tolist') else t)] += 1
    ti[int(g['track_index_to_predict'][()])] += 1
    v = g['dataset_name'][()]
    ds[v.decode() if isinstance(v, bytes) else str(v)] += 1
print('center_objects_type', dict(typ)); print('track_index_to_predict', dict(ti)); print('dataset_name', dict(ds))
print('shapes', {n: f[top[0]][n].shape for n in ('obj_trajs', 'obj_trajs_mask', 'map_polylines', 'map_polylines_mask')})
PY
echo === end
