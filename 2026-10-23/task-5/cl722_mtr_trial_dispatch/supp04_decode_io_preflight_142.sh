set -euo pipefail
nvidia-smi -L
date -Ins
cd /tmp3/thsxw_cl722_mtr_trial_20261128
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
/home/thsxw/cl464/venv310/bin/python -B - <<'PY'
import json
import h5py
from trial_guard import active_wayformer

formal = active_wayformer()
assert formal['pid'] == 1040823
print('SUPP04_142_LOADER_IO', json.dumps({'h5py': h5py.__version__, 'drivers': sorted(h5py.registered_drivers()),
      'set_fapl_direct_exposed': hasattr(h5py.h5p.PropFAID, 'set_fapl_direct'), 'wayformer': formal}, sort_keys=True))
PY
if command -v fincore >/dev/null; then fincore --bytes --output RES,SIZE,FILE sample1024/0.h5; fi
date -Ins
