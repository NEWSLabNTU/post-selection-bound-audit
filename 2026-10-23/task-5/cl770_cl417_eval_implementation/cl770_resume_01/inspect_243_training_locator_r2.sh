nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(id -u)" = 1000090
exec python3 -I -B -S - <<'LOCATOR'
from pathlib import Path
import hashlib
import json

base = Path('/mnt/disk1/thsxw/unitraj_av2_v1')
cfg = base / 'runtime/task_CL75_h5_serial/serial_config_c2r_v4_1_accept_0001.json'
raw = cfg.read_bytes()
assert hashlib.sha256(raw).hexdigest() == '629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2'
data = json.loads(raw)
print('CFG_KEYS', sorted(data), flush=True)
print('POSSIBLE_PATH_KEYS', [(k, type(v).__name__) for k, v in data.items()
      if any(word in k for word in ('path', 'dir', 'cache', 'batch', 'out'))], flush=True)
for k, v in data.items():
    if any(word in k for word in ('path', 'dir', 'cache', 'batch', 'out')) and isinstance(v, str):
        print('CONFIG_PATH', k, v, flush=True)
for candidate in (base / 'code/task_CL107_formal_v3/frozen/job_payload.json',
                  base / 'code/task_CL107_formal_v3/job_payload.json'):
    if candidate.is_file():
        raw = candidate.read_bytes()
        job = json.loads(raw)
        print('JOB', candidate, hashlib.sha256(raw).hexdigest(), sorted(job), flush=True)
        print('INTERPRETER', job.get('interpreter'), flush=True)
        roots = job['roots']
        if isinstance(roots, dict):
            roots = list(roots.values())
        if roots:
            print('FIRST_TRAIN_ROOT', roots[0], flush=True)
LOCATOR
