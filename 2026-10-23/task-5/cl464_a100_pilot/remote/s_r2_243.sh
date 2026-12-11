nvidia-smi -L
S=/mnt/disk1/thsxw/cl447_wayformer_h5
R=$S/runtime/train-s02-batch-0001/attempt-2/BATCH_RECEIPT.json
sha256sum $R
P=$S/h5/train-s02-batch-0001-wayformer-full-a2
ls -la --time-style=full-iso $P
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I - "$R" <<'PYEOF'
import json, sys
r = json.load(open(sys.argv[1]))
def walk(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items(): walk(v, p + '.' + k)
    elif isinstance(o, list):
        if len(o) <= 12:
            for i, v in enumerate(o): walk(v, p + '[%d]' % i)
    else:
        if any(t in p.lower() for t in ('sha', 'bytes', 'path', 'root', 'product', 'file', 'h5')) and len(str(o)) < 300:
            print(p, '=', o)
walk(r)
PYEOF
