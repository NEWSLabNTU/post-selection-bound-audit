nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only, CPU: in which of the 66 records a neighbour search meets its cap, and whether taking the first ones in index order (as the CUDA routine of torch_cluster does) gives the card's rows on the CPU.
# Predicted coordinates only; no label, no table, nothing written.
date -Is; H=/home/thsxw/cl1148_ctrain; N=/home/thsxw/ndpnet_womd_prep_20261202; T=$H/tmp_diag; mkdir -p $T
export CL1148_SET=start_01 PYTHONPATH=$N/deps:$H/code PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= TMPDIR=$T XDG_CACHE_HOME=$T XDG_CONFIG_HOME=$T MPLCONFIGDIR=$T TORCH_HOME=$T
cd $T; timeout 840 nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import sys, time, numpy as np, torch
import ctrain_lib as L, forward_train as F
torch.set_num_threads(1); path = F.Ndp(); import torch_cluster
mod = sys.modules['torch_cluster.radius']; native = mod.radius; import inspect; print('signature', inspect.signature(native)); print('torch_cluster', torch_cluster.__version__, torch_cluster.__file__)
seen = []; mode = ['count']
def search(x, y, r, batch_x=None, batch_y=None, max_num_neighbors=32, num_workers=1, batch_size=None, ignore_same_index=False):
    x2, y2 = x.view(len(x), -1), y.view(len(y), -1); hit = torch.cdist(y2.double(), x2.double()) <= r
    if batch_x is not None: hit &= batch_y[:, None] == batch_x[None, :]
    if ignore_same_index: hit &= ~torch.eye(len(y2), len(x2), dtype=torch.bool)
    n = hit.sum(1); seen.append((int(max_num_neighbors), int(n.max()) if len(n) else 0, int((n > max_num_neighbors).sum())))
    if mode[0] == 'count': return native(x, y, r, batch_x, batch_y, max_num_neighbors, num_workers, batch_size, ignore_same_index)
    return (hit & (hit.cumsum(1) <= max_num_neighbors)).nonzero().t()                  # per y the first max_num_neighbors x in index order
mod.radius = search
for name, m in list(sys.modules.items()):                                                # the model files imported the function by name
    if name.split('.')[-1].startswith('NDPNet') and getattr(m, 'radius', None) is native: m.radius = search; print('patched', name)
root = 'training-00008'; z = np.load(L.OUT / f'common/{root}.npz'); path.open(root); n = len(z['scene']); over = []
items = [path.item(str(z['scene'][i]), int(z['sdc'][i])) for i in range(n)]
for seed in L.SEEDS:
    data, _ = L.weight('ndpnet', seed); torch.manual_seed(seed); np.random.seed(seed); model = path.load(data, seed).eval(); card = np.load(L.OUT / f'pred/ndpnet/{seed}/{root}.npz'); cpu = np.load(L.BASE / f'trial_03/pred/ndpnet/{seed}/{root}.npz'); t = time.time()
    if seed == L.SEEDS[0]:
        mode[0] = 'count'
        with torch.inference_mode():
            for i in range(n):
                seen.clear(); path.predict(model, items[i].clone(), z['pose'][i], 'cpu'); over.append(sum(k[2] for k in seen)); 
                if i == 0: print('searches per forward', len(seen), 'caps', sorted({k[0] for k in seen}))
        c = [i for i in range(n) if over[i]]; b = [int(i) for i in np.where(np.abs(card['xy60'] - cpu['xy60'])[:, :, :30].max((1, 2, 3)) > 1e-4)[0]]
        print('records where a search meets its cap', len(c), c); print('records where card and CPU differ by more than 1e-4 m', len(b), b); print('same set', c == b, 'seconds', round(time.time() - t), flush=True)
    mode[0] = 'first'; d, top = [], 0
    with torch.inference_mode():
        for i in range(n):
            xy, sc = path.predict(model, items[i].clone(), z['pose'][i], 'cpu'); d.append(np.abs(xy - card['xy60'][i])[:, :30].max()); top += int(sc.argmax()) == int(card['top'][i])
    d = np.array(d); print('CPU with the first ones in index order against the card', seed, 'largest difference m', float(f'{d.max():.3g}'), 'over 1e-4', int((d > 1e-4).sum()), 'over 1e-2', int((d > 1e-2).sum()), 'same first choice', top, 'of', n, 'seconds', round(time.time() - t), flush=True)
PY
echo "rc=$?"; date -Is; tail -2 $H/full.log
