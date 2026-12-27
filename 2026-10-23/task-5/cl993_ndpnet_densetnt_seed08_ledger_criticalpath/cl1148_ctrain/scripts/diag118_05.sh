nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only, CPU: how the card's 66 NDPNet records differ from the trial's CPU ones; where the model source searches for neighbours. Predicted coordinates only; no label, no table.
date -Is; N=/home/thsxw/ndpnet_womd_prep_20261202/ndpnet; export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1
grep -rnE "radius|knn|max_num_neighbors|torch_cluster" $N --include=*.py | cut -c1-240 | head -40
/home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import json, numpy as np
from pathlib import Path
B = Path('/mnt/renegade/thsxw/cl1148_ctrain')
for m in ('ndpnet', 'densetnt'):
    for s in (20261006, 20261007, 20261008):
        a, b = np.load(B / f'start_01/pred/{m}/{s}/training-00008.npz'), np.load(B / f'trial_03/pred/{m}/{s}/training-00008.npz')
        k = np.arange(66); d = np.abs(a['xy60'] - b['xy60'])[:, :, :30].max((1, 2, 3)); t = np.abs(a['xy60'][k, a['top'], :30] - b['xy60'][k, b['top'], :30]).max((1, 2)); o = np.argsort(d)
        print(m, s, 'all modes, 30 frames, m: quantiles', [float(f'{x:.3g}') for x in np.quantile(d, (0, .25, .5, .75, .9, 1))], 'records over 1e-4', int((d > 1e-4).sum()), 'over 1e-3', int((d > 1e-3).sum()), 'over 1e-2', int((d > 1e-2).sum()), 'top mode over 1e-2', int((t > 1e-2).sum()))
        print('   records over 1e-3:', [int(i) for i in np.where(d > 1e-3)[0]], 'other first choice:', [int(i) for i in np.where(a['top'] != b['top'])[0]])
    for q in ('start_01', 'trial_03'): r = json.loads((B / f'{q}/pred/{m}/20261006/training-00008.receipt.json').read_text()); print(m, q, r['device'], r['hardware'], r['torch'], r['weight_sha256'][:12], r['common_sha256'][:12], {k: v[:8] for k, v in r['code'].items()})
PY
