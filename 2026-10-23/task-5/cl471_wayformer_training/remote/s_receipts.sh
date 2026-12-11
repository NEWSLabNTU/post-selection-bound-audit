nvidia-smi -L >/dev/null
S=/mnt/disk1/thsxw/cl447_wayformer_h5
for r in $(ls $S/runtime/train-s02-batch-*/attempt-*/BATCH_RECEIPT.json 2>/dev/null); do
/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I - "$r" <<'PYEOF'
import json, sys, os
r = json.load(open(sys.argv[1]))
if r.get('status') != 'PASS' or r.get('gate'): sys.exit(0)
prod = None
for s in r.get('steps', []):
    p = s.get('path') if isinstance(s, dict) else None
    if p and '/h5/' in p: prod = os.path.basename(p.rstrip('/')); break
w = (r.get('writer') or {}).get('h5') or {}
if not prod and w.get('path'): prod = os.path.basename(os.path.dirname(w['path']))
print('PASSED', r.get('batch_id'), prod, r.get('h5_bytes'), r.get('manifest_sha256'))
PYEOF
done
