nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148, read-only: where the cython source is and whether it looks at do_train; CPU load; one record's fields. Writes nothing.
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202
date -Is; nproc; uptime; free -g | sed -n 2p; df -B1 / /mnt/renegade | cat
find "$D" -name 'utils_cython*' -printf '%s %p\n' | head; sha256sum $(find "$D/run03" -name 'utils_cython*')
for f in $(find "$D/run03" -name 'utils_cython.pyx' | head -1); do echo "== $f"; grep -n "do_train\|do_eval\|random\|args\." "$f" | head -60; done
for f in $(find "$D/run03" -name 'utils_cython*.so' | head -1); do echo "== strings $f"; strings "$f" | grep -i "do_train\|do_eval\|random" | head; done
cat > /dev/null <<'X'
X
nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import sqlite3, io, zlib, json, pickle, sys, time, os
os.environ['MPLCONFIGDIR'] = '/home/thsxw/cl1148_none'
sys.dont_write_bytecode = True
import numpy as np, torch
R = 'training-00008'
s = sqlite3.connect(f'file:/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store/{R}.sqlite?mode=ro&immutable=1', uri=True)
t = time.time(); n = 0
for sid, b in s.execute('SELECT id, payload FROM scenes LIMIT 40'):
    r = torch.load(io.BytesIO(zlib.decompress(b)), weights_only=True, map_location='cpu'); n += 1
    if n == 1:
        print('record keys', sorted(r)); print('agent', {k: (tuple(v.shape), str(v.dtype)) if torch.is_tensor(v) else type(v).__name__ for k, v in r['agent'].items()}); print('members', len(r['ranks']), 'sdc is a member', r['sdc_id'] in r['ranks'])
print('store seconds per scene', (time.time() - t) / n)
PY
date -Is
