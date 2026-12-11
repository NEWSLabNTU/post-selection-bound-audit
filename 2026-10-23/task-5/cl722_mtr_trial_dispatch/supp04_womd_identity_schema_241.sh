set -euo pipefail
nvidia-smi -L
date -Ins
cd /home/thsxw/cl722_supp04_20261129
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nice -n 19 ionice -c 2 -n 7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import hashlib, json, pickle, re
from collections import Counter
from pathlib import Path

p = Path('/mnt/evo/thsxw/womd_train/cl211_logs/full_sample_identity_manifest.jsonl')
raw = p.read_bytes()
assert hashlib.sha256(raw).hexdigest() == '9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c'
old = {r['record_key'] for line in raw.splitlines() if (r := json.loads(line))['root_id'] == 'training-00008'}
raw = Path('womd_shard_00008/file_list.pkl').read_bytes()
assert hashlib.sha256(raw).hexdigest() == 'e292379cab5501d5a71409c454054a1320fd75612e90c1323a32853f9b3831c7'
new = set(pickle.loads(raw))

def frame(keys):
    layout, positions = Counter(), set()
    for key in keys:
        match = re.fullmatch(r'(.+)-(\d+)-(\d+)-(\d+)', key)
        if match is None:
            layout['other_pattern'] += 1
            continue
        prefix, *position = match.groups()
        layout['standard_womd_training_00008_prefix' if prefix == 'womd_training_00008' else 'other_prefix'] += 1
        positions.add(tuple(map(int, position)))
    return layout, positions

oi, oi_positions = frame(old)
ni, ni_positions = frame(new)
print('SUPP04_241_WOMD_KEY_LAYOUT', json.dumps({'cl211': oi, 'mtr': ni, 'shared_numeric_positions':
      len(oi_positions & ni_positions), 'cl211_workers': sorted({p[0] for p in oi_positions}),
      'mtr_workers': sorted({p[0] for p in ni_positions})}, sort_keys=True))
PY
date -Ins
