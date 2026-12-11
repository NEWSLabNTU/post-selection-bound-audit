PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nice -n 19 ionice -c2 -n7 $PY -B - <<'PYEOF'
import json
R = '/mnt/evo/thsxw/womd_eval/formal_v1'
for p, seeds in ((R + '/phase_b_r3/VERIFICATION_PHASE_B.json', ('20261006', '20261007')),
                 (R + '/phase_b_s3/VERIFICATION_PHASE_B_S3.json', ('20261008',))):
    v = json.load(open(p, encoding='utf-8'))
    for s in seeds:
        g = v['seeds'][s]['gate']
        print(s, {k: (x if isinstance(x, (bool, int, float)) or x is None else (type(x).__name__ + ('[%d]' % len(x) if hasattr(x, '__len__') else ''))) for k, x in g.items()})
PYEOF
