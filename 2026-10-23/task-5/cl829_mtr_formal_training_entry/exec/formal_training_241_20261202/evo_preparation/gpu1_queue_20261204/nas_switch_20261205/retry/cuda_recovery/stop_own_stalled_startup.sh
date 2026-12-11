set -euo pipefail
p=$(/usr/bin/python3 -I -S -B - <<'CL829_PID'
import json,os
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
work=root/'formal_training_nas_cuda_recovery_20261205/s20261006'
launch=json.loads((work/'launch.json').read_bytes())
assert launch['run_identity']=='cl829-mtr-womd-s20261006-a0007'
assert launch['pid']==374648
assert launch['boot_id']==Path('/proc/sys/kernel/random/boot_id').read_text().strip()
proc=Path('/proc')/str(launch['pid'])
assert proc.stat().st_uid==os.getuid()
fields=(proc/'stat').read_text().rsplit(')',1)[1].split()
assert fields[19]==str(launch['start_ticks'])
run=root/'runs/cl829-mtr-womd-s20261006-a0007/runs/b5185e1ff626435fabf72c44b3549b18'
steps=run/'step_log_rank0.jsonl'
assert not steps.is_file() or steps.stat().st_size==0
assert 'AF_UNIX path too long' in (work/'stderr.txt').read_text()
print(launch['pid'])
CL829_PID
)
kill -TERM "$p"
/usr/bin/python3 -I -S -B - <<'CL829_STOPPED'
import json,time
from pathlib import Path
from datetime import datetime,timezone
work=Path('/home/thsxw/mtr_formal_241/formal_training_nas_cuda_recovery_20261205')
deadline=time.monotonic()+70
while not (work/'s20261006/exit.json').is_file():
    if time.monotonic()>deadline:raise TimeoutError('Own startup stop has not returned; inspect before another launch')
    time.sleep(2)
print('CL829_OWN_STARTUP_STOPPED',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'exit':json.loads((work/'s20261006/exit.json').read_bytes())},sort_keys=True))
CL829_STOPPED
