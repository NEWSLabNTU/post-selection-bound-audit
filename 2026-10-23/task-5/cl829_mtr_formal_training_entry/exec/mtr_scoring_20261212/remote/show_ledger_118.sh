nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
/home/thsxw/cl820/cl823/venv/bin/python -B - /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_off_s06 <<'PYEOF'
"""Print a ledger's HEADER and the non-array fields of its first shard.  Read-only.  usage: python -B show_ledger.py LEDGER_DIR"""
import json
import sys
from pathlib import Path

import numpy as np

d = Path(sys.argv[1])
h = json.loads((d / 'HEADER.json').read_text(encoding='utf-8'))
h['window_order'] = '%d windows' % len(h['window_order'])
print(json.dumps(h, indent=1, sort_keys=True, ensure_ascii=False)[:9000])
row = json.loads((d / 'LEDGER.jsonl').read_text(encoding='utf-8').splitlines()[0])
print(row)
with np.load(d / row['file'], allow_pickle=False) as z:
    side = json.loads(bytes(z['side_json']).decode('utf-8'))
    for k in z.files:
        if k != 'side_json':
            print('ARRAY', k, z[k].dtype, z[k].shape)
for k, v in side.items():
    print('SIDE', k, type(v).__name__, len(v) if isinstance(v, (list, dict, str)) else '', str(v)[:200])
PYEOF
echo SHOW_DONE
