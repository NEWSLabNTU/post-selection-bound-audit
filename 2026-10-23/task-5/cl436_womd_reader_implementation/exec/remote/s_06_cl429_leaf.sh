PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd /home/thsxw/cl436_womd_reader
nice -n 19 $PY -B - <<'PYEOF'
import json
t = json.load(open('/home/thsxw/cl429_womd_train_tables/out/TABLE_12B_20261006.json'))
for src in ('top1_e', 'u'):
    c = t[src]['P3=high']
    print(src, 'cell keys', list(c) if isinstance(c, dict) else type(c).__name__)
    k = list(c)[0]
    print(src, 'leaf', k, {kk: type(vv).__name__ for kk, vv in c[k].items()} if isinstance(c[k], dict) else type(c[k]).__name__)
print('times type', type(t['times']).__name__, 'component', t['component'], 'weighting', t['weighting'], 'rule', t['small_cell_rule'])
PYEOF
