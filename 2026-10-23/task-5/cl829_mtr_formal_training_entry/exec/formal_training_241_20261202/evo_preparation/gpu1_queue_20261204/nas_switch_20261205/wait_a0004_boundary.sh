set -euo pipefail
/usr/bin/python3 -I -S -B -u - <<'CL829_WAIT_BOUNDARY'
import json,time
from pathlib import Path
from datetime import datetime,timezone
root=Path('/home/thsxw/mtr_formal_241')
work=root/'formal_training_resume_20261205/s20261006'
run=root/'runs/cl829-mtr-womd-s20261006-a0004/runs/582c7f998b35424aac127279f6582e75'
print('CL829_BOUNDARY_WAIT_BEGIN',datetime.now(timezone.utc).isoformat(),flush=True)
deadline=time.monotonic()+3900
while not (work/'exit.json').is_file() and time.monotonic()<deadline:
    time.sleep(30)
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'exit':json.loads((work/'exit.json').read_bytes()) if (work/'exit.json').is_file() else None,'end_record':json.loads((run/'run_end_record.json').read_bytes()) if (run/'run_end_record.json').is_file() else None}
print('CL829_BOUNDARY_STATE',json.dumps(result,sort_keys=True),flush=True)
CL829_WAIT_BOUNDARY
/usr/bin/python3 -I -S -B /home/thsxw/mtr_formal_241/gpu1_queue_20261204/read_memory_throughput_20261203.py /home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0003/runs/afbf17cf9b164e919071f93b55a9d370 --complete-epoch --overhead-seconds 0
