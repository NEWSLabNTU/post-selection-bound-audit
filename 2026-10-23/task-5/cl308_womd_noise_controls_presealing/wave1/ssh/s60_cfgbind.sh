nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL475: read-only.  The seed-3 configuration binding CL250 used (phase_b_s3), to derive the 20261008 block of cl308_config.json.
F=/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/CONFIG_BIND_20261008.json
sha256sum $F
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
$P -I - <<'PY'
import json
d = json.load(open('/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/CONFIG_BIND_20261008.json'))
def walk(x, pre=''):
    if isinstance(x, dict):
        for k, v in x.items():
            if isinstance(v, (dict, list)): print(pre + k, type(v).__name__, len(v)); walk(v, pre + k + '.') if pre.count('.') < 1 else None
            else: print(pre + k, '=', str(v)[:120])
walk(d)
PY
echo "--- raw"; cat $F
echo === end
