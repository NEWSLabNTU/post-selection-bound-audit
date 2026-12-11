nvidia-smi -L >/dev/null
S=/mnt/disk1/thsxw/cl447_wayformer_h5
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I - $S/runtime/train-s02-batch-0002/attempt-1/BATCH_RECEIPT.json <<'PYEOF'
import json, sys
r = json.load(open(sys.argv[1]))
def walk(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items(): walk(v, p + '.' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o[:6]): walk(v, p + '[%d]' % i)
    else:
        s = str(o)
        if ('sha' in p.lower() or '0.h5' in s or 'h5' in p.lower() or 'path' in p.lower()) and len(s) < 260: print(p, '=', s)
walk(r)
PYEOF
ls -la $S/h5/train-s02-batch-0002-wayformer-full/ $S/h5/train-s02-batch-0003-wayformer-full/ | cut -c1-150
