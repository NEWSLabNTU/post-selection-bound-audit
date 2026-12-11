set -euo pipefail
nvidia-smi -L
date -Ins
df -B1 --output=source,size,avail,target /tmp3
printf 'SUPP06_NEW_ROOT_142 %s\n' /tmp3/thsxw_cl722_supp06_20261129
test ! -e /tmp3/thsxw_cl722_supp06_20261129
cd /tmp3/thsxw_cl722_mtr_trial_20261128
/usr/bin/python3 -B - <<'PY'
import json
from pathlib import Path
from trial_guard import active_wayformer, read_bound, STATE, RID
from timing_windows import snapshot

state = json.loads(STATE.read_text())['runs'][RID]
print('SUPP06_FORMAL_STATUS', json.dumps({key: state.get(key) for key in ('state', 'pid', 'card', 'config_sha256')}), flush=True)
plan = read_bound(Path('trial_input_plan.json'), 'b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc')
if state['state'] == 'running':
    print('SUPP06_FORMAL_TIMING', json.dumps({'identity': active_wayformer(),
          'file': plan['wayformer_timing_path'], 'bound': snapshot(Path(plan['wayformer_timing_path']))}), flush=True)
PY
date -Ins
