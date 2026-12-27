# CL1014-03 P4 stop diagnostic, 142 read-only (venv310): order-insensitive agent digests of the 32 P4 training
# records and an argsort tie probe. Writes nothing.
set -u
export LC_ALL=C
echo "CLOCK_START $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
grep -m1 "model name" /proc/cpuinfo
/home/thsxw/cl464/venv310/bin/python -I -B - <<'PY'
import json
CANONSRC = r"""__CANON__"""
ns = {}; exec(compile(CANONSRC, 'canon.py', 'exec'), ns)
import h5py, numpy as np
print('NUMPY', np.__version__, 'PROBE', json.dumps(ns['probe'](), sort_keys=True))
RECS = __RECS__
with h5py.File('/tmp3/thsxw_wf/womd_v1/cache_raw/training-00008/0.h5', 'r') as f:
    for sid, g in RECS:
        grp = f[g]
        print('CANON', json.dumps({'scenario_id': sid, 'host': '142', **ns['canon']({k: grp[k][()] for k in ns['AGENT_FIELDS']})}, sort_keys=True))
print('CANON_DONE')
PY
echo "PY_RC $?"
echo "CLOCK_END $(date '+%F %T %z')"
