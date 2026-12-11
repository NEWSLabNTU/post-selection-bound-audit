R=/mnt/evo/thsxw/womd_eval/formal_v1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "== gate_20261006"; ls -la $R/phase_b_r3/gate_20261006 | head -30
echo "== gate_20261008"; ls -la $R/phase_b_s3/gate_20261008 | head -30
nice -n 19 ionice -c2 -n7 $PY -B - <<'PYEOF'
import json, os, glob
def struct(v, d=0):
    if isinstance(v, dict):
        return {k: struct(x, d + 1) for k, x in list(v.items())[:40]} if d < 3 else '{%d}' % len(v)
    if isinstance(v, list):
        return 'list[%d]' % len(v)
    return v if isinstance(v, (bool,)) else type(v).__name__
R = '/mnt/evo/thsxw/womd_eval/formal_v1'
for p in [R + '/phase_b_r3/VERIFICATION_PHASE_B.json', R + '/phase_b_s3/VERIFICATION_PHASE_B_S3.json'] + \
        sorted(glob.glob(R + '/phase_b_r3/gate_20261006/*.json')) + sorted(glob.glob(R + '/phase_b_s3/gate_20261008/*.json')):
    try:
        print('FILE', p.replace(R, ''), json.dumps(struct(json.load(open(p, encoding='utf-8'))))[:1800])
    except Exception as e:
        print('FILE', p, 'unreadable', type(e).__name__)
PYEOF
