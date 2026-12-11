set -euo pipefail
nvidia-smi -L
date -Ins
cd /tmp3/thsxw_cl722_mtr_trial_20261128
umask 077
mkdir -m 700 sample1024
/usr/bin/python3 -B - <<'PY'
import json
from trial_guard import active_wayformer, read_bound
from timing_windows import snapshot
from pathlib import Path
run = active_wayformer()
assert run['pid'] == 1040823
plan = read_bound(Path('trial_input_plan.json'), 'b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc')
p = Path(plan['wayformer_timing_path'])
print('SUPP04_RELAY_SNAPSHOT', json.dumps({'run': run, 'path': str(p), 'snapshot': snapshot(p)}))
PY
