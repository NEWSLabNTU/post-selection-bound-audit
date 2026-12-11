#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'PY'
import json,time
from datetime import datetime
from pathlib import Path

path=Path('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9/timing_rank0.jsonl')
with path.open('rb') as f:
    if (path.stat().st_dev,path.stat().st_ino)!=(2080,83100216):raise ValueError('bound MTR file identity changed')
    f.seek(9825730)
    raw=f.read(500000)
if not raw.endswith(b'\n'):raw=raw[:raw.rfind(b'\n')+1]
rows=[json.loads(r) for r in raw.splitlines()]
print('CL807_MTR_POST_REFUSAL_RAW',json.dumps(dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),
    wall_now=time.time(),perf_counter_now=time.perf_counter(),timing_path=str(path),
    device=path.stat().st_dev,inode=path.stat().st_ino,rows=rows,
    candidate_production_exists=Path('/tmp3/thsxw_wf/cl807/production_s20261006_r1').exists(),
    protected_pid_command=(Path('/proc/632320/cmdline').read_bytes().replace(b'\0',b' ').decode())),sort_keys=True),flush=True)
PY
