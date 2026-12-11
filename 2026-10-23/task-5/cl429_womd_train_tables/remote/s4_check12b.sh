nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
# CL429: structure / finiteness of the 12b tables; prints booleans and counts only.
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c3 $PY -B - <<'PY'
import json, math
O = '/home/thsxw/cl429_womd_train_tables/out/'
for s in (20261006, 20261007, 20261008):
    t = json.load(open(O + 'TABLE_12B_%d.json' % s))
    nums, bad, keys_ok = 0, 0, True
    for src in ('top1_e', 'mix_e', 'cv_e', 'u'):
        cells = t[src]
        keys_ok &= sorted(cells) == sorted(t['cells_count'])
        for cn, ent in cells.items():
            keys_ok &= sorted(ent) == ['t10', 't20', 't30']
            for tn, st in ent.items():
                want = {'n', 'mean', 'median'} | ({'hsm'} if src == 'u' else set())
                keys_ok &= set(st) == want and st['n'] == t['cells_count'][cn]
                for k in want - {'n'}:
                    nums += 1
                    bad += not (isinstance(st[k], float) and math.isfinite(st[k]))
    print(json.dumps({'seed': s, 'cells': len(t['cells_count']), 'numbers': nums, 'non_finite': bad, 'structure_ok': bool(keys_ok),
                      'sources': sorted(k for k in t if k in ('top1_e', 'mix_e', 'cv_e', 'u'))}))
PY
echo "=== end"
