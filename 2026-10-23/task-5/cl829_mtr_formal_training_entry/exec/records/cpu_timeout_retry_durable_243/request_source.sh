nvidia-smi || exit $?
cd /mnt/disk1/thsxw/mtr_formal_243 || exit $?
env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ionice -c3 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'CL829_RETRY'
import base64, contextlib, hashlib, json, os, sys, traceback
from pathlib import Path
from datetime import datetime, timezone
root = Path('/mnt/disk1/thsxw/mtr_formal_243')
if Path('/proc/1827059').exists():
    raise ValueError('Original nuPlan scan is still present')
if (root / 'membership_v1').exists():
    raise ValueError('Original nuPlan output directory exists; preserve its disposition')
expected = {'reference_order.py': '6f9af198d47e779c835e5c9d24c0423ee4685836a9168d049e9d68c6c51f8eee',
            'build_membership.py': '05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665'}
for name, digest in expected.items():
    if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
        raise ValueError('Staged membership source bytes changed')
spec = root / 'nuplan_membership_spec.json'
if hashlib.sha256(spec.read_bytes()).hexdigest() != '0d06f58ae729b21299c19cac499536c949c51dd654bb0cd9ba7944cd6d57fb55':
    raise ValueError('Original nuPlan input spec changed')
sys.path.insert(0, str(root))
from build_membership import assert_cpu_priority, freeze
assert_cpu_priority()
def execute():
    print('MEMBERSHIP_SPEC_SHA256', '0d06f58ae729b21299c19cac499536c949c51dd654bb0cd9ba7944cd6d57fb55', flush=True)
    freeze(json.loads(spec.read_bytes()), root / 'membership_transport_retry_v1')
task = Path('/mnt/disk1/thsxw/mtr_formal_243')
task.mkdir(exist_ok=True)
if task.resolve(strict=True) != task:
    raise ValueError('Task output root is not canonical')
control = task / 'cpu_transport_retry_control_v1'
control.mkdir()
started = datetime.now(timezone.utc).isoformat()
with (control / 'stdout.txt').open('x', encoding='utf-8', buffering=1) as out, (control / 'stderr.txt').open('x', encoding='utf-8', buffering=1) as err:
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        status = 0
        try:
            execute()
        except BaseException:
            status = 1
            traceback.print_exc()
receipt = {'host': '243', 'pid': os.getpid(), 'started_utc': started,
            'finished_utc': datetime.now(timezone.utc).isoformat(), 'exit_code': status,
            'bindings': {'spec_sha256': '0d06f58ae729b21299c19cac499536c949c51dd654bb0cd9ba7944cd6d57fb55', 'source_sha256': '05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665'}}
for name in ('stdout.txt', 'stderr.txt'):
    receipt[name] = hashlib.sha256((control / name).read_bytes()).hexdigest()
with (control / 'exit.json').open('x', encoding='utf-8') as handle:
    json.dump(receipt, handle, sort_keys=True, indent=2)
    handle.write(chr(10))
print((control / 'stdout.txt').read_text(encoding='utf-8'), end='')
print((control / 'stderr.txt').read_text(encoding='utf-8'), end='', file=sys.stderr)
print('DURABLE_CPU_SCAN_EXIT', json.dumps(receipt, sort_keys=True), flush=True)
raise SystemExit(status)
CL829_RETRY
