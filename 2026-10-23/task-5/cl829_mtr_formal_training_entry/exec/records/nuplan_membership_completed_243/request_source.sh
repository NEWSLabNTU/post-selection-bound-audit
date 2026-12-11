nvidia-smi || exit $?
env CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 python3 -I -B - <<'CL829_READBACK'
import base64, hashlib, json
from pathlib import Path
root = Path('/mnt/disk1/thsxw/mtr_formal_243')
control = root / 'cpu_transport_retry_control_v1'
exit_path = control / 'exit.json'
status = json.loads(exit_path.read_bytes())
expected = {'source_sha256': '05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665', 'spec_sha256': '0d06f58ae729b21299c19cac499536c949c51dd654bb0cd9ba7944cd6d57fb55'}
if status['exit_code'] != 0 or status['bindings'] != expected:
    raise ValueError('The original bound nuPlan job did not finish successfully')
for name in ('stdout.txt', 'stderr.txt'):
    if hashlib.sha256((control / name).read_bytes()).hexdigest() != status[name]:
        raise ValueError('The original durable log changed')
files = {'source_exit.json': exit_path, 'full_stdout.txt': control / 'stdout.txt',
         'full_stderr.txt': control / 'stderr.txt', 'complete.json': root / 'membership_transport_retry_v1/complete.json'}
for name, path in files.items():
    raw = path.read_bytes()
    print('COMPLETED_MEMBERSHIP_FILE', json.dumps({'file': name, 'sha256': hashlib.sha256(raw).hexdigest(),
          'base64': base64.b64encode(raw).decode()}, sort_keys=True))

CL829_READBACK
