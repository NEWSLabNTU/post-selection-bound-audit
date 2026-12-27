# read-only: how do the two stand-in N2_a1 sets of rehearsal 02 differ
nvidia-smi --query-gpu=index,memory.used --format=csv
cd /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_p7g_02/run/sets
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
from pathlib import Path
import json, numpy as np
def pair(a, b):
    n = 0
    for f in sorted(Path(a, 'share').glob('*.npz')):
        x, y = np.load(str(f)), np.load(str(Path(b, 'share', f.name)))
        n += 1
        d = {k: float(np.abs(x[k].astype(np.float64) - y[k]).max()) if x[k].dtype.kind == 'f' else int((x[k] != y[k]).sum()) for k in ('trajectory', 'probability', 'top1')}
        print(a, b, f.name[:8], len(x['top1']), d, 'bytes equal', x['trajectory'].tobytes() == y['trajectory'].tobytes())
    print('files', n)
pair('s06_N2_a1', 'pos_N2_a1_new')
pair('s06_N1_a0', 'pos_N1_a0_new')
for n in ('s06_N2_a1', 'pos_N2_a1_new'):
    h = json.loads(Path(n, 'HEADER.json').read_text()); print(n, h['binding'])
a, b = (np.load(str(sorted((Path(n) / 'ledger').glob('*.npz'))[0]))['trajectory'] for n in ('s06_full_actions', 'actions'))
print('ledger first shard max', float(np.abs(a.astype(float) - b).max()))
PY
grep -o "OMP_NUM_THREADS=[0-9]*" /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_p7g_02/run/handover/h12/release/arm_and_place_241.sh
tail -n 3 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/input_gates_console.txt
