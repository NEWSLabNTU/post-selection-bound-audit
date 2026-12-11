# CL447 supplement 13 step 1.3: synthetic argsort probe; CPU only, reads no data
nvidia-smi -L
cd /
echo 'disable=[]'
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NPY_DISABLE_CPU_FEATURES='' nice -n 19 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'IN'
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
echo 'disable=[AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL]'
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NPY_DISABLE_CPU_FEATURES='AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL' nice -n 19 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'IN'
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
