nvidia-smi -L
# CL992-S3 phase A step 1 (d), 241, read-only.  Reason, written before the run: in s1_241_c.sh (#6115) the python part
# stopped at pickle.load of cache_v2/training-00008/file_list.pkl with "No module named 'numpy._core'": the pickle holds
# numpy-2 objects and env_stage0_py39_plan2 has numpy 1.23.5.  This script reads only 0.h5 with h5py (no pickle), to see
# whether AutoBot records carry fields usable as identity (scenario id, target object id).  One rerun, own tooling.
E=/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2
C=/mnt/evo/thsxw/womd_train/cache_v2
echo "=== date"; date -Iseconds
nice -n 19 ionice -c2 -n7 env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 $E/bin/python -I -B - $C/training-00008/0.h5 <<'PYEOF'
import sys, h5py, numpy
print('h5py', h5py.__version__, 'numpy', numpy.__version__)
with h5py.File(sys.argv[1], 'r') as h:
    keys = list(h.keys())
    print('h5 groups', len(keys), 'first', keys[:3], 'last', keys[-1:])
    g = h[keys[0]]
    print('group fields', sorted(g.keys()))
    for k in keys[:3]:
        g = h[k]
        out = {}
        for name in ('scenario_id', 'center_objects_id', 'center_objects_type', 'dataset_name', 'track_index_to_predict', 'kalman_difficulty', 'trajectory_type', 'map_center'):
            if name in g:
                v = g[name][()]
                out[name] = (repr(v)[:120], str(getattr(v, 'dtype', type(v).__name__)), str(getattr(v, 'shape', '')))
        print('group', k, out)
PYEOF
echo "py_rc=$?"
echo "=== df -B1 /mnt/evo"; df -B1 /mnt/evo
echo "=== date end"; date -Iseconds
