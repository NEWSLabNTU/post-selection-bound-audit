set -euo pipefail
umask 077
/usr/bin/python3 -I -S -B - <<'CL829_WAIT_RETRY'
import hashlib,json,subprocess,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
work=root/'formal_training_nas_20261205/s20261006'
deadline=time.monotonic()+1500
while not (work/'exit.json').is_file():
    if time.monotonic()>deadline:raise TimeoutError('Boundary not reached; preserve current training and request')
    path=root/'runs/cl829-mtr-womd-s20261006-a0005/runs/5ffab417b9c74a80a24f63df5fa0e44d/step_log_rank0.jsonl'
    with path.open('rb') as handle:
        handle.seek(max(0,path.stat().st_size-8192));last=json.loads(handle.read().splitlines()[-1])
    print('CL829_BOUNDARY_WAIT',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'epoch':last['epoch'],'batch_idx':last['batch_idx'],'global_step':last['global_step']},sort_keys=True),flush=True)
    time.sleep(60)
assert json.loads((work/'exit.json').read_bytes())['exit_code']==12
path=root/'nas_retry_20261205/prepare_retry.py'
assert hashlib.sha256(path.read_bytes()).hexdigest()=='2a11f43787db8b026f4e95903c6f7ed0c1685cbcc12c17b1a23cc930ca63e5d4'
subprocess.run(['/usr/bin/python3','-I','-S','-B',str(path)],check=True,timeout=300)
receipt=root/'evo_nas_retry_20261205/TARGET_NAS_PARSE_RECEIPT.json'
print('CL829_RETRY_PARSE_SHA',hashlib.sha256(receipt.read_bytes()).hexdigest(),flush=True)
CL829_WAIT_RETRY
