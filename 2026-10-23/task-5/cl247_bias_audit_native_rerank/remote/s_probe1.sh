date -Iseconds; uptime; nproc
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
test -e /home/thsxw/cl131/cl247_bias && echo TARGET_EXISTS || echo target_absent_ok
sha256sum /home/thsxw/cl133/code/base_dataset_provenance_cl133.py /home/thsxw/cl133/inputs/autobot_read_config.json 2>&1
C2=/home/thsxw/cl131/formal_s20261007
python3 -c "import json;h=json.load(open('$C2/cache_v2/HEADER.json'));print({k:v for k,v in h.items() if not isinstance(v,(list,dict))})" 2>&1 | head -40
for s in 20261006 20261007 20261008; do echo "ledger $s"; python3 -c "import json;h=json.load(open('/home/thsxw/cl131/formal_s$s/ledger/HEADER.json'));print({k:v for k,v in h.items() if 'unitraj' in k or 'store' in k or 'mode' in k.lower() or 'checkpoint' in k})" 2>&1 | head -5; done
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd /tmp && CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 nice -n 19 env PYTHONPATH=$C2/code $PY -B - <<'PYX'
import numpy as np, json
from cl131 import cache_build as CB, ledger as L
cache='/home/thsxw/cl131/formal_s20261007/cache_v2'
_, rows = CB.cache_index(cache)
w0 = sorted(rows)[0]
meta, z = CB.load_window(cache, rows[w0])
print('cache keys', sorted(z.keys()))
print('s0_obj_trajs', np.asarray(z['s0_obj_trajs']).shape, np.asarray(z['s0_obj_trajs_mask']).shape)
dts=[]; anc=[]; hd=[]; vel=[]; n1s=0; nfull=0; nval=[]; badanchor=0
for w in sorted(rows):
    meta, z = CB.load_window(cache, rows[w])
    t = np.asarray(z['s0_obj_trajs'][0], dtype=np.float64); m = np.asarray(z['s0_obj_trajs_mask'][0]).astype(bool)
    V = np.flatnonzero(m); nval.append(len(V))
    if not m[20]: badanchor += 1; continue
    ts = t[V, 32]
    if len(V) >= 2: dts.append(np.diff(ts) / np.diff(V))
    anc.append(np.abs(t[20, 0:2]).max()); hd.append((t[20, 33], t[20, 34])); vel.append(t[20, 35:37])
    if m[10:21].all(): n1s += 1
    if m.all(): nfull += 1
d = np.concatenate(dts)
print('windows', len(rows), 'anchor invalid', badanchor)
print('per-frame dt from col32: min %.6f max %.6f mean %.6f' % (d.min(), d.max(), d.mean()))
print('ego anchor |xy| max', max(anc))
hd = np.array(hd); print('anchor sin range', hd[:,0].min(), hd[:,0].max(), 'cos range', hd[:,1].min(), hd[:,1].max())
vel = np.array(vel); print('anchor v (cols35,36): vx quantiles', np.quantile(vel[:,0],[0,.5,1]), 'vy abs max', np.abs(vel[:,1]).max(), 'vy abs q99', np.quantile(np.abs(vel[:,1]),.99))
print('frames 10..20 all valid', n1s, '| all 21 valid', nfull, '| valid-count quantiles', np.quantile(nval,[0,.01,.5,1]))
for s in (20261006, 20261007, 20261008):
    led = '/home/thsxw/cl131/formal_s%d/ledger' % s
    lr = L._ledger_rows(led)
    arrays, side = L.load_shard(led, lr[w0])
    print(s, 'shard keys', sorted(arrays.keys()), 'traj', arrays['traj'].shape, arrays['traj'].dtype, 'probs', arrays['probs'].shape, 'probs sum S0', float(np.asarray(arrays['probs'][0], dtype=np.float64).sum()))
PYX
