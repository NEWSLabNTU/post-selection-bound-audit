set -euo pipefail
nvidia-smi -L
date -Ins
cd /tmp3/thsxw_cl722_mtr_trial_20261128
df -B1 --output=source,target,avail .
timeout 12s /usr/bin/python3 -B - <<'PY'
import json
from trial_guard import active_wayformer
print('SUPP04_FORMAL_142', json.dumps(active_wayformer(), sort_keys=True))
PY
for path in /tmp3/thsxw_wf/tools/repack_h5.py /tmp3/thsxw_wf/tools/verify_repack.py; do
    if [[ -f "$path" ]]; then
        printf 'SUPP04_METHOD %s\n' "$path"
        sha256sum "$path"
        if [[ "$path" == */repack_h5.py ]]; then sed -n '1,125p' "$path"; fi
    fi
done
date -Ins
