set -euo pipefail
nvidia-smi -L
date -Ins
cd /home/thsxw/cl722_supp04_20261129
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nice -n 19 ionice -c 2 -n 7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import hashlib, json, pickle
from pathlib import Path

before = Path('/mnt/evo/thsxw/womd_train/cl211_logs/full_sample_identity_manifest.jsonl')
expected = '9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c'
original = before.read_bytes()
assert hashlib.sha256(original).hexdigest() == expected
old = {r['record_key'] for line in original.splitlines() if (r := json.loads(line))['root_id'] == 'training-00008'}
after = Path('womd_shard_00008/file_list.pkl').read_bytes()
new = set(pickle.loads(after))
assert len(old) == 4722 and len(new) == 4728
print('SUPP04_241_WOMD_IDENTITY_DELTA', json.dumps({'shared_keys': len(old & new), 'cl211_only_keys': len(old-new),
      'mtr_only_keys': len(new-old), 'new_manifest_sha256': hashlib.sha256(after).hexdigest(),
      'cl211_manifest_sha256': expected}, sort_keys=True))
PY
date -Ins
