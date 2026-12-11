PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd /home/thsxw/cl436_womd_reader
nice -n 19 $PY -B - <<'PYEOF'
import json, numpy as np
D='/home/thsxw/cl429_womd_train_tables/out/'
def struct(v, depth=0):
    if isinstance(v, dict):
        return {k: struct(x, depth+1) for k, x in v.items()} if depth < 2 else {k: struct(x, depth+1) for k, x in list(v.items())[:2]}
    if isinstance(v, list): return 'list[%d]' % len(v)
    return type(v).__name__
t = json.load(open(D+'TABLE_12B_20261006.json'))
print('TABLE_12B top keys', list(t)[:20])
for k in list(t)[:6]:
    v = t[k]
    print(' ', k, type(v).__name__, (list(v)[:14] if isinstance(v, dict) else ''))
src = [k for k in t if isinstance(t[k], dict)]
if src:
    a = t[src[0]]; c = list(a)[0] if isinstance(a, dict) else None
    print('  path sample', src[0], '->', c, '->', struct(a[c]) if c else None)
m = json.load(open(D+'C_TRAIN_20261006_META.json')); print('META keys', {k: type(v).__name__ for k, v in m.items()})
z = np.load(D+'C_TRAIN_20261006.npz'); print('NPZ', {k: (str(z[k].dtype), z[k].shape) for k in z.files})
PYEOF
