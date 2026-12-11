#!/usr/bin/env bash
set -euo pipefail
pid="${1:?expected the recorded seed-06 launcher PID}"
root=/tmp3/thsxw_wf/womd_v1/train/womd-s20261006-v1
cfg=/tmp3/thsxw_wf/womd_v1/configs/womd-s20261006-v1.json
nvidia-smi -i 1 --query-compute-apps=pid,process_name,used_memory --format=csv
df -B1 --output=avail /tmp3
/usr/bin/python3 -B -I -S - "$root" "$pid" "$cfg" <<'PY'
from pathlib import Path
from shutil import disk_usage
import json,sys
root,pid,cfg=Path(sys.argv[1]),sys.argv[2],Path(sys.argv[3])
proc=Path('/proc')/str(int(pid))
if proc.exists():
    print('PROC_STAT', (proc/'stat').read_text().strip())
    print('PROC_CMDLINE', (proc/'cmdline').read_bytes().replace(b'\0',b' ').decode())
else:
    print('PROCESS_ABSENT',pid)
floor=json.loads(cfg.read_bytes())['fields']['local_budget']['value']['free_floor_bytes']
free=disk_usage('/tmp3').free
print('DISK_FREE_BYTES',free,'REPORT_BELOW_BYTES',2*floor,'REPORT',free<2*floor)
lineage=root/'RUN_LINEAGE.jsonl'
if lineage.is_file():
    rows=[json.loads(line) for line in lineage.read_bytes().splitlines()]
    if rows: print('LAST_LINEAGE',json.dumps(rows[-1],sort_keys=True))
    checkpoints=[r for r in rows if r.get('kind')=='checkpoint_complete']
    print('LAST_CHECKPOINT_LINEAGE',json.dumps(checkpoints[-1],sort_keys=True) if checkpoints else None)
else:
    print('LINEAGE_ABSENT')
PY
