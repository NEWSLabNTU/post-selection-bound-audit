nvidia-smi -L >/dev/null
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds; uptime
pgrep -af 'cl447_wayformer_h5/code/wf_driver.py' | grep -v pgrep | cut -c1-100
cat $S/runtime/progress.jsonl | cut -c1-260
for r in $(ls $S/runtime/train-s02-batch-*/attempt-*/BATCH_RECEIPT.json); do
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I - "$r" <<'PYEOF'
import json, sys, hashlib
p = sys.argv[1]; r = json.load(open(p))
w = r.get('writer') or {}; h = w.get('h5') or {}
print(json.dumps({'receipt': p, 'receipt_sha256': hashlib.sha256(open(p,'rb').read()).hexdigest(), 'batch': r.get('batch_id'), 'attempt': r.get('attempt'),
  'status': r.get('status'), 'h5_path': h.get('path'), 'h5_sha256': h.get('sha256'), 'h5_bytes': r.get('h5_bytes'), 'file_sha256': r.get('file_sha256')}))
PYEOF
done
