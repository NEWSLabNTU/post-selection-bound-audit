# CL447 supplement 13 step 1.3: synthetic argsort probe; CPU only, reads no data
nvidia-smi -L
cd /
echo 'disable=[]'
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NPY_DISABLE_CPU_FEATURES='' nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'IN'
"""CL447 supplement 13 step 1.3: numpy default argsort on fixed synthetic keys with exact ties (no data is read).
Descriptive: the digest of the returned order per (dtype, n), so hosts and dispatch settings can be compared."""
import hashlib, json
import numpy as np
out = {}
for dt in ('<f8', '<f4'):
    for n in (16, 57, 200, 1000):
        h = hashlib.sha256()
        for s in range(200):
            state = np.random.RandomState(s)
            k = state.randint(0, max(2, n // 3), n).astype(dt)
            k[state.randint(0, n, n // 4)] = 1e10
            h.update(np.argsort(k).astype('<i8').tobytes())
        out['%s n=%d' % (dt, n)] = h.hexdigest()[:16]
print('ARGSORT ' + json.dumps({'numpy': np.__version__, 'orders': out}, sort_keys=True))
IN
echo 'disable=[AVX2 FMA3]'
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NPY_DISABLE_CPU_FEATURES='AVX2 FMA3' nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'IN'
"""CL447 supplement 13 step 1.3: numpy default argsort on fixed synthetic keys with exact ties (no data is read).
Descriptive: the digest of the returned order per (dtype, n), so hosts and dispatch settings can be compared."""
import hashlib, json
import numpy as np
out = {}
for dt in ('<f8', '<f4'):
    for n in (16, 57, 200, 1000):
        h = hashlib.sha256()
        for s in range(200):
            state = np.random.RandomState(s)
            k = state.randint(0, max(2, n // 3), n).astype(dt)
            k[state.randint(0, n, n // 4)] = 1e10
            h.update(np.argsort(k).astype('<i8').tobytes())
        out['%s n=%d' % (dt, n)] = h.hexdigest()[:16]
print('ARGSORT ' + json.dumps({'numpy': np.__version__, 'orders': out}, sort_keys=True))
IN
echo "=== names containing wayformer, known places"
X='( -iname *confirm* -o -iname *seal* -o -iname *truth* -o -iname *womd* -o -iname *waymo* -o -name env -o -name .git )'
set -f
timeout 50 find /mnt/evo/thsxw/unitraj_av2_v1/data -maxdepth 3 $X -prune -o -iname '*wayformer*' -print; echo "data rc=$?"
timeout 20 find /mnt/evo/thsxw -maxdepth 2 $X -prune -o -iname '*wayformer*' -print; echo "evo rc=$?"
timeout 20 find /home/thsxw -maxdepth 2 $X -prune -o -iname '*wayformer*' -print; echo "home rc=$?"
set +f
D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1
echo "dev scene files (count only)"; timeout 60 find $D -type f -name '*.pkl' | wc -l
