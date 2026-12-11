nvidia-smi || exit $?
cd '/home/thsxw/cl722_supp06_20261129' || exit $?
env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ionice -c3 '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python' -I -B - <<'CL829_ATTRIBUTION'
import base64, hashlib, json
from pathlib import Path
control = Path('/home/thsxw/mtr_formal_241/cpu_transport_retry_control_v1')
exit_path = control / 'exit.json'
status = json.loads(exit_path.read_bytes())
if status['exit_code'] != 0 or status['bindings']['source_sha256'] != 'd62cdc9a86c55a10b5af327587859481f41dc0f1baf5585065663a7384f643b3':
    raise ValueError('The exact attribution did not complete successfully')
for name in ('stdout.txt', 'stderr.txt'):
    if hashlib.sha256((control / name).read_bytes()).hexdigest() != status[name]:
        raise ValueError('A durable source log changed')
root = Path('/home/thsxw/cl722_supp06_20261129/training_identity_disclosure')
files = {'summary.json': root / 'summary.json', 'womd_extra_mtr_training_keys.tsv': root / 'womd_extra_mtr_training_keys.tsv',
         'full_stdout.txt': control / 'stdout.txt', 'full_stderr.txt': control / 'stderr.txt', 'source_exit.json': exit_path}
for name, path in files.items():
    raw = path.read_bytes()
    print('COMPLETED_ATTRIBUTION_FILE', json.dumps({'file': name, 'sha256': hashlib.sha256(raw).hexdigest(),
          'base64': base64.b64encode(raw).decode()}, sort_keys=True), flush=True)

CL829_ATTRIBUTION
