"""Bind the CL131 package and generate CL799 synthetic or live cache requests."""

import base64
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[2]
RECORDS = ROOT / 'records'
LOG = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'
PACKAGE = T5 / 'cl131_post_seed2_tools/tools/cl131'
BUNDLE = '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'
RUNNER = '3ce4ee959a830a9b5682fcacff84f6057e1a865e462172d15a415238c1e037f8'
PY = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
SELECTION_ROOT = '/mnt/disk1/thsxw/cl417_exposure/cl799_train_20261130_01'
CACHE_ROOT = '/home/thsxw/cl799_train_cache_20261130_01'
FIRST = '''nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -euo pipefail
[[ "$(hostname -s)" == newslab-server243 && "$(id -u)" == 1000090 ]]
umask 077
'''


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def now():
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')


def write_new(path, raw):
    with path.open('xb') as file:
        file.write(raw)


def write_json(path, data):
    write_new(path, json.dumps(data, sort_keys=True, ensure_ascii=False, indent=2).encode('utf-8') + b'\n')


def read_receipt(number, host, request):
    here = LOG / f'{number:04d}_{host}'
    meta = json.loads((here / 'meta.json').read_bytes())
    raw = (here / 'stdout.txt').read_bytes()
    require(meta['n'] == number and meta['host'] == host and meta['rc'] == 0 and
            meta['stdout_sha256'] == sha(raw) and meta['request_sha256'] == sha(request.read_bytes()), 'receipt identity')
    return meta, raw.decode('utf-8').splitlines()


def sources():
    files = {}
    aggregation = hashlib.sha256()
    for path in sorted(PACKAGE.glob('*.py')):
        raw = path.read_bytes()
        require(path.resolve(strict=True) == path and path.is_file(), f'package file not canonical: {path.name}')
        aggregation.update(path.name.encode() + b'\0' + hashlib.sha256(raw).digest())
        files[f'tool_package/cl131/{path.name}'] = raw
    require(aggregation.hexdigest() == BUNDLE, 'frozen package differs')
    runner = (ROOT / 'run_cache_243.py').read_bytes()
    require(sha(runner) == RUNNER, 'cache runner differs')
    files['run_cache_243.py'] = runner
    return files


def stage_files(files):
    commands = []
    for i, (name, raw) in enumerate(files.items()):
        marker = f'CL799_CACHE_INPUT_{i}'
        encoded = base64.encodebytes(raw).decode('ascii')
        commands.append(f'base64 -d > "$root/{name}" <<\'{marker}\'\n{encoded}{marker}\n')
        commands.append(f'printf \'%s  %s\\n\' \'{sha(raw)}\' "$root/{name}" | sha256sum --check\n')
    return ''.join(commands)


def freeze(name, request, metadata):
    raw = request.encode('utf-8')
    require(raw.startswith(b'nvidia-smi '), 'read-only GPU query must be first')
    path = ROOT / name
    write_new(path, raw)
    info = dict(frozen_taipei=now(), request_sha256=sha(raw), request_path=name, runner_sha256=RUNNER,
                plan_sha256=sha((ROOT / 'ACCEPTANCE_CL799_CACHE.md').read_bytes()), **metadata)
    write_json(RECORDS / (path.stem + '.pins.json'), info)
    print(f'CACHE_REQUEST {name} sha256={sha(raw)} bytes={len(raw)}', flush=True)


def synthetic():
    files = sources()
    script = FIRST + f'''parent={SELECTION_ROOT}
root=$parent/cache_tool_smoke
py={PY}
[[ "$(realpath -e "$parent")" == "$parent" && -O "$parent" && ! -e "$root" && ! -L "$root" ]]
mkdir -- "$root"
mkdir -p -- "$root/tool_package/cl131"
'''
    script += stage_files(files)
    script += '''exec /usr/bin/timeout 40s env CUDA_VISIBLE_DEVICES= "$py" -I -B "$root/run_cache_243.py" \\
  --selftest "$root/tool_package" "$root/synthetic"
'''
    freeze('run_243_cache_synthetic_io.sh', script, {'mode': 'synthetic foreground', 'bundle_sha256': BUNDLE})


def live(synthetic_number, membership_number):
    _, smoke = read_receipt(synthetic_number, '10.4.42.243', ROOT / 'run_243_cache_synthetic_io.sh')
    require(smoke.count('CL799_CACHE_SELFTEST_PASS') == 1, 'cache synthetic proof absent')
    _, member = read_receipt(membership_number, '10.4.42.241', ROOT / 'run_241_membership_once.sh')
    line, = [line for line in member if line.startswith('P2_PASS ')]
    membership = json.loads(line.split(' ', 1)[1])
    acceptance = (ROOT / 'selection_exports/selection.pass.json').read_bytes()
    require(membership['status'] == 'P2_PASS' and membership['selection_sha256'] == sha(acceptance),
            'membership does not bind selection')
    membership_bytes = json.dumps(membership, sort_keys=True).encode() + b'\n'
    _, reads = read_receipt(3433, '10.4.42.243', ROOT / 'read_243_native_inputs.sh')
    require(reads[-1] == 'CACHE_NATIVE_AUTHORITY_COMPLETE', 'native authority did not complete')
    authority = {obj['root_id']: obj for obj in (json.loads(line.split(' ', 1)[1]) for line in reads
                  if line.startswith('CACHE_SOURCE '))}
    site, = [json.loads(line.split(' ', 1)[1]) for line in reads if line.startswith('CACHE_SITE ')]
    require(len(authority) == 18 and site['cache'] == CACHE_ROOT and site['writable'] and not site['exists'] and
            site['device'] != site['training_device'], 'cache authority or independent volume differs')
    native = {obj['path'].split('/UniTraj_dea7c744_worker_patch/', 1)[1]: obj['expected_sha256']
              for obj in (json.loads(line.split(' ', 1)[1]) for line in reads if line.startswith('NATIVE_PIN '))
              if '/UniTraj_dea7c744_worker_patch/' in obj['path']}
    require(len(native) == 2, 'native source pins absent')
    binding = dict(authority=authority, native_source_sha256=native, selection_sha256=sha(acceptance),
                   membership_sha256=sha(membership_bytes))
    files = {'membership.pass.json': membership_bytes,
             'cache_inputs.json': json.dumps(binding, sort_keys=True, indent=2).encode() + b'\n'}
    script = FIRST + f'''parent=/home/thsxw
root={CACHE_ROOT}
staged={SELECTION_ROOT}/cache_tool_smoke
py={PY}
[[ "$(realpath -e "$parent")" == "$parent" && -O "$parent" && ! -e "$root" && ! -L "$root" ]]
[[ "$(realpath -e "$staged")" == "$staged" && -O "$staged" ]]
mkdir -- "$root"
mkdir -- "$root/runtime"
mkdir -p -- "$root/tool_package/cl131"
'''
    for name, data in sources().items():
        script += f'printf \'%s  %s\\n\' \'{sha(data)}\' "$staged/{name}" | sha256sum --check\n'
        script += f'cp -- "$staged/{name}" "$root/{name}"\n'
        script += f'printf \'%s  %s\\n\' \'{sha(data)}\' "$root/{name}" | sha256sum --check\n'
    script += stage_files(files)
    script += '''cat > "$root/cache_worker.sh" <<'CL799_WORKER'
set -euo pipefail
root=$1
py=$2
export CUDA_VISIBLE_DEVICES= PYTHONUNBUFFERED=1 OMP_NUM_THREADS=1
export TMPDIR="$root/runtime" XDG_CACHE_HOME="$root/runtime" MPLCONFIGDIR="$root/runtime"
flock -n 9
trap 'rc=$?; printf "EXIT %s %s\\n" "$rc" "$(TZ=Asia/Taipei date -Iseconds)"' EXIT
printf 'START %s pid=%s boot=%s\\n' "$(TZ=Asia/Taipei date -Iseconds)" "$$" "$(cat /proc/sys/kernel/random/boot_id)"
printf '%s\\n' "$$" > "$root/worker.pid"
nice -n 19 "$py" -I -B "$root/run_cache_243.py" "$root"
CL799_WORKER
/usr/bin/bash -n "$root/cache_worker.sh"
sha256sum "$root/cache_worker.sh"
nohup setsid /usr/bin/bash "$root/cache_worker.sh" "$root" "$py" </dev/null \\
  >"$root/cache.stdout.txt" 2>"$root/cache.stderr.txt" 9>"$root/.cache.lock" &
sleep 2
[[ -s "$root/worker.pid" ]]
pid=$(cat "$root/worker.pid")
[[ "$pid" =~ ^[0-9]+$ && -d "/proc/$pid" ]]
printf 'CL799_CACHE_LIVE root=%s pid=%s sampled=%s\\n' "$root" "$pid" "$(TZ=Asia/Taipei date -Iseconds)"
head -n 4 -- "$root/cache.stdout.txt"
'''
    freeze('launch_243_train_cache.sh', script, {'mode': 'train', 'bundle_sha256': BUNDLE, 'native_receipt': 3433,
           'synthetic_receipt': synthetic_number, 'membership_receipt': membership_number})


if __name__ == '__main__':
    if sys.argv[1] == 'synthetic':
        synthetic()
    elif sys.argv[1] == 'live':
        live(int(sys.argv[2]), int(sys.argv[3]))
    else:
        raise ValueError('expected synthetic or live')
