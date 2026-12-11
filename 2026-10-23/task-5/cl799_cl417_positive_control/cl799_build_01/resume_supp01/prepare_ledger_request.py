"""Bind the passed 243 cache readback and the 241 ledger request."""

import base64
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
HOST243 = '10.4.42.243'
RECORDS = HERE / 'records'
REMOTE243 = '/home/thsxw/cl799_train_cache_20261130_01'
REMOTE241 = '/home/thsxw/cl417_exposure/cl799_train_20261130_01'


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write(path, data):
    with path.open('xb') as out:
        out.write(data)


def receipt_for(number, local_request):
    root = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log' / f'{number:04d}_{HOST243}'
    meta = json.loads((root / 'meta.json').read_bytes())
    raw = (root / 'stdout.txt').read_bytes()
    require(meta['host'] == HOST243 and meta['n'] == number and meta['rc'] == 0 and
            meta['request_sha256'] == sha(local_request.read_bytes()) and
            meta['stdout_sha256'] == sha(raw), 'cache read-back receipt binding')
    return [json.loads(line.split(' ', 1)[1]) for line in raw.decode().splitlines()
            if line.startswith('CL799_CACHE_STATUS ')]


def freeze(number):
    status, = receipt_for(number, HERE / 'read_243_train_cache_status.sh')
    require(status['root'] == REMOTE243 and status['alive_and_bound'] is False and len(status['exits']) == 1
            and status['exits'][0].startswith('EXIT 0 '), 'cache worker has not exited successfully')
    cache = status['cache']
    digest = cache.pop('receipt_sha256')
    raw_cache = json.dumps(cache, sort_keys=True, ensure_ascii=False).encode() + b'\n'
    require(cache['status'] == 'P3_PASS' and cache['windows'] == cache['t1_pass'] and sha(raw_cache) == digest,
            'cache receipt did not prove complete T1')
    artifact = HERE / 'ledger_pair_241.py'
    raw_script = artifact.read_bytes()
    plan = (HERE / 'ACCEPTANCE_CL799_LEDGERS.md').read_bytes()
    require(sha(raw_script).encode() in plan and b'LEDGER_PAIR_SELFTEST_PASS' in
            (RECORDS / 'ledger_pair_selftest.stdout.txt').read_bytes(), 'frozen ledger verifier or synthetic proof differs')
    prod = '''gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits -i 1 </dev/null) || exit "$?"
set -euo pipefail
printf 'GPU1 %s\\n' "$gpu"
IFS=', ' read -r index bus uuid free <<< "$gpu"
[[ "$index" == 1 && "$bus" == 00000000:04:00.0 && "$uuid" == GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581 ]]
[[ "$free" =~ ^[0-9]+$ && "$free" -ge 8192 ]]
[[ "$(hostname -s)" == newslab-server-241 && "$(id -u)" == 1000090 ]]
umask 077
'''
    prod += f'root={REMOTE241}\n'
    prod += '''py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
[[ "$(realpath -e "$root")" == "$root" && -O "$root" && -s "$root/membership.pass.json" ]]
[[ ! -e "$root/ledger_pair_241.py" && ! -L "$root/ledger_pair_241.py" && ! -e "$root/cache.pass.json" && ! -L "$root/cache.pass.json" ]]
[[ -f "$root/incoming.CACHE_TRAIN.tar.gz" && ! -L "$root/incoming.CACHE_TRAIN.tar.gz" ]]
'''
    prod += f'[[ "$(stat -c %s -- "$root/incoming.CACHE_TRAIN.tar.gz")" == {cache["archive_bytes"]} ]]\n'
    for i, (name, raw) in enumerate((('ledger_pair_241.py', raw_script), ('cache.pass.json', raw_cache))):
        marker = f'CL799_LEDGER_INPUT_{i}'
        prod += f'base64 -d > "$root/{name}" <<\'{marker}\'\n{base64.encodebytes(raw).decode()}{marker}\n'
        prod += f'printf \'%s  %s\\n\' \'{sha(raw)}\' "$root/{name}" | sha256sum --check\n'
    prod += '''mkdir -- "$root/runtime"
cat > "$root/ledger_worker.sh" <<'CL799_LEDGER_WORKER'
set -euo pipefail
root=$1
py=$2
sha=$3
export CUDA_VISIBLE_DEVICES=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONUNBUFFERED=1
export TMPDIR="$root/runtime" XDG_CACHE_HOME="$root/runtime" MPLCONFIGDIR="$root/runtime"
flock -n 9
trap 'rc=$?; printf "EXIT %s %s\\n" "$rc" "$(TZ=Asia/Taipei date -Iseconds)"' EXIT
printf 'START %s pid=%s boot=%s CUDA_VISIBLE_DEVICES=%s CUBLAS_WORKSPACE_CONFIG=%s\\n' \\
  "$(TZ=Asia/Taipei date -Iseconds)" "$$" "$(cat /proc/sys/kernel/random/boot_id)" "$CUDA_VISIBLE_DEVICES" "$CUBLAS_WORKSPACE_CONFIG"
printf '%s\\n' "$$" > "$root/ledger_worker.pid"
"$py" -I -B "$root/ledger_pair_241.py" "$sha"
CL799_LEDGER_WORKER
/usr/bin/bash -n "$root/ledger_worker.sh"
sha256sum "$root/ledger_worker.sh"
'''
    prod += f'nohup setsid /usr/bin/bash "$root/ledger_worker.sh" "$root" "$py" {digest} </dev/null \\\n'
    prod += '''  >"$root/ledger_pair.stdout.txt" 2>"$root/ledger_pair.stderr.txt" 9>"$root/.pair.lock" &
sleep 2
[[ -s "$root/ledger_worker.pid" ]]
pid=$(cat "$root/ledger_worker.pid")
[[ "$pid" =~ ^[0-9]+$ && -d "/proc/$pid" ]]
printf 'CL799_LEDGER_LIVE root=%s pid=%s sampled=%s\\n' "$root" "$pid" "$(TZ=Asia/Taipei date -Iseconds)"
head -n 3 -- "$root/ledger_pair.stdout.txt"
'''
    request = prod.encode()
    name = 'launch_241_ledgers_once.sh'
    write(HERE / name, request)
    write(RECORDS / 'cache.pass.json', raw_cache)
    record = {'frozen_taipei': datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
              'sha256': sha(request), 'request_path': name, 'plan_sha256': sha(plan), 'cache_readback': number,
              'cache_receipt_sha256': digest, 'cache_archive_from': f'{REMOTE243}/CACHE_TRAIN.tar.gz',
              'cache_archive_to': f'{REMOTE241}/incoming.CACHE_TRAIN.tar.gz', 'archive_sha256': cache['archive_sha256']}
    write(RECORDS / '08_ledger_request_pins.json', json.dumps(record, sort_keys=True, indent=2).encode() + b'\n')
    print('LEDGER_REQUEST', json.dumps(record, sort_keys=True), flush=True)


if __name__ == '__main__':
    freeze(int(sys.argv[1]))
